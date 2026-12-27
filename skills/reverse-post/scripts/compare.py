"""Compare comparable posts descriptively, never as causal estimates."""
from collections import defaultdict
from statistics import median
import argparse,csv,json
GROUP="account format topic goal window distribution collaboration incentive campaign".split()
def summarize(rows,metric="saves",minimum=3):
    if minimum<1:raise ValueError("minimum must be positive")
    seen=set()
    missing=[]
    blocks=defaultdict(list)
    report=[]
    for row in rows:
        row={k:(v or "").strip() for k,v in row.items()}
        pid=row.get("id")
        if not pid or pid in seen:raise ValueError("Missing or duplicate id")
        seen.add(pid)
        if not all(row.get(k) for k in GROUP+["pattern","reach",metric]):
            missing.append(pid)
            continue
        reach=int(row["reach"])
        events=int(row[metric])
        if reach<0 or events<0:raise ValueError("Negative count")
        if reach==0:
            missing.append(pid)
            continue
        blocks[tuple(row[k] for k in GROUP)].append((row["pattern"],1000*events/reach,pid))
    for group,sample in blocks.items():
        for name in sorted(set(x[0] for x in sample)):
            own=[(v,pid) for k,v,pid in sample if k==name]
            other=[v for k,v,pid in sample if k!=name]
            a=median(v for v,_ in own)
            b=median(other) if other else None
            enough=min(len(own),len(other))>=minimum
            report.append(dict(group=dict(zip(GROUP,group)),pattern=name,n=len(own),controls=len(other),
                per_1000=a,control_per_1000=b,difference=a-b if enough else None,
                ratio=a/b if enough and b else None,status="descriptive" if enough else "insufficient",
                low=min(own)[1],high=max(own)[1]))
    return dict(metric=metric,excluded=missing,groups=report)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument('file')
    p.add_argument('--metric',choices=['saves','shares','comments','likes','conversions'],default='saves')
    p.add_argument('--minimum',type=int,default=3)
    a=p.parse_args()
    with open(a.file,encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f)
        if not set(GROUP+['id','reach','pattern',a.metric])<=set(rows.fieldnames or []):p.error('Missing columns')
        print(json.dumps(summarize(rows,a.metric,a.minimum),ensure_ascii=False,indent=2))
