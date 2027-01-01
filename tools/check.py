"""Stop the update if the new data looks wrong."""
import json
r=lambda n:json.load(open(f'../data/{n}.json')); M,C,S,A=r('markets'),r('companies'),r('screener'),r('accounts')
t=[('markets',len(M)>=70),('companies',len(C['list'])>=200),('stories',C['stories']>40000),('days of news',len(r('newsdays')['d'])>=10),('screener',len(S)>2500),('accounts',len(A)>=125),('reports',len(r('reports')['v'])>=12),('events',len(r('events')['e'])>150),('200 largest',sum(1 for x in r('rank')['l'] if x['r']<=200)>=200),('economy of countries',len(r('world')['c'])>=70),('numbers',len(r('numbers')['l'])>=11),('US prices',M['US']['i'][-1]>10)]
for n,ok in t: print('ok ' if ok else 'BAD',n)
raise SystemExit(0 if all(o for _,o in t) else 1)
