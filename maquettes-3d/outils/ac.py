# Assemble un modèle FlightGear (XML + AC3D) en GLB : nez vers -Z, haut +Y, mètres.
import sys,os,re,math,json,struct,io,xml.etree.ElementTree as ET
import numpy as np
from PIL import Image
DROP=re.compile(r'interior|cockpit|panel|instrument|pilot|seat|shadow|flame|afterburn|burner|light(?!ning)|beam|cone|smoke|contrail|vapo|tracer|hud|glare|crew|human|human|chock|cover|gpu|pushback|tank(?!er)|missile|aim|gbu|agm|bomb|mk8|rocket|pylon_|yoke|stick|pedal|throttle|disc|disk|blur|wake|puff|splash|damage|parachut|chute|refuel|ladder|stair|cargo|collision|hot|rope|banner|wiper|flare|strobe|halo|marker|label|tow|ground_|pax|passeng|bagg|sticker|decal_|null',re.I)
GEAR=re.compile(r'gear|wheel|tyre|tire|strut|oleo|bogie|brake',re.I)
def xmlload(p,seen=()):
    try:t=ET.parse(p).getroot()
    except Exception:return None
    inc=t.get('include')
    return t
def find(base,root,p):
    p=p.strip().replace('\\','/')
    for q in(os.path.join(base,p),os.path.join(root,re.sub(r'^Aircraft/[^/]+/','',p)),os.path.join(root,p)):
        if os.path.isfile(q):return q
    return None
def T(o):
    g=lambda k:float((o.findtext(k) if o is not None and o.findtext(k) else 0) or 0)
    x,y,z=g('x-m'),g('y-m'),g('z-m');h,p,r=[math.radians(g(k)) for k in('heading-deg','pitch-deg','roll-deg')]
    ch,sh,cp,sp,cr,sr=math.cos(h),math.sin(h),math.cos(p),math.sin(p),math.cos(r),math.sin(r)
    Rx=np.array([[1,0,0],[0,cr,-sr],[0,sr,cr]]);Ry=np.array([[cp,0,sp],[0,1,0],[-sp,0,cp]]);Rz=np.array([[ch,-sh,0],[sh,ch,0],[0,0,1]])
    M=np.eye(4);M[:3,:3]=Rz@Ry@Rx;M[:3,3]=[x,y,z];return M
AC2FG=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])
FG2OUT=np.array([[0,1,0,0],[0,0,1,0],[1,0,0,0],[0,0,0,1.]])
BIG=[];prims={};mats={};DBG=[]
def addac(path,M,cfg):
    L=open(path,encoding='latin-1').read().split('\n');i=0;ML=[];n=len(L)
    base=os.path.dirname(path)
    def tok(s):return re.findall(r'"[^"]*"|\S+',s)
    def obj(i,P,drop):
        # L[i] = OBJECT type
        ty=L[i].split()[1];i+=1;name='';tex=None;loc=np.zeros(3);R=np.eye(3);rep=(1,1);off=(0,0);V=None;crease=45
        while i<n:
            t=tok(L[i]);
            if not t:i+=1;continue
            k=t[0]
            if k=='name':name=t[1].strip('"') if len(t)>1 else '';i+=1
            elif k=='data':
                l=int(t[1]);i+=1;c=0
                while c<l and i<n:c+=len(L[i])+1;i+=1
            elif k=='texture':tex=t[1].strip('"');i+=1
            elif k=='texrep':rep=(float(t[1]),float(t[2]));i+=1
            elif k=='texoff':off=(float(t[1]),float(t[2]));i+=1
            elif k=='rot':
                v=[float(x) for x in t[1:]]
                while len(v)<9:i+=1;v+=[float(x) for x in L[i].split()]
                R=np.array(v).reshape(3,3).T;i+=1
            elif k=='loc':loc=np.array([float(x) for x in t[1:4]]);i+=1
            elif k=='numvert':
                m=int(t[1]);V=np.array([[float(x) for x in L[i+1+j].split()[:3]] for j in range(m)]) if m else np.zeros((0,3));i+=1+m
            elif k=='numsurf':
                Q=P.copy();A=np.eye(4);A[:3,:3]=R;A[:3,3]=loc;Q=P@A
                d=drop or bool(DROP.search(name) and not re.search(cfg.get('keep','$^'),name,re.I)) or bool(re.search(cfg.get('drop','$^'),name,re.I)) or (cfg.get('nogear',True) and bool(GEAR.search(name)))
                W=(Q@np.c_[V,np.ones(len(V))].T).T[:,:3] if len(V) else V;ns=int(t[1]);i+=1;cnt=0
                for _ in range(ns):
                    fl=0;mt=0;rf=[]
                    while True:
                        u=L[i].split()
                        if u and u[0]=='SURF':fl=int(u[1],16);i+=1
                        elif u and u[0]=='mat':mt=int(u[1]);i+=1
                        elif u and u[0]=='refs':
                            r=int(u[1]);rf=[L[i+1+j].split() for j in range(r)];i+=1+r;break
                        else:i+=1
                    if d or (fl&15) or len(rf)<3:continue
                    key=(tex and os.path.join(base,tex),ML[mt] if mt<len(ML) else ('d',.8,.8,.8,0),bool(fl&0x20));pr=prims.setdefault(key,{'v':[],'uv':[],'g':[]})
                    ix=[int(a[0]) for a in rf];uv=[(float(a[1])*rep[0]+off[0],1-(float(a[2])*rep[1]+off[1])) for a in rf]
                    for j in range(1,len(ix)-1):
                        f=[0,j,j+1];pr['v']+=[W[ix[a]] for a in f];pr['uv']+=[uv[a] for a in f];pr['g']+=[(id(V),bool(fl&0x10))]*3;cnt+=1
                if ns:DBG.append((name,os.path.basename(path),cnt,'DROP' if d else '', os.path.basename(tex or '')));BIG.append((name,os.path.basename(path),cnt,[round(float(q),1) for q in (W.max(0)-W.min(0))] if len(W) else 0,[round(float(q),1) for q in W.mean(0)] if len(W) else 0,d))
            elif k=='kids':
                c=int(t[1]);i+=1;A=np.eye(4);A[:3,:3]=R;A[:3,3]=loc
                if V is None:
                    d=drop or bool(name and (re.search(cfg.get('drop','$^'),name,re.I)))
                else:d=drop
                for _ in range(c):
                    while i<n and not L[i].startswith('OBJECT'):i+=1
                    if i>=n:break
                    i=obj(i,P@A,d)
                return i
            else:i+=1
        return i
    while i<n:
        if L[i].startswith('MATERIAL'):
            t=tok(L[i]);f=lambda k,c:[float(x) for x in t[t.index(k)+1:t.index(k)+1+c]] if k in t else [0]*c
            ML.append((t[1].strip('"'),*[round(x,3) for x in f('rgb',3)],round(f('trans',1)[0],2)));i+=1
        elif L[i].startswith('OBJECT'):i=obj(i,M@AC2FG,False)
        else:i+=1
def addxml(p,root,M,cfg,depth=0):
    if depth>6:return
    if p.lower().endswith('.ac'):return addac(p,M,cfg)
    t=xmlload(p)
    if t is None:return
    b=os.path.dirname(p);q=t.findtext('path')
    if q:
        f=find(b,root,q)
        if f and not re.search(cfg.get('skip','$^'),q,re.I):addxml(f,root,M@T(t.find('offsets')),cfg,depth+1)
    for m in t.findall('model'):
        q=m.findtext('path') or '';nm=(m.findtext('name') or '')
        if not q or DROP.search(nm) or DROP.search(os.path.basename(q)) or re.search(cfg.get('skip','$^'),q+nm,re.I) or 'Geometry' in q or cfg.get('nogear',True) and GEAR.search(q):continue
        f=find(b,root,q)
        if f:addxml(f,root,M@T(m.find('offsets')),cfg,depth+1)
def smooth(P):
    v=np.array(P['v'],float);t=v.reshape(-1,3,3);nf=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);l=np.linalg.norm(nf,axis=1);ok=l>1e-9
    return v,nf,ok
def texture(p,sz=512):
    for q in(p,re.sub(r'\.\w+$','.png',p),re.sub(r'\.\w+$','.rgb',p)):
        if os.path.isfile(q):
            try:
                im=Image.open(q);im.info.pop('transparency',None) if im.mode=='RGB' else None;im=im.convert('RGBA' if im.mode in('RGBA','LA','P') else 'RGB');im.info={};im.thumbnail((sz,sz),Image.LANCZOS);return im
            except Exception as e:pass
    return None
def build(out,cfg):
    buf=bytearray();G={'asset':{'version':'2.0'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0}],'meshes':[{'primitives':[]}],'materials':[],'textures':[],'images':[],'accessors':[],'bufferViews':[],'buffers':[{}]};ti={}
    def bv(b):
        while len(buf)%4:buf.append(0)
        G['bufferViews'].append({'buffer':0,'byteOffset':len(buf),'byteLength':len(b)});buf.extend(b);return len(G['bufferViews'])-1
    allv=[]
    # normales lissées par position, seuil 50 degrés
    for key,P in prims.items():
        tex,m,two=key;v,nf,ok=smooth(P);ok3=np.repeat(ok,3);v=v[ok3];uv=np.array(P['uv'],float)[ok3];nf=nf[ok]
        if not len(v):continue
        nn=nf/np.linalg.norm(nf,axis=1)[:,None];k=np.round(v,3);_,inv=np.unique(k,axis=0,return_inverse=True);inv=inv.ravel();fn=np.repeat(nn,3,0);order=np.argsort(inv,kind='stable');N=fn.copy();s=0;I=inv[order]
        b=np.flatnonzero(np.r_[True,I[1:]!=I[:-1],True])
        for a,c in zip(b[:-1],b[1:]):
            if c-a<2:continue
            g=order[a:c];F=fn[g]
            if len(g)>200:continue
            W=(F@F.T>.64).astype(float);R=W@F;l=np.linalg.norm(R,axis=1);l[l==0]=1;N[g]=R/l[:,None]
        O=(FG2OUT[:3,:3]@v.T).T.astype('<f4');Nn=(FG2OUT[:3,:3]@N.T).T.astype('<f4');allv.append(O)
        al=1-m[4];mat={'name':m[0],'pbrMetallicRoughness':{'baseColorFactor':[*(min(1,x)**2.2 for x in m[1:4]),max(.0,al)],'metallicFactor':0,'roughnessFactor':.6},'doubleSided':True}
        if al<.98:
            mat['pbrMetallicRoughness']['baseColorFactor']=[.02,.03,.04,1];
        im=None
        if tex and not cfg.get('plain'):
            if tex not in ti:
                im=texture(cfg.get('tex',{}).get(os.path.basename(tex),tex) if not cfg.get('tex',{}).get(os.path.basename(tex)) else os.path.join(cfg['root'],cfg['tex'][os.path.basename(tex)]))
                if im is None:ti[tex]=None;DBG.append(('TEXTURE ABSENTE',tex,0,'',''))
                else:
                    e=io.BytesIO();im.save(e,'PNG');G['images'].append({'bufferView':bv(e.getvalue()),'mimeType':'image/png'});G['textures'].append({'source':len(G['images'])-1});ti[tex]=(len(G['textures'])-1,im.mode=='RGBA' and np.asarray(im)[...,3].min()<128)
            if ti[tex] is None and cfg.get('grey'):mat['pbrMetallicRoughness']['baseColorFactor']=cfg['grey']
            if ti[tex]:
                mat['pbrMetallicRoughness']['baseColorTexture']={'index':ti[tex][0]};mat['pbrMetallicRoughness']['baseColorFactor']=[1,1,1,1]
                if ti[tex][1]:mat['alphaMode']='MASK';mat['alphaCutoff']=.4
        elif cfg.get('plain') and al>=.98:mat['pbrMetallicRoughness']['baseColorFactor']=cfg['plain'] if cfg['plain']!=True else [.8,.83,.85,1]
        def acc(a,ty,mm=False):
            x={'bufferView':bv(a.astype('<f4').tobytes()),'componentType':5126,'count':len(a),'type':ty}
            if mm:x['min']=[float(q) for q in a.min(0)];x['max']=[float(q) for q in a.max(0)]
            G['accessors'].append(x);return len(G['accessors'])-1
        G['materials'].append(mat);G['meshes'][0]['primitives'].append({'attributes':{'POSITION':acc(O,'VEC3',True),'NORMAL':acc(Nn,'VEC3'),'TEXCOORD_0':acc(uv.astype('<f4'),'VEC2')},'material':len(G['materials'])-1})
    for k in('images','textures'):
        if not G[k]:del G[k]
    while len(buf)%4:buf.append(0)
    G['buffers'][0]['byteLength']=len(buf);j=json.dumps(G).encode();j+=b' '*(-len(j)%4)
    open(out,'wb').write(struct.pack('<III',0x46546C67,2,28+len(j)+len(buf))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(buf),0x004E4942)+bytes(buf))
    A=np.concatenate(allv);d=A.max(0)-A.min(0);return len(A)//3,[round(float(x),1) for x in d]
def run(name,root,src,cfg,out):
    prims.clear();DBG.clear();cfg=dict(cfg,root=root);[addxml(os.path.join(root,q),root,np.eye(4),cfg) for q in src.split(';')];return build(out,cfg)
