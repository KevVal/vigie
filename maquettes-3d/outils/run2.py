import sys,os,time
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'/home/claude/vigie/m3d');import ac
F='/tmp/fgm/'
C={ # sortie: (dépôt, fichier, config)
'f16':('f16','Models/F-16.xml',{}),'f15':('F-15','Models/F-15C.xml',{}),'eufi':('eurofighter','Models/Typhoon.xml',{}),'jas37':('ja37','Models/AJ37-Viggen.xml',{}),'mir2':('mirage2000','Models/mirage2000.xml',{}),'a10':('A-10','Models/A-10-model.xml',{}),'f14':('f-14b','Models/f-14b-bs.xml',{}),
'f100':('Fokker100','Models/f100/fokker100.xml',{}),'dc10':('DC-10-30','Models/DC-10-30.xml',{}),'conc':('Concorde','Models/Concorde_ba.xml',{}),'b722':('727-230','Models/727-230.xml',{}),'b712':('717','Models/717-200.ac',{}),'c130':('c130','Models/c130.xml',{}),'c17':('C-17','Models/C-17.xml',{}),'c5':('C-5','Models/C-5.xml',{}),'k35r':('kc135','Models/KC135.xml',{}),'e3':('E3B','Models/E3B.xml',{}),
'dhc6':('dhc6','Models/DHC6.xml',{'nogear':False}),'l410':('Let-L410','Models/l410.xml',{}),'an2':('an2','Model/an2-model.xml',{'nogear':False}),'a124':('An-124','Models/An-124.xml',{}),'il76':('IL-76','Models/il76.ac',{}),'t154':('tu154b','Model/tu154b-model.xml',{}),'b52':('B-52F','Models/B-52F-model.xml',{}),'b1':('B-1B','Models/B-1B.xml',{}),'b2':('B-2','Models/b2-spirit.xml',{}),'v22':('V22-Osprey','Models/v22.ac',{}),
'h60':('UH-60','Models/uh60.xml',{'nogear':False}),'r44':('R44','Models/R44.xml',{'nogear':False}),'r22':('r22','Models/R22.xml',{'nogear':False}),'h47':('ch47','Models/CH47.xml',{'nogear':False}),'alo3':('Alouette-III','Models/Alouette-III-sc_jsb.xml',{'nogear':False}),'alo2':('Alouette-II','Models/alouette.xml',{'nogear':False}),'as32':('as332','Models/as332.xml',{}),'ec30':('ec130','Models/ec130b4.xml',{'nogear':False}),'as50':('as350','Models/AS350-Squirrel.xml',{'nogear':False}),'b105':('bo105','Models/bo105.xml',{'nogear':False}),
'fa50':('Falcon-50','Models/falcon50.ac',{}),'b190':('b1900d','Models/b1900d.xml',{}),'be99':('beech99','Models/beech99-model.xml',{}),'c172':('c172p','Models/c172p.xml',{'nogear':False}),'c150':('c150','Models/cessna150.ac',{'nogear':False}),'c152':('c152','Models/c152.xml',{'nogear':False}),'c310':('c310','Models/c310-dpm.xml',{}),'e500':('extra500','Models/extra500.xml',{}),'cp10':('Cap10B','Models/cap10b.xml',{'nogear':False}),
'spit':('spitfire','Models/spitfire_model.xml',{}),'me09':('bf109','Models/Bf-109g.xml',{}),'p51':('p51d','Models/p51d-jw-jsbsim.xml',{}),'dc3':('dc3','Models/dc3-dpm.xml',{}),'dc6':('DC6','Models/DC-6B.xml',{}),'b17':('B-17','Models/b17.ac',{}),'b29':('b29','Models/b29.ac',{}),'t38':('t38','Models/T38-model.xml',{}),'t6':('T-6','Models/T-6.xml',{}),'ajet':('alphajet','Models/alphajet.ac',{}),'l39':('l39','Models/l39.xml',{}),'pc7':('pc7','Models/PC-7.xml',{}),
'f22':('F-22','Models/F-22-Raptor-yasim.xml',{}),'f35':('F-35B','Models/F-35B.xml',{}),'f117':('F-117','Models/F-117.xml',{}),'mg29':('MiG-29','Models/Mig-29.xml',{}),'su27':('Su-27','Models/SU-27.xml',{}),'tor':('tornado','Models/Tornado-IDS.xml',{}),'har':('Harrier','Models/harrier-model.xml',{}),'a4':('a4','Models/a4f.xml',{}),'f86':('F-86','Models/Sabre-Mk6.xml',{}),
'zepp':('ZLT-NT','Models/ZLT-NT.xml',{}),'ball':('hot-air-balloon','Models/Hot-Air-Balloon.xml',{'keep':'burner|envelope'}),'dhc2':('dhc2','Models/dhc2floats.xml',{'nogear':False}),'bn2':('BN-2','Models/BN-2.xml',{'nogear':False}),'do28':('Do-28','Models/do28.ac',{'nogear':False}),'b06':('Bell-206','Models/bell206.xml',{'nogear':False}),'uh1':('UH-1','Models/uh1.xml',{'nogear':False}),'h500':('hughes500','Models/MD-500E.xml',{'nogear':False}),'ka50':('Ka-50','Models/ka50.xml',{}),'ec45':('ec145','Models/EC-145.xml',{'nogear':False}),'a139':('AW139','Models/aw139.xml',{}),'leza':('long-ez','Models/long-ez.ac',{'nogear':False})}
exec(open('/home/claude/vigie/m3d/tune.py').read()) if os.path.exists('/home/claude/vigie/m3d/tune.py') else None
def one(k):
    r,s,c=C[k];t=time.time()
    if not os.path.isfile(F+r+'/'+s.split(';')[0]):return f'{k} FICHIER ABSENT {s}: '+' '.join(x for x in os.listdir(F+r+'/'+os.path.dirname(s)) if x.endswith(('.xml','.ac')))[:400]
    try:n,d=ac.run(k,F+r,s,c,f'raw2/{k}.glb')
    except Exception as e:return f'{k} ERR {type(e).__name__} {e} objets={len(ac.DBG)}'
    v='-v' in sys.argv;m=[x for x in ac.DBG if x[0]=='TEXTURE ABSENTE']
    o=f'{k} tri={n} dim(l,h,L)={d} tex-abs={[os.path.basename(x[1]) for x in m][:4]} {time.time()-t:.0f}s'
    if v:o+='\n  GARDE '+', '.join(f'{a}({c}/{f})' for a,b,c,e,f in sorted(ac.DBG,key=lambda q:-q[2]) if c and a!='TEXTURE ABSENTE')[:1500]+'\n  DROP '+', '.join(a for a,b,c,e,f in ac.DBG if e)[:700]
    return o
if __name__=='__main__':
    K=[a for a in sys.argv[1:] if a[0]!='-'] or list(C)
    with ProcessPoolExecutor(2) as p:
        for r in p.map(one,K):print(r,flush=True)
