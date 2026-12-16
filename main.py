import os,glob
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');f=glob.glob(I+'/*')[0];o=[]
L=open(f).read().splitlines();i=1
for _ in range(int(L[0])):
 R,C=map(int,L[i].split());g=L[i+1:i+1+R];i+=1+R
 s=[(r,c) for r in range(R) for c in range(C) if g[r][c]=='S'][0]
 q=[s];v={s:0};a=-1
 for r,c in q:
  if g[r][c]=='E':a=v[r,c];break
  for x,y in[(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
   if 0<=x<R and 0<=y<C and g[x][y]!='#' and (x,y)not in v:v[x,y]=v[r,c]+1;q+=[(x,y)]
 o+=[str(a)]
os.makedirs(O,exist_ok=True);open(O+'/'+os.path.basename(f)[:-3]+'.out','w').write('\n'.join(o))
