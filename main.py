import json, os, re

W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
I,O=os.getenv('MAKEFUN_INPUT_DIR','/input'),os.getenv('MAKEFUN_OUTPUT_DIR','/output')

for f in os.listdir(I):
    if f.endswith(".in"):
        c=json.load(open(I+'/'+f,'rb'));m=c['mood']
        r=c['name']+', '+{'h':'yay','s':'hug','t':'nap','e':'hype','l':'alone','b':'game'}.get(m[0],'safe'if m[2]=='x'else'vent')
        q={w.lower()for w in W(c['message'])if len(w)>2};a=[]
        for h in c['history']:
            if h[:6]=='user: 'and any(len(w)>2 and w.lower()in q for w in W(h[6:])):a+=N(h[6:])
        if a:r+=': '+', '.join(dict.fromkeys(a))
        p=[h[11:]for h in c['history']if h[:11]=='companion: ']
        if p and[w.lower()for w in W(r)]==[w.lower()for w in W(p[-1])]:r+=' again'
        z=[];s=''
        for n in dict.fromkeys(N(c["message"])):
            if s and len(s) + len(n) > 99:
                z.append(s)
                s = ""
            s = (s + " " + n).strip()
        if s:
            z.append(s)
        open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':z})+'\n')
