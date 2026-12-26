import bpy,math,random,sys,json,os,time
from mathutils import Vector
CFG={
# kule: [kat listesi], podyum kat
'pa20261212atr':('kule',[29],2),'pa20261214h1s':('kule',[63],4),'pa20261220d7r':('kule',[50],3),'pa2026121285v':('kule',[50,27],3),
'pa202612125he':('kule',[24,18,12],2,'deniz'),'pa202612126bx':('kule',[26,20,10],3),'pa202612127i1':('kule',[32,28,22,14],3),
'pa202612161p2':('kule',[26],3),'pa20261212w3k':('kule',[22,22,16,16],2),'pa20261223y2m':('kule',[41,30],2,'deniz'),
'pa20261226a5k':('kule',[24,20,16],3),'pa20261226s8h':('kule',[14,11,8],2),'pa20261224p5s':('kule',[20,20],1),'pa202612144hb':('kule',[18],2),
'pa2026121238n':('ofis',9),'pa2026121238m':('ofis',9),'pa20261212vju':('ofis',10),'pa20261212ff6':('ofis',8),'pa20261222b9i':('ofis',4),'pa20261212dzs':('ofis',4),
'pa20261225f9s':('ofis',4),'pa20261225nyt':('ofis',3),'pa20261216uus':('ofis',3),'pa20261223hwc':('ofis',4),'pa2026121208e':('ofis',3),
'pa20261213jmh':('avm',3),'pa20261226y2p':('avm',3),'pa20261212xnm':('otopark',5),'pa20261223srf':('carsi',2),
'pa20261212ad5':('itfaiye',3),'pa20261212qd9':('itfaiye',2),'pa20261212lgk':('konak',2),
'pa202612134lh':('stad',),'pa20261213co2':('spor',),'pa202612195sh':('spor',),'pa20261219qsj':('opera',),
'pa20261217016':('metro',),'pa20261226z1n':('metro',),
'pa20261223w6n':('fab',1,'duz'),
'pa20261215v5h':('otel',6,'deniz'),'pa20261215yc6':('otel',4,'deniz'),'pa20261219ql8':('otel',4,'deniz'),'pa202612225bh':('villa',15,'deniz'),
'pa20261222fqx':('villa',28,'deniz'),'pa20261212n81':('otel',7),'pa20261223ke9':('ofis2',[11,7]),'pa20261223qhp':('ofis2',[9]),'pa20261223u7c':('ofis2',[8]),
'pa20261226h7u':('villa',26),'pa20261226u77':('villa',22),
'pa20261212dv2':('hast',9),'pa20261212tos':('hast',6),'pa202612120of':('hast',7),'pa20261225l7j':('hast',7),'pa20261221e3h':('hast',7),'pa20261224h2u':('hast',4),
'pa20261216pwt':('hast',5),'pa20261212b9b':('hast',4),'pa20261212pj8':('hast',3),'pa20261221a30':('hast',2),'pa202612142sk':('hast',4),
'pa20261213sfw':('okul',4),'pa202612123wo':('okul',4),'pa202612127ll':('okul',4),'pa20261220m4k':('okul',4),'pa202612258ma':('okul',4),'pa2026122590w':('okul',3),
'pa20261225iz2':('okul',4),'pa20261225w1f':('okul',4),'pa20261222bf8':('ofis2',[5,5]),'pa20261226b3y':('site',5,8),
'pa20261212zik':('ofis2',[6]),'pa202612228v2':('site',3,8),'pa20261224k6b':('site',4,6),'pa20261224n4h':('site',3,7),'pa20261225sg1':('site',2,10),
'pa2026121208i':('site',8,8),'pa20261212agr':('site',4,10),'pa20261212rym':('site',9,10),'pa20261212zc8':('site',9,9),'pa20261212znj':('site',12,7),
'pa20261214s34':('site',7,12),'pa202612152lv':('site',7,13),'pa202612153ad':('site',12,5),'pa20261215ebc':('site',9,5),'pa202612179y1':('site',11,4),
'pa20261217nyx':('site',11,5),'pa202612185pp':('site',6,8),'pa20261219c7v':('site',7,12),'pa20261222c7k':('site',5,9),'pa20261222fjq':('site',11,9),
'pa20261222lg0':('site',6,9),'pa20261222sn7':('site',4,9),'pa202612237nd':('site',11,5),'pa202612237rs':('site',7,4),'pa20261223fvi':('site',3,9),
'pa20261224m8d':('site',9,7),'pa20261224r6k':('site',9,10),'pa20261224t5y':('site',12,5),'pa20261224u7z':('site',10,8),'pa202612257la':('site',5,7),
'pa20261225o4o':('site',6,11),'pa20261226p4b':('site',6,10),'pa20261226t6r':('site',9,5),
'pa2026121224u':('fab',7,'duz'),'pa20261216h3g':('fab',9,'duz'),'pa20261222g03':('fab',1,'depo'),'pa202612144it':('fab',1,'depo'),'pa20261226l9m':('fab',3,'depo'),
'pa202612125op':('fab',1,'testere'),'pa20261212u2r':('fab',2,'duz'),'pa20261213lsd':('fab',2,'testere'),'pa2026121779x':('fab',1,'silo'),'pa20261218i0f':('fab',2,'silo'),
'pa20261219g5h':('fab',2,'testere'),'pa20261221n7a':('fab',2,'depo'),'pa20261224b9t':('fab',1,'silo'),'pa20261224e3f':('fab',2,'silo')}
def kind(d):
    if d['id'] in CFG: return CFG[d['id']]
    t=d.get('tur','')
    return {'Site / toplu konut':('site',6,8),'Konut':('site',3,7),'Otel / AVM':('otel',6),'Sanayi / fabrika':('fab',2,'duz'),'Hastane / okul':('okul',4)}.get(t,('ofis',5))
M={}
def mat(n,c,r=.7,m=0,em=0):
    if n in M: return M[n]
    x=bpy.data.materials.new(n);x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    M[n]=x;return x
CUBE=None
def box(x,y,z,sx,sy,sz,m,rot=0,o=(0,0)):
    c,s=math.cos(rot),math.sin(rot)
    ob=bpy.data.objects.new('b',CUBE[m.name] if m.name in CUBE else mk(m));bpy.context.collection.objects.link(ob)
    ob.location=(o[0]+x*c-y*s,o[1]+x*s+y*c,z+sz/2);ob.scale=(sx,sy,sz);ob.rotation_euler[2]=rot;return ob
def mk(m):
    v=[(a-.5,b-.5,c-.5) for a in(0,1) for b in(0,1) for c in(0,1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new(m.name);me.from_pydata(v,[],f);me.materials.append(m);CUBE[m.name]=me;return me
def cyl(x,y,z,r,h,m,n=40,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z+h/2));o=bpy.context.object;o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    return o
def tree(x,y,R):
    h=R.uniform(4,7);
    for me,z,s in((TR[0],h*.25,(.35,.35,h*.5)),(TR[1+R.randrange(3)],h*.75,(h*.36,h*.36,h*.42))):
        o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);o.location=(x,y,z);o.scale=s;o.rotation_euler[2]=R.random()*6
def blok(x,y,w,d,n,R,rot=0,st='slab',z0=0,fh=3.2,wall=None,o=(0,0)):
    H=n*fh;g=M['glass'];wl=wall or M['white']
    box(x,y,z0,w-1,d-1,H,g,rot,o) if not o==(0,0) else box(x,y,z0,w-1,d-1,H,g,rot)
    for i in range(n+1): box(x,y,z0+i*fh-.18,w+(.9 if st=='slab' else 0),d+(.9 if st=='slab' else 0),.5 if st=='slab' else .9,wl,rot,o)
    c,s=math.cos(rot),math.sin(rot)
    def loc(a,b,sx,sy,m,h=H,z=z0): box(x+(a*c-b*s),y+(a*s+b*c),z,sx,sy,h,m,0,o).rotation_euler[2]=rot
    step=3.6 if st=='slab' else 2.4;k=max(2,round(w/step))
    for i in range(k+1):
        a=-w/2+i*w/k
        if st=='slab' and i%3==1: continue
        for b in(-d/2,d/2): loc(a,b,.35 if st=='slab' else .7,.35,wl)
    k=max(2,round(d/step))
    for i in range(k+1):
        b=-d/2+i*d/k
        if st=='slab' and i%3==1: continue
        for a in(-w/2,w/2): loc(a,b,.35,.35 if st=='slab' else .7,wl)
    loc(-w*.2,0,w*.22+.3,d+.6,M['acc%d'%AC])
    loc(0,0,w*.35,d*.4,M['grey'],2.4,z0+H)
def scene(d):
    global CUBE,TR,AC
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();CUBE={}
    R=random.Random(d['id']);k=kind(d);AC=R.randrange(4);sea='deniz' in k
    mat('white',(.82,.81,.78));mat('grey',(.35,.36,.38));mat('glass',R.choice([(.05,.11,.17),(.07,.15,.19),(.04,.08,.12)]),.08,.55)
    for i,c in enumerate([(.42,.2,.1),(.2,.23,.27),(.5,.4,.28),(.13,.25,.32)]): mat('acc%d'%i,c)
    mat('grass',(.16,.25,.07),.95);mat('land',(.33,.33,.24),1);mat('road',(.1,.1,.11),.9);mat('pave',(.52,.5,.46),.9);mat('ctx',(.6,.58,.55),.95);mat('tile',(.42,.15,.08),.9)
    mat('sea',(.01,.11,.17),.12,.1);mat('trunk',(.16,.09,.05));mat('pool',(.03,.4,.5),.05);mat('metal',(.6,.63,.66),.35,.6);mat('sand',(.62,.52,.36),1);mat('hill',(.2,.25,.15),1);mat('line',(.8,.8,.78))
    TR=[]
    bpy.ops.mesh.primitive_cylinder_add(vertices=6,radius=.5,depth=1);TR.append(bpy.context.object.data);TR[0].materials.append(M['trunk']);bpy.data.objects.remove(bpy.context.object)
    for i,c in enumerate([(.1,.2,.05),(.15,.26,.06),(.07,.16,.07)]):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1);o=bpy.context.object;me=o.data;me.materials.append(mat('leaf%d'%i,c,1))
        for v in me.vertices:v.co*=R.uniform(.82,1.12)
        TR.append(me);bpy.data.objects.remove(o)
    box(0,0,-1,6000,6000,1,M['land'])
    S=60;top=20;t=k[0];keep=[]
    if t=='kule':
        fl=k[1];n=len(fl);S=max(46,26*n);pf=k[2];pw=n*32+10
        blok(0,0,pw,40,pf,R,0,'grid',fh=4.5)
        for i,f in enumerate(fl):
            w=R.uniform(22,27);x=(i-(n-1)/2)*34;y=R.uniform(-5,5);blok(x,y,w,w*R.uniform(.8,1),f,R,0,'slab' if R.random()<.7 else 'grid',z0=pf*4.5)
        top=max(fl)*3.2+pf*4.5;bx,by=pw/2+6,30
    elif t in('site',):
        n,f=k[1],k[2];c=math.ceil(math.sqrt(n*1.5));r=math.ceil(n/c);gx,gy=40,36;S=max(50,c*gx/2+14)
        for i in range(n):
            x=(i%c-(c-1)/2)*gx+(gx/2 if i//c%2 and n%c==0 else 0)*.4;y=(i//c-(r-1)/2)*gy
            ff=max(2,f+R.choice([-1,0,0,1]) if f>5 else f);blok(x,y,24,15,ff,R,0,'slab');keep.append((x,y,15,11))
        top=f*3.2+6;bx,by=c*gx/2+6,r*gy/2+4
        box(c*gx/2-6,-(r*gy/2)-3,0.1,14,7,.15,M['pool'])
    elif t=='villa':
        n=k[1];c=math.ceil(math.sqrt(n*2));r=math.ceil(n/c);g=22;S=c*g/2+8
        for i in range(n):
            x=(i%c-(c-1)/2)*g;y=(i//c-(r-1)/2)*24;blok(x,y,11,9,2,R,0,'slab',fh=3.1);box(x+4,y-8.5,.08,6,3.2,.15,M['pool']);keep.append((x,y,8,11))
        top=9;bx,by=c*g/2,r*12+2
    elif t in('ofis','ofis2'):
        fl=[k[1]] if t=='ofis' else k[1];n=len(fl);S=44
        for i,f in enumerate(fl): blok((i-(n-1)/2)*40,0,44 if t=='ofis' else 28,20,f,R,0,'grid' if t=='ofis' else 'slab',fh=3.7 if t=='ofis' else 3.2)
        if t=='ofis': box(0,-13,4,16,8,.5,M['white']);[box(a,-16.5,0,.5,.5,4,M['white']) for a in(-7,7)]
        top=max(fl)*3.7;bx,by=(26 if t=='ofis' else n*20),16
    elif t=='hast':
        f=k[1];blok(0,10,78,18,f,R,0,'grid',fh=3.8)
        for x in(-28,0,28) if f>5 else (-24,24): blok(x,-10,16,24,max(2,f-2),R,0,'grid',fh=3.8)
        box(0,-26,4.2,18,9,.6,M['white']);[box(a,-30,0,.6,.6,4.2,M['white']) for a in(-8,8)]
        red=mat('red',(.6,.03,.03));H=f*3.8;box(30,0.4,H-7,1.6,.4,5,red);box(30,.4,H-5.3,5,.4,1.6,red)
        S=54;top=H;bx,by=44,30
    elif t=='okul':
        f=k[1];blok(0,12,60,14,f,R,0,'grid',fh=3.7);blok(-23,-8,14,26,f-1,R,0,'grid',fh=3.7)
        box(12,-12,.05,30,17,.12,M['tile']);box(12,-12,.1,26,.3,.14,M['line']);box(12,-12,.1,.3,14,.14,M['line']);S=46;top=f*3.7;bx,by=34,24
    elif t=='otel':
        f=k[1];blok(0,8,70,15,f,R,0,'slab');blok(-34,-10,14,24,max(2,f-1),R,0,'slab');blok(34,-10,14,24,max(2,f-1),R,0,'slab')
        box(0,-14,.08,34,12,.15,M['pool']);S=54;top=f*3.2;bx,by=46,26
        for i in range(14): cyl(-17+(i%7)*5.6,-22.5-(i//7)*3,2.2,1.4,.7,M['line'],12,.1)
    elif t=='fab':
        n,st=k[1],k[2];w,dp=(96,54) if n==1 else (58,40) if n<=3 else (38,28);c=min(n,3);r=math.ceil(n/c);S=max(58,c*(w+10)/2+8)
        for i in range(n):
            x=(i%c-(c-1)/2)*(w+10);y=(i//c-(r-1)/2)*(dp+14);h=11;box(x,y,0,w,dp,h,M['metal']);box(x,y,h-2.2,w+.3,dp+.3,1.6,M['acc%d'%AC]);keep.append((x,y,w/2+3,dp/2+5))
            blok(x-w/2+9,y-dp/2-3,18,9,2,R,0,'grid',fh=4)
            for j in range(int((w-26)//10)): box(x-w/2+26+j*10,y-dp/2,0,5.5,.6,5,M['grey'])
            if st=='testere':
                for j in range(int(w//10)):
                    o=box(x-w/2+5.5+j*10,y,h,8,dp-2,2.6,M['glass']);o.rotation_euler[1]=.3
            else:
                for j in range(int(w//12)):
                    for q in(-1,1): box(x-w/2+8+j*12,y+q*dp/4,h,5,3,.7,M['glass'])
            if st=='silo':
                for j in range(5): cyl(x+w/2+7,y-dp/2+6+j*9,0,3.8,17,M['metal']);
                cyl(x+w/2-6,y+dp/2-6,0,1.6,32,M['white'],r2=1.1)
        top=16;bx,by=c*(w+10)/2+8,r*(dp+14)/2+6
    elif t=='stad':
        N=64
        for i in range(N):
            a=2*math.pi*i/N;cx,cy=math.cos(a),math.sin(a)
            for j in range(6): box((44+j*4)*cx,(33+j*4)*cy,0,4.4,6.6,3+j*2.6,M['white'] if j<5 else M['acc%d'%AC],0).rotation_euler[2]=math.atan2(cy,cx)
            o=box(58*cx,47*cy,20.5,20,6.4,.5,M['metal']);o.rotation_euler=(0,-.12,math.atan2(cy,cx))
        box(0,0,.05,70,46,.2,M['grass']);[box(0,b,.2,66,.4,.1,M['line']) for b in(-21,21)];[box(a,0,.2,.4,42,.1,M['line']) for a in(-33,0,33)]
        S=74;top=22;bx,by=74,62
    elif t in('spor','opera'):
        n=1 if t=='spor' else 3
        for i in range(n):
            w=62 if n==1 else 58-i*13;o=cyl(0 if n==1 else -12+i*18,0,0,1,1,M['metal' if n==1 else 'white'],64);o.data.transform(__import__('mathutils').Matrix.Rotation(math.pi/2,4,'Y'));o.scale=(44 if n==1 else 20,w/2,14 if n==1 else 26-i*6);o.location=(0 if n==1 else -18+i*20,0,0)
            for p in o.data.polygons:p.use_smooth=True
        box(0,0,0,40 if n==1 else 74,66 if n==1 else 62,6,M['glass']);box(0,0,6,43 if n==1 else 78,69 if n==1 else 66,.8,M['white']);S=52;top=20;bx,by=42,38
    elif t=='metro':
        for q in(-1,1):
            box(0,q*9,0,110,7,1.2,M['pave']);box(0,q*9,7,96,10,.5,M['white'])
            for j in range(12): box(-44+j*8,q*9,1.2,.5,.5,5.8,M['grey'])
        for q in(-2.6,2.6):
            [box(0,q+e,.05,260,.18,.25,M['metal']) for e in(-.75,.75)]
        for j in range(4): box(-33+j*21,-2.6,.5,20,3,3.6,M['line']);box(-33+j*21,-2.6,2,18.5,3.06,1.2,M['glass']);box(-33+j*21,-2.6,.9,20.05,3.08,.5,M['acc0'])
        blok(0,24,40,14,2,R,0,'grid',fh=4.5);box(-24,4,8,5,44,3,M['glass']);S=54;top=12;bx,by=52,34
    elif t=='avm':
        blok(0,0,84,46,3,R,0,'grid',fh=5.5);box(0,0,16.5,24,46.6,5,M['glass']);box(0,-24,0,26,4,19,M['acc%d'%AC]);S=56;top=20;bx,by=48,32
    elif t=='otopark':
        for i in range(k[1]+1): box(0,0,i*3,56,32,.9,M['white']);
        for i in range(8):
            for q in(-15.5,15.5): box(-27+i*7.7,q,0,.7,.7,15,M['grey'])
        for i in range(k[1]*8): box(-24+(i%8)*6.8,-12,(i//8)*3+.9,2,4.4,1.4,R.choice([M['red'] if 'red' in M else mat('red',(.5,.04,.03)),M['line'],M['grey'],M['acc3']]))
        S=42;top=16;bx,by=34,22
    elif t=='carsi':
        for i in range(5): blok(0,(i-2)*20,90,10,2,R,0,'grid',fh=4)
        S=58;top=9;bx,by=50,52
    elif t=='itfaiye':
        blok(-14,0,26,16,k[1],R,0,'grid',fh=3.8);box(14,0,0,32,16,7,M['white']);r=mat('red',(.6,.04,.03))
        for i in range(4): box(2.5+i*7.6,-8.1,0,5.6,.4,5,r)
        box(8,-17,.8,2.8,8,2.6,r);box(8,-20,.8,2.7,2,1.8,M['glass']);box(30,2,0,6,6,18,M['white']);S=38;top=18;bx,by=36,24
    elif t=='konak':
        box(0,0,0,44,22,11,mat('ochre',(.72,.55,.36)));box(0,0,11,46,24,.8,M['white']);o=cyl(0,0,11.8,1,6,M['tile'],4,.35);o.data.transform(__import__('mathutils').Matrix.Rotation(math.pi/4,4,'Z'));o.scale=(33,17.5,1)
        for p_ in o.data.polygons:p_.use_smooth=False
        for q in(-11.1,11.1):
            for i in range(9):
                for z in(1.6,7): box(-19+i*4.75,q,z,1.7,.3,2.9,M['glass']);box(-19+i*4.75,q,z-.3,2.2,.5,.3,M['white'])
        for a in(-6,-2,2,6): cyl(a,-14,0,.5,7,M['white'],16)
        box(0,-13,7,16,5,1,M['white']);S=36;top=18;bx,by=28,20
    # arsa, yol, çevre
    box(0,0,-.5,bx*2+10,by*2+10,.55,M['grass']);box(0,0,-.5,bx*2-2,by*2-2,.58,M['pave'] if t not in('villa','site','otel','stad') else M['grass'])
    ry=-(by+14);box(0,ry,-.5,2400,11,.56,M['road']);[box(-300+i*9,ry,.02,4,.25,.06,M['line']) for i in range(67)]
    rx=bx+16;box(rx,-600+by+8 if sea else 0,-.5,10,1200 if sea else 2400,.54,M['road'])
    for i in range(int((bx*2)//6)):
        for q in(-1,1):
            if R.random()<.8: tree(-bx+i*6+R.uniform(-1,1),q*(by+2.5),R)
    for i in range(int((by*2)//7)):
        for q in(-1,1):
            if R.random()<.8: tree(q*(bx+2.5),-by+i*7,R)
    if t in('site','villa'):
        for i in range(90):
            x,y=R.uniform(-bx,bx),R.uniform(-by,by)
            if all(abs(x-a)>c+1 or abs(y-b)>e+1 for a,b,c,e in keep): tree(x,y,R)
    for i in range(150 if top<60 else 420):
        x,y=R.uniform(-420,420),R.uniform(-140 if sea else -90,by+24 if sea else 460)
        if abs(x)<bx+26 and abs(y)<by+24 or abs(y-ry)<16 or abs(x-rx)<14: continue
        if sea and y>by+24: continue
        h=R.choice([6,9,9,12,15,18]) if t not in('fab','villa') else R.choice([4,6,7]);w=R.uniform(11,18);b=box(x,y,0,w,R.uniform(10,15),h,M['ctx'])
        if R.random()<.6: box(x,y,h,w+.6,b.scale[1]+.6,.8,M['tile'])
    for i in range(0 if sea else 160):
        x,y=R.uniform(-300,300),R.uniform(by+20,400)
        if abs(x-rx)>9: tree(x,y,R)
    for i in range(13):
        a=(i-6)*260;o=cyl(a+R.uniform(-60,60),R.uniform(2300,2700) if sea else R.uniform(1300,1700),-20,R.uniform(420,640),R.uniform(60,150),M['hill'],24,R.uniform(10,50))
    if sea:
        box(0,by+36+1000,-.4,6000,2000,.6,M['sea']);box(0,by+24,-.4,3000,30,.62,M['sand'])
    # ışık + kamera
    sc=bpy.context.scene;w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');cr=nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0]);e=cr.color_ramp.elements;warm=R.random()<.35
    e[0].position=0;e[0].color=(.95,.78,.62,1) if warm else (.55,.74,.95,1);e[1].position=.45;e[1].color=(.1,.3,.7,1);bg.inputs[1].default_value=.85
    l=bpy.data.lights.new('s','SUN');l.energy=3.4;l.angle=.02;l.color=(1,.86,.7) if warm else (1,.95,.87);lo=bpy.data.objects.new('s',l);sc.collection.objects.link(lo);lo.rotation_euler=(math.radians(52),0,math.radians(R.choice([-48,-35,38])))
    cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=34;cam.clip_end=5000
    sd=R.choice([-1,1])*R.uniform(.45,.75);tz=top*.42;need=max((S+12)/.44,(top*.62+10)/.245)
    el=.30 if top>60 else .36 if t not in('site','villa','stad','fab','carsi') else .55
    co.location=(math.sin(sd)*need*math.cos(el),-math.cos(sd)*need*math.cos(el),tz+need*math.sin(el)*(.75 if top>60 else 1));co.rotation_euler=(Vector((0,0,tz))-co.location).to_track_quat('-Z','Y').to_euler()
    sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=40;cy.use_denoising=True;cy.max_bounces=4;cy.use_adaptive_sampling=True
    sc.render.resolution_x=960;sc.render.resolution_y=480;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.25
    sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=84;sc.render.filepath=os.path.abspath(f"r3/{d['id']}.jpg");bpy.ops.render.render(write_still=True)
P=[p['data'] for p in json.load(open('proj.json'))];ids=[]
if len(sys.argv)==3 and sys.argv[1]=='part': P=P[int(sys.argv[2])::2]
else: ids=sys.argv[1:]
for d in P:
    if (ids and d['id'] not in ids) or (not ids and os.path.exists(f"r3/{d['id']}.jpg")): continue
    t=time.time()
    try: scene(d);print('OK',d['id'],kind(d),round(time.time()-t,1),flush=True)
    except Exception as e:
        import traceback;traceback.print_exc();print('ERR',d['id'],e,flush=True)
