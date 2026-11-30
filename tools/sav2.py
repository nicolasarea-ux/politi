import sys,json,base64,re
out=sys.argv[1];s=''
for f in sys.argv[2:]:
    d=json.load(open(f));t=d[0]['text'] if isinstance(d,list) else d
    m=re.search(r'B64:([A-Za-z0-9+/=]+)',t);s+=m.group(1)
open(out,'wb').write(base64.b64decode(s));print(out,len(s))
