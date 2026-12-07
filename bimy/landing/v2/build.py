import sys,re,os
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'src.html')).read()
land=open(os.path.join(here,'..','index.html')).read()
imgs=re.findall(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',land)
assert len(imgs)>=2
out=src.replace('__AV1__',imgs[0]).replace('__AV2__',imgs[1])
open(os.path.join(here,'index.html'),'w').write(out)
print(len(out))
