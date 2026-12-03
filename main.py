from json import load,dumps
from re import findall as F
from os import listdir as L
I='/input';O='/output'
W=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype alone game'.split()))
w=lambda s:F(r'\w+',s)
n=lambda s:[x for x in w(s)if x[0].isupper()and x!='I']
for f in L(I):
 if f[-3:]=='.in':
  d=load(open(I+'/'+f));m={x.lower()for x in w(d['message'])if x[2:]}
  r=list(dict.fromkeys(x for h in d['history']if h[0]=='u'and{x.lower()for x in w(h[6:])if x[2:]}&m for x in n(h[6:])))
  p=' '.join([d['name'],W[d['mood']],*r])
  c=[h[11:]for h in d['history']if h[0]=='c']
  if c and[x.lower()for x in w(p)]==[x.lower()for x in w(c[-1])]:p+=' again'
  q=list(dict.fromkeys(n(d['message'])))
  if len(q)>10:q=q[:9]+[' '.join(q[9:])]
  open(O+'/'+f[:-3]+'.out','w').write(dumps({'reply':p,'remember':q})+'\n')
