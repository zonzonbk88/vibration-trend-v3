import json,math,os
from statistics import median as m
U='insufficient_data'
def c(t,v):
 l=[math.log(x)for x in v]
 a=[i for i,x in enumerate(l)if x>-2]
 t=[t[i]for i in a];l=[l[i]for i in a];n=len(l)
 if n<15 or t[-1]-t[0]<14:return U,None
 B=m(l[:10]);E=m(l[-10:]);P=max(l[10:])
 if P-B>=.3 and E-B<=.45*(P-B):
  z=B+.5*(P-B);j=next((i for i,x in enumerate(l)if x>z),0)
  return'spike_recovery',(t[j-1]+t[j])/2 if j else t[0]
 if E-B<.12:return'no_change',None
 z=B+min(.25,.5*(E-B));j=[k for k,x in enumerate(l[:-1])if B-.5<=x<=z]
 return('sustained_rise'if m(l[-10:])-m(l[-20:-10])>.1 else'step_stable'),(t[j[-1]]+t[j[-1]+1])/2 if j else t[0]
def main():
 I,O=os.environ['MAKEFUN_INPUT_DIR'],os.environ['MAKEFUN_OUTPUT_DIR']
 for f in os.listdir(I):
  if'.in'in f:
   try:
    d=json.load(open(I+'/'+f));a,z=c(d['timestamps'],d['values'])
   except Exception:a,z=U,None
   open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'label':a,'onset_time':z})+'\n')
if __name__=='__main__':main()
