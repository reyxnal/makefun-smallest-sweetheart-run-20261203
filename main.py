from json import load,dumps
from re import findall as F
from os import environ as E,listdir as L
I=E.get('MAKEFUN_INPUT_DIR','/input');O=E.get('MAKEFUN_OUTPUT_DIR','/output')
W=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype alone game'.split()))
w=lambda s:F(r'\w+',s)
n=lambda s:[x for x in w(s)if x[0].isupper()and x!='I']
for f in L(I):
 if f[-3:]=='.in':
  d=load(open(I+'/'+f));m={x.lower()for x in w(d['message'])if len(x)>2}
  r=list(dict.fromkeys(x for h in d['history']if h[0]=='u'and{x.lower()for x in w(h[6:])if len(x)>2}&m for x in n(h[6:])))
  p=d['name']+' '+W[d['mood']]+(' '+' '.join(r)if r else'')
  c=[h[11:]for h in d['history']if h[0]=='c']
  if c and[x.lower()for x in w(p)]==[x.lower()for x in w(c[-1])]:p+=' again'
  q=list(dict.fromkeys(n(d['message'])))
  if len(q)>10:q=q[:9]+[' '.join(q[9:])]
  open(O+'/'+f[:-3]+'.out','w').write(dumps({'reply':p,'remember':q})+'\n')
