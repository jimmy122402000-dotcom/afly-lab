import random, statistics, json
from dataclasses import dataclass
@dataclass
class Profile:
    name:str
    ms:int
    mistake:float
def run(p,seed):
    rng=random.Random(seed); t=0; score=streak=best=0; events=[]
    next_ms=max(470,1050-30*best)
    while t<15000:
        if p.ms>=next_ms:
            t+=next_ms
            if t>=15000:break
            streak=0; event='miss'
        else:
            t+=p.ms
            if t>=15000:break
            if rng.random()<p.mistake:
                score-=1;streak=0; event='trap'
            else:
                score+=1;streak+=1;best=max(best,streak);event='hit'
        events.append({'t':t,'score':score,'streak':streak,'best':best,'event':event})
        next_ms=max(470,1050-30*best)
    return score,events
ps=[Profile('Fast',180,.35),Profile('Careful',320,.03)]
results=[]
for p in ps:
    scores=[run(p,i)[0] for i in range(1000)]
    results.append({'name':p.name,'ms':p.ms,'mistake':p.mistake,'mean':statistics.mean(scores),'min':min(scores),'max':max(scores),'scores':scores,'sample':run(p,42)[1]})
assert run(Profile('Perfect',100,0),1)[0]==149
assert run(Profile('Trap',100,1),1)[0]==-149
assert run(Profile('Slow',1100,0),1)[0]==0
assert run(ps[0],42)==run(ps[0],42)
print([{k:r[k] for k in ('name','ms','mistake','mean','min','max')} for r in results])
with open('results.json','w') as f:json.dump(results,f)
