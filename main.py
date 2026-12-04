import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
W=re.compile(r'\w+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()]
for f in os.listdir('/input'):
 if f[-3:]=='.in':
  n,o,h,g=json.load(open('/input/'+f)).values()
  m={w.lower()for w in W(g)if w[2:]}
  b=[x[6:]for x in h if x[0]=='u'and m&{w.lower()for w in W(x[6:])}]
  p=' '.join([n+',',M[o]]+[*dict.fromkeys(w for l in b for w in N(l))])
  c=[x[11:] for x in h if x[0]=='c']
  if c and W(p.lower())==W(c[-1].lower()):p+=' again'
  os.makedirs('/output',511,1)
  open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':p,'remember':[*dict.fromkeys(N(g))]}))
