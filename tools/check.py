"""Stop the update if the new data looks wrong."""
import json
r=lambda n:json.load(open(f'../data/{n}.json')); M,C,S,A=r('markets'),r('companies'),r('screener'),r('accounts')
t=[('markets',len(M)>=70),('companies',len(C['list'])>=170),('stories',C['stories']>50000),('screener',len(S)>2500),('accounts',len(A)>=115),('reports',len(r('reports')['v'])>=12),('US prices',M['US']['i'][-1]>10)]
for n,ok in t: print('ok ' if ok else 'BAD',n)
raise SystemExit(0 if all(o for _,o in t) else 1)
