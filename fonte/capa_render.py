"""Imagem da capa: lê site/model.json e renderiza no Blender (módulo bpy). Uso: python capa_render.py saída.jpg largura altura amostras câmera"""
import bpy,sys,math,json,random,collections
from mathutils import Vector
out,W,H,spp,name=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
M=json.load(open('site/model.json')); COR=M['M']; random.seed(4)
CAM={'a':((27,-14,4.6),(10.2,6,1.7),30),'b':((-7,-13,4.4),(8.5,6,1.6),30),'c':((12,-19,4.2),(10,6,1.9),30),'d':((25,-15,11),(10,9,.6),32),'e':((-4,-14,8),(10,8,1.0),30),'f':((-2.5,-12.5,8.6),(9.6,8,.5),35),'i':((-2.6,-14.2,8.0),(10.2,8,1.75),34),'g':((-1,-15,7),(10,8,.9),37),'h':((23,-14,8.2),(9.5,8,.6),35)}
for a in sys.argv[6:]: exec(a)
cam,tgt,lens=CAM[name]
OUT=('arr','bal','cin','ele','fos','gab','gas','inst','mbr','mpil','pil','pit','poco','prov','sap','toco','vg')
hide=lambda g:any(g.startswith(q) for q in OUT)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
lin=lambda c:(lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(int(c,16)/255)
mats={}
NOISE={'grama':(14,.6),'mato':(9,.6),'terra':(9,.7),'estrada':(11,.75),'calcada':(5,.9),'pedra':(9,.5),'fach':(1.6,.9),'muro':(1.2,.93),'branco':(1.2,.94),'concreto':(3,.8),'paver':(6,.75),'tronco':(9,.5),'cobogo':(3,.85),'piso':(2,.9)}
def mat(k):
    if k in mats: return mats[k]
    h=COR[k]; c=[lin(h[i:i+2]) for i in(0,2,4)]
    if k=='grama': c=[.075,.155,.03]
    if k=='mato': c=[.06,.12,.028]
    if k=='muro': c=[.66,.63,.57]
    m=bpy.data.materials.new(k); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); I=b.inputs
    I['Base Color'].default_value=(*c,1); I['Roughness'].default_value=.75; N=nt.nodes.new; Lk=nt.links.new
    geo=N('ShaderNodeNewGeometry')
    if k in('vidro','vidroesc','cristal'):
        nt.nodes.remove(b); o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); t=N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.62,.74,.76,1); g=N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.02; fr=N('ShaderNodeFresnel'); fr.inputs[0].default_value=1.9; x=N('ShaderNodeMixShader'); Lk(fr.outputs[0],x.inputs[0]); Lk(t.outputs[0],x.inputs[1]); Lk(g.outputs[0],x.inputs[2]); Lk(x.outputs[0],o.inputs[0])
    elif k in('agua','aguap'):
        I['Base Color'].default_value=(.05,.32,.38,1); I['Roughness'].default_value=.04; nz=N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; Lk(geo.outputs['Position'],nz.inputs['Vector']); Lk(nz.outputs[0],bp.inputs['Height']); Lk(bp.outputs[0],I['Normal'])
    elif k in('metal','inox','preto','moldura'): I['Metallic'].default_value=.4 if k!='preto' else 0; I['Roughness'].default_value=.4
    elif k=='carro': I['Roughness'].default_value=.18; I['Coat Weight'].default_value=1
    elif k in('porcelanato','tampo','cinza'): I['Roughness'].default_value=.25
    elif k=='led': I['Emission Color'].default_value=(1,.78,.5,1); I['Emission Strength'].default_value=2
    if k in NOISE:
        s,d=NOISE[k]; nz=N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=s; nz.inputs['Detail'].default_value=9; cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position,e[1].position=.35,.65; e[0].color=(*[v*d for v in c],1); e[1].color=(*[min(1,v*(2-d)) for v in c],1); Lk(geo.outputs['Position'],nz.inputs['Vector']); Lk(nz.outputs[0],cr.inputs[0]); Lk(cr.outputs[0],I['Base Color'])
        bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35 if k in('grama','mato','estrada','pedra','terra') else .06; bp.inputs['Distance'].default_value=.05; Lk(nz.outputs[0],bp.inputs['Height']); Lk(bp.outputs[0],I['Normal'])
    if k in('madeira','madeira2','porta','deck','deckc','madeirapiso','painel'):
        mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.2,1.2,14) if k in('madeira',) else (14,14,1.2); nz=N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=8; cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position,e[1].position=.3,.7; e[0].color=(*[v*.55 for v in c],1); e[1].color=(*[min(1,v*1.25) for v in c],1); Lk(geo.outputs['Position'],mp.inputs[0]); Lk(mp.outputs[0],nz.inputs['Vector']); Lk(nz.outputs[0],cr.inputs[0]); Lk(cr.outputs[0],I['Base Color']); I['Roughness'].default_value=.55
    if k=='pedraclara':
        mp=N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(math.pi/2,0,0); bt=N('ShaderNodeTexBrick'); Lk(geo.outputs['Position'],mp.inputs[0]); Lk(mp.outputs[0],bt.inputs['Vector']); q=bt.inputs; q['Scale'].default_value=1; q['Brick Width'].default_value=.55; q['Row Height'].default_value=.14; q['Mortar Size'].default_value=.006; q['Color1'].default_value=(*c,1); q['Color2'].default_value=(*[v*.72 for v in c],1); q['Mortar'].default_value=(*[v*.35 for v in c],1); Lk(bt.outputs[0],I['Base Color']); bp=N('ShaderNodeBump'); bp.invert=True; bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.02; Lk(bt.outputs[1],bp.inputs['Height']); Lk(bp.outputs[0],I['Normal'])
    if k in('telhax','telhay'):
        I['Metallic'].default_value=.25; I['Roughness'].default_value=.38; w=N('ShaderNodeTexWave'); w.bands_direction='Y' if k=='telhax' else 'X'; w.inputs['Scale'].default_value=1.25; bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.05; Lk(geo.outputs['Position'],w.inputs[0]); Lk(w.outputs[1],bp.inputs['Height']); Lk(bp.outputs[0],I['Normal'])
    if k in('folha','folha2','fescura','fclara','gr'):
        I['Roughness'].default_value=.5; oi=N('ShaderNodeNewGeometry'); cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; g={'folha':((.03,.085,.015),(.13,.24,.04)),'folha2':((.022,.065,.014),(.09,.18,.035)),'gr':((.05,.11,.018),(.16,.27,.05)),'fescura':((.02,.06,.015),(.06,.14,.03)),'fclara':((.09,.16,.03),(.2,.32,.07))}[k]; e[0].color,e[1].color=(*g[0],1),(*g[1],1); Lk(oi.outputs['Random Per Island'],cr.inputs[0]); Lk(cr.outputs[0],I['Base Color'])
        try: I['Transmission Weight'].default_value=0; I['Subsurface Weight'].default_value=0
        except Exception: pass
    mats[k]=m; return m
V=collections.defaultdict(lambda:([],[]))
def copa(x,y,z,r,k,n=None):
    v,f=V[k]
    for _ in range(n or int(900*r*r)+260):
        a,b=random.uniform(0,2*math.pi),math.acos(random.uniform(-1,1)); q=r*random.uniform(.62,1.08); d=Vector((math.sin(b)*math.cos(a),math.sin(b)*math.sin(a),math.cos(b)*.86)); c=Vector((x,y,z))+d*q
        if c.z<.02: continue
        u=(d+Vector([random.uniform(-.8,.8) for _ in range(3)])).normalized(); t=u.cross(Vector((0,0,1))+Vector([random.uniform(-.4,.4) for _ in range(3)])).normalized(); s=u.cross(t); l=(.05+.05*min(r,2))*random.uniform(.7,1.3); i=len(v); v+=[c+t*l,c+s*l*.5,c-t*l,c-s*l*.5]; f.append((i,i+1,i+2,i+3))
def arvore(x,y,h,k):
    zb=max(0,(y-27)*.22); v,f=V['tronco']; n=len(v); r=.03*h
    for z_,q in((0,1.3),(h*.6,.6)): v+=[(x+r*q*math.cos(a*math.pi/4),y+r*q*math.sin(a*math.pi/4),z_+zb) for a in range(8)]
    f+=[(n+a,n+(a+1)%8,n+8+(a+1)%8,n+8+a) for a in range(8)]
    for _ in range(9): a=random.uniform(0,6.3); q=random.uniform(0,.24)*h; copa(x+q*math.cos(a),y+q*math.sin(a),zb+h*random.uniform(.36,.92),h*random.uniform(.13,.2),k,int(260+22*h))
for p in M['P']:
    g,k=p[-1],p[-2]
    if hide(g) or k in('manta',): continue
    if g=='arv' or g=='jard' and p[0]!='b' and p[1]<4 and 1<p[2]<3.4 : continue
    v,f=V[k]; n=len(v)
    if p[0]=='b':
        x0,y0,z0,x1,y1,z1=p[1:7]; v+=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]; f+=[tuple(n+i for i in q) for q in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    elif p[0] in'pq':
        a,b,pts=p[1:4]; q=len(pts); mk=(lambda u,w,t:(t,u,w)) if p[0]=='p' else (lambda u,w,t:(u,t,w)); v+=[mk(u,w,a) for u,w in pts]+[mk(u,w,b) for u,w in pts]; f+=[tuple(n+i for i in range(q)),tuple(n+q+i for i in reversed(range(q)))]+[(n+i,n+q+i,n+q+(i+1)%q,n+(i+1)%q) for i in range(q)]
    elif p[0]=='v':
        _,x,y,z,h,r,nn,w=p[:8]
        for i in range(nn):
            a=i*2.4+x*9; q=.7+.3*((i*7)%5)/4; cx,sy=math.cos(a),math.sin(a); b=len(v)
            for j in range(9):
                t=j/8; rr=r*q*t**1.4; zz=h*q*(1.6*t-.6*t*t if r<h*1.2 else 2.3*t-1.5*t*t); ww=w*math.sin(math.pi*(.06+.9*t))**.8/2; v+=[(x+cx*rr-sy*ww,y+sy*rr+cx*ww,z+zz),(x+cx*rr+sy*ww,y+sy*rr-cx*ww,z+zz)]
            f+=[(b+2*j,b+2*j+1,b+2*j+3,b+2*j+2) for j in range(8)]
    elif p[0]=='s':
        if k.startswith('f'): copa(*p[1:5],k)
        else: bpy.ops.mesh.primitive_uv_sphere_add(radius=p[4],location=p[1:4]); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(mat(k))
    elif p[0]=='c':
        _,x,y,z0,z1,r,sx,sy=p[:8]; q=28
        for z_ in(z0,z1): v+=[(x+r*sx*math.cos(a*2*math.pi/q),y+r*sy*math.sin(a*2*math.pi/q),z_) for a in range(q)]
        f+=[tuple(n+i for i in reversed(range(q))),tuple(n+q+i for i in range(q))]+[(n+i,n+(i+1)%q,n+q+(i+1)%q,n+q+i) for i in range(q)]
    elif p[0]=='w':
        _,x,y,z,r,t=p[:6]; q=36
        for x_ in(x,x+t): v+=[(x_,y+r*math.cos(a*2*math.pi/q),z+r*math.sin(a*2*math.pi/q)) for a in range(q)]
        f+=[tuple(n+i for i in reversed(range(q))),tuple(n+q+i for i in range(q))]+[(n+i,n+(i+1)%q,n+q+(i+1)%q,n+q+i) for i in range(q)]
# mata em volta, só ilustração
for i in range(95):
    x,y=random.uniform(-32,62),random.uniform(28,62)
    if -4<x<24 and y<30: y+=6
    arvore(x,y,random.uniform(6,10.5)+max(0,(y-30)*.09),'folha2' if i%3 else 'folha')
for i in range(26): arvore(random.uniform(25,52),random.uniform(3,28),random.uniform(5.5,9),'folha2' if i%2 else 'folha')
for i in range(14): arvore(random.uniform(-34,-7),random.uniform(10,28),random.uniform(5.5,8.5),'folha2' if i%2 else 'folha')
# mato baixo, para fechar os troncos
for i in range(700): x,y=random.uniform(-36,66),random.uniform(26,46); copa(x,y,.6+max(0,(y-27)*.22),random.uniform(.9,1.9),'folha2' if i%2 else 'folha',330)
for i in range(110): copa(random.uniform(23,30),random.uniform(2,28),.5,random.uniform(.7,1.4),'folha2',300)
# grama perto da câmera
COR['gr']='4a7a26'; v,f=V['gr']; livre=lambda x,y:not(1.4<x<7.1 and 4.9<y<20) and not(6.9<x<20 and y>4.7 and y<14.9 and (x<10.2 or x>16 or y<6.5 or(11.3<x<14.9) or (17<x<18 and y>12))) and not(6.5<x<17 and y>14.8) and not(5.1<x<6.6 and y<5) and not(16.2<x<20 and y<5) and not(-.1<y<.25) and not(-.1<x<.2 or 19.8<x<20.1)
for i in range(330000):
    x=random.uniform(-14,34); y=random.uniform(.2,24) if x<20 or 1 else 0
    if (0<x<20 and i%2 and y>8) or not livre(x,y): continue
    if not 0<x<20 and random.random()<.35: continue
    a=random.uniform(0,6.3); h=random.uniform(.035,.085)*(1 if 0<x<20 else 1.7); w_=.008*(1 if 0<x<20 else 1.6); l=random.uniform(0,.04); n=len(v); z=0 if 0<x<20 else -.03; ca,sa=math.cos(a),math.sin(a); v+=[(x-ca*w_,y-sa*w_,z),(x+ca*w_,y+sa*w_,z),(x-sa*l,y+ca*l,z+h)]; f.append((n,n+1,n+2))
for k,(v,f) in V.items():
    if not v: continue
    me=bpy.data.meshes.new(k); me.from_pydata([tuple(q) for q in v],[],f); import bmesh; bm=bmesh.new(); bm.from_mesh(me)
    if k not in('folha','folha2','fescura','fclara','gr'): bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bm.to_mesh(me); me.materials.append(mat(k)); sc.collection.objects.link(bpy.data.objects.new(k,me))
c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=600; co=bpy.data.objects.new('c',c); co.location=cam; d=(Vector(tgt)-Vector(cam)); d2=Vector((d.x,d.y,0)); co.rotation_euler=d2.to_track_quat('-Z','Y').to_euler(); c.shift_y=(d.z/d2.length)*c.lens/c.sensor_width; sc.collection.objects.link(co); sc.camera=co
s=bpy.data.lights.new('s','SUN'); s.energy=4.2; s.angle=.012; s.color=(1,.92,.8); so=bpy.data.objects.new('s',s); so.rotation_euler=Vector(SD if 'SD' in globals() else (-.55,.75,-.62)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(so)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=next(n for n in nt.nodes if n.type=='BACKGROUND'); g=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(g.outputs['Generated'],sx.inputs[0]); nt.links.new(sx.outputs[2],cr.inputs[0]); e=cr.color_ramp.elements; e[0].color=(.78,.86,.93,1); e[1].color=(.13,.32,.68,1); e[1].position=.55
nz=nt.nodes.new('ShaderNodeTexNoise'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3.4); nz.inputs['Scale'].default_value=2.6; nz.inputs['Detail'].default_value=9; c2=nt.nodes.new('ShaderNodeValToRGB'); c2.color_ramp.elements[0].position,c2.color_ramp.elements[1].position=.52,.78; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(g.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],nz.inputs['Vector']); nt.links.new(nz.outputs[0],c2.inputs[0]); nt.links.new(c2.outputs[0],mx.inputs[0]); nt.links.new(cr.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(1,1,1,1); nt.links.new(mx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.8
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=7; sc.cycles.transparent_max_bounces=12; sc.render.resolution_x,sc.render.resolution_y=W,H; sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=.5
try: sc.view_settings.look='AgX - Medium High Contrast'
except Exception as x: print(x)
sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=93; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
