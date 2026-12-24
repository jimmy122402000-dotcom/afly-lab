import random, math
def trial(n, trials=10000):
    r=random.Random(20261224+n)
    hits=[]
    for _ in range(trials):
        dates=[r.randrange(365) for _ in range(n)]
        hits.append(len(set(dates))<n)
    return hits
if __name__=='__main__':
    for n in [10,23,30,50]:
        hits=trial(n)
        print(n,sum(hits), 1-math.prod((365-i)/365 for i in range(n)))
