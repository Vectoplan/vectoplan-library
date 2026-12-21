"""Build the bundled VECTOPLAN planting and street furniture catalogue in metres.

The meshes are authored here, require no external models and use the glTF Y-up axis.
Run with standard Python. The generator is never invoked by a web request.
"""
import json
from math import cos, sin, tau, sqrt
from pathlib import Path
import random
import struct

OUT=Path(__file__).resolve().parents[1]/"render_assets"
rng=random.Random(437)
rand=rng.uniform
up=(0,1,0)
bark=(.113,.065,.037)
metal=(.051,.065,.082)
oak=(.40,.175,.064)
dark=(.035,.093,.017)
leaf=(.100,.211,.028)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def scale(a,f):
    return tuple(x*f for x in a)


def unit(a):
    return scale(a,1/max(1e-8,sqrt(sum(x*x for x in a))))


def cross(a,b):
    x,y,z=a
    u,v,w=b
    return (y*w-z*v,z*u-x*w,x*v-y*u)


def radial(angle,r,height=0):
    return (cos(angle)*r,height,sin(angle)*r)


class Model:
    def __init__(self):
        self.data=bytearray()
        self.bounds=[[1e8]*3,[-1e8]*3]

    def face(self,points,colour):
        normal=unit(cross(sub(points[1],points[0]),sub(points[2],points[0])))
        rgb=bytes(max(1,min(255,round(value*255))) for value in colour)
        for idx in ([0,1,2,0,2,3] if len(points)==4 else [0,1,2]):
            point=points[idx]
            for i,v in enumerate(point):
                self.bounds[0][i]=min(v,self.bounds[0][i])
                self.bounds[1][i]=max(v,self.bounds[1][i])
            self.data.extend(struct.pack("<6f",*point,*normal)+rgb+b"\xff")

    def pole(self,start,end,base,tip,colour,sides=7):
        axis=unit(sub(end,start))
        u=unit(cross(axis,up if abs(axis[1])<.9 else (1,0,0)))
        v=cross(axis,u)
        ring=[add(scale(u,cos(tau*i/sides)),scale(v,sin(tau*i/sides))) for i in range(sides)]
        for i,p in enumerate(ring):
            q=ring[i-1]
            self.face([add(start,scale(q,base)),add(start,scale(p,base)),add(end,scale(p,tip)),add(end,scale(q,tip))],
                      scale(colour,rand(.82,1.08)))
            self.face([end,add(end,scale(q,tip)),add(end,scale(p,tip))],colour)

    def bar(self,x,y,z,w,h,d,colour):
        p=[(x+i*w/2,y+j*h/2,z+k*d/2) for i in (-1,1) for j in (-1,1) for k in (-1,1)]
        for face in [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]:
            self.face([p[i] for i in face],colour)

    def crown(self,centre,size,count,base,span):
        # Each leaf is a tapered diamond tilted away from its branch.
        for _ in range(count):
            angle=rand(0,tau)
            y=rand(-1,1)
            offset=radial(angle,sqrt(1-y*y),y)
            r=rand(.16,1)**.42
            p=add(centre,tuple(x*f*r for x,f in zip(offset,size)))
            a=angle+rand(-1.25,1.25)
            t=span*rand(.55,1.22)
            end=radial(a,t,rand(-.8,.65)*t)
            lateral=radial(a+1.57,t*.41,rand(-.25,.25)*t)
            tint=scale(base,rand(.52,1.5)*(1+.28*y))
            self.face([sub(p,end),sub(p,lateral),add(p,end),add(p,lateral)],tint)

    def save(self,key):
        count=len(self.data)//28
        doc={"asset":{"version":"2.0","generator":"VECTOPLAN"},"scene":0,"scenes":[{"nodes":[0]}],
             "nodes":[{"mesh":0,"name":key}],"meshes":[{"primitives":[{"attributes":{"POSITION":0,"NORMAL":1,"COLOR_0":2},"material":0}]}],
             "materials":[{"name":key,"doubleSided":True,"pbrMetallicRoughness":{"metallicFactor":0,"roughnessFactor":.79}}],
             "buffers":[{"byteLength":len(self.data)}],
             "bufferViews":[{"buffer":0,"byteLength":len(self.data),"byteStride":28,"target":34962}],
             "accessors":[{"bufferView":0,"componentType":5126,"type":"VEC3","count":count,"min":self.bounds[0],"max":self.bounds[1]},
                          {"bufferView":0,"componentType":5126,"byteOffset":12,"type":"VEC3","count":count},
                          {"bufferView":0,"componentType":5121,"normalized":True,"byteOffset":24,"type":"VEC4","count":count}]}
        meta=json.dumps(doc,separators=(",",":")).encode()
        meta+=b" "*(-len(meta)%4)
        head=struct.pack("<4sIIII",b"glTF",2,28+len(meta)+len(self.data),len(meta),0x4e4f534a)
        (OUT/(key+".glb")).write_bytes(head+meta+struct.pack("<II",len(self.data),0x004e4942)+self.data)


# German title, taxon, crown habit, nominal height/radius, foliage reflectance.
TREES={
    "oak":("Eiche","Quercus robur","breit",7.6,3.05,(.087,.18,.029)),
    "birch":("Birke","Betula pendula","hängend",9.1,1.76,(.175,.294,.048)),
    "maple":("Ahorn","Acer platanoides","rund",7.35,2.52,(.142,.237,.024)),
    "beech":("Rotbuche","Fagus sylvatica","oval",10,3.12,(.073,.164,.015)),
    "copperbeech":("Blutbuche","Fagus sylvatica Purpurea","breit",8.7,3.28,(.152,.036,.041)),
    "lime":("Winterlinde","Tilia cordata","oval",9.4,2.82,(.157,.261,.046)),
    "poplar":("Säulenpappel","Populus nigra Italica","schmal",13,1.42,(.112,.221,.042)),
    "apple":("Apfelbaum","Malus domestica","breit",4.1,1.94,(.108,.213,.035)),
    "cherry":("Zierkirsche","Prunus serrulata","Blüte",4.9,2.26,(.79,.402,.431)),
    "willow":("Trauerweide","Salix alba Tristis","hängend",7.2,3.22,(.152,.245,.054)),
    "plane":("Platane","Platanus × acerifolia","breit",10,3.7,(.122,.236,.036)),
    "redmaple":("Herbstahorn","Acer rubrum","rund",6.4,2.28,(.54,.085,.014)),
    "pine":("Kiefer","Pinus sylvestris","Schirm",10.1,2.76,(.052,.128,.071)),
    "spruce":("Fichte","Picea abies","Kegel",11.4,2.45,(.037,.101,.048)),
    "fir":("Blautanne","Abies concolor","Kegel",8.1,2,(.092,.194,.176)),
    "cypress":("Zypresse","Cupressus sempervirens","Säule",6.3,.77,(.032,.094,.035)),
}


def tree(key):
    _,_,form,h,r,col=TREES[key]
    m=Model()
    conifer=form in ("Kegel","Säule")
    wood=(.52,.46,.39) if key=="birch" else bark
    girth=min(h*.023,r*.085)
    foot=(0,0,0)
    # Flared roots, tapered trunk with a small compound lean.
    for i in range(7):
        m.pole(radial(i*.898,girth*rand(1.42,1.92),.016), (0,girth*1.72,0),girth*.19,girth*.76,scale(wood,.63))
    start=.52 if key=="pine" else .067 if conifer else .26
    joints=[foot]
    for j in range(1,21):
        t=j/20
        tip=radial(t*4,r*t*.075,h*t*.95)
        m.pole(foot,tip,girth*(1.051-t)*(1.36 if j==1 else 1),girth*(1.001-t),wood,12)
        foot=tip
        joints.append(tip)
    if key=="birch":
        for _ in range(55):
            i=rng.randrange(1,11)
            y=rand(0,1)
            p=add(joints[i],scale(sub(joints[i+1],joints[i]),y))
            b=girth*(1.007-(i+y)/20)
            m.pole(p,add(p,(0,rand(.01,.048),0)),b,b,bark,10)
    n=48 if conifer else 28
    for i in range(n):
        t=i/n
        f=start+(.93-start)*t
        j=int(f*20)
        root=add(joints[j],scale(sub(joints[j+1],joints[j]),f*20-j))
        a=i*2.39996+rand(-.31,.31)
        envelope={"Kegel":1-t*.94,"Schirm":1-.36*t,"breit":1-.74*t**2,
                  "Säule":1-.86*t**3}.get(form,(.74+.28*sin(4*t))*(1-.65*t**4))
        size=r*envelope*rand(.7,1.05)
        rise=h*(-.012 if conifer else rand(.075,.16)*(1-.55*t))
        joint=add(root,radial(a,size*.44,rise*.52))
        m.pole(root,joint,girth*.48*(1-t*.8),girth*.17*(1-t*.7),wood,7)
        for k in range(4):
            angle=a+(k-1.5)*.37
            tip=add(joint,radial(angle,size*rand(.36,.63),rise*rand(.2,.8)))
            m.pole(joint,tip,girth*.16*(1-.65*t),.006,wood,5)
            tone=scale(col,rand(.65,1.19)*(.78+.36*t))
            # Individual sprays grow from connected secondary twigs, with gaps between clusters.
            for l in range(4):
                base=add(joint,scale(sub(tip,joint),.28+l*.24))
                d=angle+(-1 if l%2 else 1)*rand(.65,1.5)
                radius=min(.78,r*.28)*(.84-.41*t) if conifer else min(.89,r*.26)
                end=add(base,radial(d,radius*rand(.4,1),rand(-.38,.98)*radius))
                m.pole(base,end,.012,.003,wood,3)
                length=min(.12,.044+h*.007)
                if form=="hängend":
                    tail=add(end,radial(d,.13,-rand(.36,1.78 if key=="willow" else .94)))
                    m.pole(end,tail,.009,.002,bark,3)
                    for q in range(4):
                        p=add(end,scale(sub(tail,end),q/3))
                        m.crown(p,(.21,.25,.21),12,tone,length*.76)
                elif conifer:
                    m.crown(end,(radius,.29,radius),25,tone,length*.87)
                else:
                    m.crown(end,(radius*.74,.47,radius*.74),52,tone,length)
                    if l%2==0:
                        m.crown(base,(radius*.72,.31,radius*.63),23,scale(tone,.64),length*1.14)
    return m


def bench():
    m=Model()
    for x in (-.68,.68):
        for z in (-.19,.19):
            m.bar(x,.21,z,.065,.42,.065,metal)
            m.bar(x,.018,z,.14,.036,.13,metal)
        m.bar(x,.39,0,.08,.065,.5,metal)
        m.bar(x,.65,-.215,.06,.53,.056,metal)
    for i in range(5):
        m.bar(0,.445,-.193+i*.097,1.84,.045,.085,scale(oak,rand(.76,1.24)))
    for i in range(3):
        m.bar(0,.63+i*.112,-.16,1.84,.102,.045,scale(oak,rand(.76,1.24)))
    return m


def planting(kind):
    m=Model()
    if kind=="ornamental":
        for i in range(670):
            a=rand(0,tau)
            root=radial(a,rand(.01,.175))
            height=rand(.17,.61)
            bend=rand(.08,.38)
            width=radial(a+1.57,.008)
            mid=add(root,radial(a,bend*.35,height*.74))
            tip=add(root,radial(a,bend,height))
            col=scale((.33,.38,.084),rand(.53,1.32))
            m.face([sub(root,width),add(root,width),add(mid,width),sub(mid,width)],col)
            m.face([sub(mid,width),add(mid,width),tip],col)
        return m
    if kind=="planter":
        m.pole((0,0,0),(0,.57,0),.28,.385,metal,24)
        m.pole((0,.54,0),(0,.6,0),.402,.402,(.15,.16,.17),24)
        m.pole((0,.6,0),(0,.61,0),.357,.357,bark,24)
        m.crown((0,.93,0),(.49,.48,.49),1750,leaf,.056)
    if kind=="shrub":
        for i in range(13):
            end=radial(i*2.4,rand(.14,.55),rand(.31,.9))
            m.pole((0,0,0),end,.02,.004,bark,4)
            m.crown(end,(.36,.32,.36),190,scale(leaf,.77),.065)
    if kind=="hedge":
        for i in range(7):
            x=-.94+i*.31
            m.pole((x,0,0),(x,1.17,0),.035,.007,bark,5)
            for y in (.31,.64,.98):
                m.crown((x,y,0),(.35,.34,.36),190,scale(dark,rand(1.05,1.95)),.072)
    return m


OBJECTS={
    "bench":("Gartenbank","Möbel","Sitzbank"),
    "stool":("Hocker","Möbel","Sitzmöbel"),
    "table":("Esstisch","Möbel","Gartentisch"),
    "lounger":("Loungesessel","Möbel","Sitzmöbel"),
    "sofa":("Sofa","Möbel","Sitzmöbel"),
    "chair":("Terrassenstuhl","Möbel","Sitzmöbel"),
    "parasol":("Sonnenschirm","Möbel","Sonnenschutz"),
    "planter":("Pflanzkübel","Natur","Topfpflanze"),
    "shrub":("Strauch","Natur","Gehölz"),
    "hedge":("Hecke","Natur","Gehölz"),
    "ornamental":("Ziergras","Natur","Gras"),
    "lavender":("Lavendel","Natur","Staude"),
    "box":("Buchskugel","Natur","Gehölz"),
    "pergola":("Pergola","Außenraum","Holzbau"),
    "bollard":("Poller","Außenraum","Stahl"),
    "fence":("Lamellenzaun","Außenraum","Zaun"),
    "bin":("Abfallkorb","Außenraum","Stadtmöbel"),
    "rack":("Radbügel","Mobilität","Fahrradständer"),
    "rail":("Geländer","Außenraum","Stahl"),
    "trough":("Pflanztrog","Außenraum","Beton"),
}


def object_model(key):
    if key=="bench":
        return bench()
    if key in ("shrub","hedge","ornamental","planter"):
        return planting(key)
    m=Model()
    stone=(.36,.355,.33)
    linen=(.71,.66,.54)
    if key in ("stool","table","lounger","sofa","chair"):
        w,d,y={"stool":(.44,.44,.44),"table":(1.86,.94,.75),"lounger":(.9,.84,.34),
               "chair":(.51,.52,.45),"sofa":(2.12,.84,.34)}[key]
        for x in (-1,1):
            for z in (-1,1):
                m.bar(x*(w/2-.055),y/2,z*(d/2-.055),.06,y,.06,metal)
            m.bar(x*(w/2-.055),y-.055,0,.052,.054,d-.04,metal)
        n=round(d/.084)
        for i in range(n):
            m.bar(0,y-.014,(i+.5-n/2)*d/n,w,.028,d/n-.006,scale(oak,rand(.87,1.12)))
        if key=="chair":
            for x in (-.20,.20):
                m.bar(x,.67,-.23,.04,.47,.04,metal)
            for i in range(3):
                m.bar(0,.68+i*.093,-.195,w,.085,.03,oak)
        if key in ("sofa","lounger"):
            for x in (-1,1):
                m.bar(x*(w/2-.045),y+.12,0,.09,.28,d,oak)
            n=3 if key=="sofa" else 1
            span=(w-.19)/n
            for i in range(n):
                x=(i+.5-n/2)*span
                m.bar(x,y+.069,.065,span-.012,.138,d-.15,linen)
                m.bar(x,y+.234,-d/2+.065,span-.012,.468,.13,linen)
    if key=="parasol":
        m.pole((0,0,0),(0,.08,0),.34,.34,stone,24)
        m.pole((0,.08,0),(0,2.52,0),.028,.024,oak,12)
        for i in range(12):
            p,q=[radial(k*tau/12,1.49,2.02) for k in (i,i+1)]
            m.pole((0,2.47,0),p,.015,.008,metal,4)
            m.face([p,q,(0,2.52,0)],scale(linen,rand(.83,1)))
            m.face([p,q,add(q,(0,-.08,0)),add(p,(0,-.08,0))],linen)
    if key in ("fence","rail","rack"):
        r,y={"fence":(.96,1.74),"rail":(.96,1.05),"rack":(.44,.79)}[key]
        for x in (-r,r):
            m.pole((x,0,0),(x,y,0),.031,.031,metal,12)
        m.pole((-r-.026,y,0),(r+.026,y,0),.032,.032,metal,12)
        if key=="fence":
            for i in range(18):
                m.bar(0,.12+i*.09,0,1.87,.074,.025,scale(oak,rand(.72,1.14)))
        if key=="rail":
            for i in range(17):
                x=(i-8)*.108
                m.pole((x,.1,0),(x,y,0),.012,.012,metal)
            m.bar(0,.1,0,1.9,.04,.04,metal)
    if key=="pergola":
        for x in (-1.6,1.6):
            for z in (-1.2,1.2):
                m.bar(x,1.18,z,.13,2.36,.13,oak)
            m.bar(x,2.43,0,.13,.14,2.94,oak)
        for i in range(15):
            m.bar(0,2.58,(i-7)*.2,3.8,.16,.069,scale(oak,rand(.8,1.2)))
    if key=="bin":
        m.pole((0,0,0),(0,.78,0),.22,.22,metal,30)
        for i in range(22):
            p=radial(tau*i/22,.23,.09)
            m.pole(p,add(p,(0,.63,0)),.028,.028,oak,6)
        m.pole((0,.78,0),(0,.79,0),.18,.18,(.008,)*3,30)
    if key=="bollard":
        m.pole((0,0,0),(0,.91,0),.077,.077,metal,24)
        for y in (.71,.8):
            m.pole((0,y,0),(0,y+.04,0),.078,.078,linen,24)
    if key=="trough":
        m.bar(0,.25,0,1.56,.5,.49,stone)
        m.bar(0,.501,0,1.45,.002,.378,bark)
        for i in range(4):
            m.crown(((i-1.5)*.37,.59,0),(.24,.24,.21),620,leaf,.056)
    if key=="box":
        m.pole((0,0,0),(0,.6,0),.032,.012,bark)
        m.crown((0,.47,0),(.41,.41,.41),4600,dark,.042)
    if key=="lavender":
        m.crown((0,.19,0),(.33,.17,.33),1300,(.119,.182,.113),.051)
        for i in range(145):
            p=radial(i*2.4,rand(.03,.38),rand(.29,.56))
            m.pole((0,0,0),p,.003,.002,leaf,3)
            m.pole(p,add(p,(0,.079,0)),.012,.006,scale((.26,.092,.39),rand(.66,1.4)),5)
    return m


def build(key):
    rng.seed("vectoplan/2/"+key)
    if key in TREES:
        model=tree(key)
        name,taxon,habit,*_=TREES[key]
        conifer=key in ("pine","fir","spruce","cypress")
        group,kind="Natur","Nadelbaum" if conifer else "Laubbaum"
    else:
        model=object_model(key)
        name,group,kind=OBJECTS[key]
    # Ground every model at its lowest vertex, retaining the trunk pivot.
    bottom=model.bounds[0][1]
    if bottom:
        for i in range(4,len(model.data),28):
            y=struct.unpack_from("<f",model.data,i)[0]
            struct.pack_into("<f",model.data,i,y-bottom)
        model.bounds[0][1]=0
        model.bounds[1][1]-=bottom
    model.save(key)
    w,h,d=[round(x,3) for x in sub(*reversed(model.bounds))]
    meta=dict(schemaVersion=1,id="vp-"+key,name=name,category=group,type=kind,
              model=key+".glb",unit="m",upAxis="Y",width=w,height=h,depth=d,
              pivot=[0,0,0],bounds=[[round(x,4) for x in p] for p in model.bounds],
              spacing=round(max(w,d)*1.04,2),scaleRange=[1,1],triangles=len(model.data)//84)
    if key in TREES:
        meta.update(species=taxon,habit=habit,crownDiameter=max(w,d),evergreen=conifer,
                    spacing=round(max(w,d)*.88,2),scaleRange=[.78,1.15])
    (OUT/(key+".json")).write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    OUT.mkdir(exist_ok=True)
    for name in (*TREES,*OBJECTS):
        build(name)
