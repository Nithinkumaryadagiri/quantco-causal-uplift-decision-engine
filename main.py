import json, math, random, statistics
def sigmoid(x): return 1/(1+math.exp(-max(-30,min(30,x))))
def generate(n=4000, seed=42):
    rng=random.Random(seed); rows=[]
    for i in range(n):
        segment=rng.choice(["low","mid","high"]); recency=rng.uniform(0,90); spend=rng.uniform(0,500)
        base=-1.2+(0.5 if segment=="high" else 0.1 if segment=="mid" else -0.3)-recency/180+spend/900
        uplift=0.9 if segment=="mid" else 0.35 if segment=="high" else 0.05
        treated=rng.random()<0.5
        p=sigmoid(base+(uplift if treated else 0.0))
        rows.append({"segment":segment,"recency":recency,"spend":spend,"treated":treated,"converted":int(rng.random()<p),"true_uplift":uplift})
    return rows
def estimate_uplift(rows):
    out={}
    for seg in ["low","mid","high"]:
        t=[r["converted"] for r in rows if r["segment"]==seg and r["treated"]]
        c=[r["converted"] for r in rows if r["segment"]==seg and not r["treated"]]
        pt,pc=statistics.mean(t),statistics.mean(c)
        se=math.sqrt(pt*(1-pt)/len(t)+pc*(1-pc)/len(c))
        out[seg]={"uplift":round(pt-pc,4),"ci_low":round(pt-pc-1.96*se,4),"ci_high":round(pt-pc+1.96*se,4),"treated":len(t),"control":len(c)}
    return out
def policy_value(rows, estimates, cost=2.0, value=60.0):
    targeted=[r for r in rows if estimates[r["segment"]]["uplift"]*value>cost]
    return {"targeted":len(targeted),"expected_incremental_conversions":round(sum(estimates[r["segment"]]["uplift"] for r in targeted),2),
            "expected_profit":round(sum(estimates[r["segment"]]["uplift"]*value-cost for r in targeted),2)}
def run():
    rows=generate(); est=estimate_uplift(rows)
    return {"rows":len(rows),"uplift_by_segment":est,"policy":policy_value(rows,est)}
if __name__=="__main__": print(json.dumps(run(),indent=2))
