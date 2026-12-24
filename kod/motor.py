# Hareket motoru: katmanlar, ust uste binen hareketler, 3B kamera, gercek (alt kare biriktiren) hareket bulanikligi.
import ctypes, math, os, subprocess
import sys, numpy as np, moderngl
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SW, SH = 2560, 1440, 60, 1920, 1080
OL, ODAK, POZ, SURE = W / SW, 1500., 1 / 30, 30.0          # POZ: 360 derece obturator (30 kare esdegeri)
VU = 60 / 128                                              # bir vurus
def B(n): return n * VU

ADD = ['x', 'y', 'z', 'rx', 'ry', 'rz', 'bl', 'br', 'u', 'v', 'c0', 'c1', 'c2', 'c3', 'r1', 'r2']; MUL = ['s', 'sx', 'sy', 'a']
OZ = {k: i for i, k in enumerate(ADD + MUL)}; NA, NP = len(ADD), len(ADD) + len(MUL)

# ---- egriler: metindeki uc hareket + yay, yer cekimi
_u = np.linspace(0, 1, 2049)
def _gir(k): return (1 - 2 ** (-k * _u)) / (1 - 2 ** -k)
def _ara(k): e = lambda q: (2 ** (k * q) - 1) / (2 ** k - 1); return np.where(_u < .5, e(2 * _u) / 2, 1 - e(2 - 2 * _u) / 2)
def _yay(z, w): return 1 - np.exp(-z * _u) * np.cos(w * _u) * (1 - _u ** 6)
def _bez(a, b, c, d):
    t = np.linspace(0, 1, 6000); X = 3 * (1 - t) ** 2 * t * a + 3 * (1 - t) * t * t * c + t ** 3; Y = 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * d + t ** 3; return np.interp(_u, X, Y)
EG = {'dog': _u, 'gir': _gir(9), 'gir+': _gir(13), 'gir-': _gir(6), 'cik': 1 - _gir(9)[::-1], 'cik+': 1 - _gir(13)[::-1], 'cik-': 1 - _gir(6)[::-1], 'ara': _ara(9), 'ara+': _ara(13), 'ara-': _ara(5.5),
      'yay': _yay(7, 13), 'yay-': _yay(8.5, 10), 'yay+': _yay(5.5, 17), 'yum': _u * _u * (3 - 2 * _u), 'yer': _u * _u, 'at': 1 - (1 - _u) ** 2, 'ease': _bez(.4, 0, .2, 1), 'tak': np.where(_u < 1, 0., 1.)}
EI = {k: i for i, k in enumerate(EG)}; LUT = np.stack(list(EG.values())).astype('f4')

VS = '''#version 460
struct I { vec4 p, u, v, k, t, c, r, m; uvec2 h; float tohum, ek; };
layout(std430, binding=0) readonly buffer BB { I b[]; };
uniform int ofs; uniform float F; uniform vec2 jit;
flat out int id; out vec2 q; flat out float sc;
void main(){ id=ofs+gl_InstanceID; I i=b[id]; vec2 c=vec2(gl_VertexID&1,gl_VertexID>>1); sc=max(length(i.u.xyz),1e-4); float sy=max(length(i.v.xyz),1e-4);
  float g=i.u.w*1.25+(i.m.y==1.?i.m.z*2.6:0.)+(i.m.y==5.?0.:2.); vec2 mg=vec2(g/sc,g/sy); q=c*(i.k.xy+2.*mg)-mg; vec2 l=q-i.k.zw*i.k.xy;
  vec3 w=i.p.xyz+i.u.xyz*l.x+i.v.xyz*l.y; float W=F+w.z; if(W<40.||i.p.w<=.0005){gl_Position=vec4(9,9,9,1);return;}
  gl_Position=vec4(w.x*F/960.+jit.x*W,-w.y*F/540.+jit.y*W,0,W); }'''
FS = '''#version 460
#extension GL_ARB_bindless_texture : require
#extension GL_NV_gpu_shader5 : enable
struct I { vec4 p, u, v, k, t, c, r, m; uvec2 h; float tohum, ek; };
layout(std430, binding=0) readonly buffer BB { I b[]; };
uniform float aci; flat in int id; in vec2 q; flat in float sc; out vec4 o;
float kut(vec2 p, vec2 y, float r){ vec2 d=abs(p)-y+r; return length(max(d,0.))+min(max(d.x,d.y),0.)-r; }
float erf_(float x){ float s=sign(x),a=abs(x); float t=1.+(.278393+(.230389+.078108*a*a)*a)*a; t*=t; return s-s/(t*t); }
mat3 don(float a,float b_,float c){ float ca=cos(a),sa=sin(a),cb=cos(b_),sb=sin(b_),cc=cos(c),sc_=sin(c); return mat3(1,0,0,0,ca,sa,0,-sa,ca)*mat3(cb,0,-sb,0,1,0,sb,0,cb)*mat3(cc,sc_,0,-sc_,cc,0,0,0,1); }
void main(){ I i=b[id]; vec2 wh=i.k.xy; float bl=i.u.w/sc; int md=int(i.m.y+.5); vec2 dq=fwidth(q); float px=max(max(dq.x,dq.y),1e-5);
  vec2 yr=wh*.5; float rr=min(i.m.x,min(yr.x,yr.y)); vec4 c=vec4(0);
  if(md==0||md==3){ sampler2D t=sampler2D(i.h); vec2 ts=vec2(textureSize(t,0)); vec2 gx=dFdx(q)/wh*(i.t.zw-i.t.xy), gy=dFdy(q)/wh*(i.t.zw-i.t.xy);
    if(bl*1.<px*.6){ vec2 n=q/wh; float cv=clamp(.5-kut(q-yr,yr,rr)/px,0.,1.); vec2 e=min(n-i.c.xy,i.c.zw-n)*wh/px+.5; cv*=clamp(min(e.x,e.y),0.,1.); if(cv<=0.) discard;
      c=textureGrad(t,mix(i.t.xy,i.t.zw,clamp(n,0.,1.)),gx,gy); if(md==3) c=vec4(c.r); c*=cv; }
    else { const int K=14; float tx=length(ts*(i.t.zw-i.t.xy)/wh)*.7071; float lod=max(0.,log2(max(bl*tx*.62,1.))-.4); float a0=aci+fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)*6.2832;
      for(int j=0;j<K;j++){ float r=sqrt((float(j)+.5)/float(K)), a=a0+float(j)*2.39996; vec2 p=q+bl*r*vec2(cos(a),sin(a))*vec2(1.,length(i.u.xyz)/max(length(i.v.xyz),1e-4)); vec2 n=p/wh;
        if(n.x<i.c.x||n.y<i.c.y||n.x>i.c.z||n.y>i.c.w||n.x<0.||n.y<0.||n.x>1.||n.y>1.) continue; float d=kut(p-yr,yr,rr); if(d>0.) continue;
        vec4 s=textureLod(t,mix(i.t.xy,i.t.zw,n),lod); c+=md==3?vec4(s.r):s; } c/=float(K); }
    if(md==3) c*=vec4(i.r.rgb,1.); else if(i.r.w>1.5) c.rgb*=i.r.rgb; else if(i.r.w>0.) c.rgb=mix(c.rgb,i.r.rgb*c.a,i.r.w); }
  else if(md==1){ float d=kut(q-yr,yr,max(rr,.1)); float s=sqrt(i.m.z*i.m.z/(sc*sc)+bl*bl); c=vec4(i.r.rgb,1.)*(.5-.5*erf_(d/(s*1.05))); }
  else if(md==2||md==4){ float d=kut(q-yr,yr,rr); if(md==4) d=abs(d+i.m.z*.5)-i.m.z*.5; float cv=bl<px*.6?clamp(.5-d/px,0.,1.):.5-.5*erf_(d/(bl*.62)); vec2 n=q/wh; vec2 e=min(n-i.c.xy,i.c.zw-n)*wh/px+.5; cv*=clamp(min(e.x,e.y),0.,1.);
    vec3 k=i.r.rgb; if(i.m.w>0.) k=mix(k,i.t.rgb,clamp(dot(n-.5,vec2(cos(i.t.w),sin(i.t.w)))+.5,0.,1.)); c=vec4(k,1.)*cv; }
  else if(md==6){ vec2 e=(q-yr)/yr; float r2=dot(e,e); float ap=max(length(fwidth(e))*.7071,1e-4); if(r2>1.+ap*2.) discard; float cv=clamp((1.-sqrt(r2))/ap+.5,0.,1.); vec3 n=vec3(e.x,-e.y,sqrt(max(1.-min(r2,.9999),0.))); mat3 M=don(i.t.x,i.t.y,i.c.x);
    vec3 o_=n*M; vec3 w=pow(abs(o_),vec3(6.)); w/=w.x+w.y+w.z; sampler2D t=sampler2D(i.h); const float S=1.55; float ay=ap*S*512.*1.2/max(n.z,.16); float lod=max(log2(ay),0.);
    #define T3(P) (textureLod(t,(P).yz*S+.13,lod).r*w.x+textureLod(t,(P).zx*S+.41,lod).r*w.y+textureLod(t,(P).xy*S+.77,lod).r*w.z)
    float g=T3(o_); vec3 L=normalize(vec3(-.42,.66,.62)); float g2=T3(o_+(L*M)*.006); float kab=(g2-g)*exp2(-lod*.6);
    float th=acos(clamp(abs(o_.x),0.,1.)), ps=atan(abs(o_.y),abs(o_.z)); float R=radians(mix(62.,46.,smoothstep(0.,1.,ps/1.5708))); float ds=min(min(abs(o_.x),abs(o_.y)),abs(th-R)*.95); float lw=.0205, aw=max(ap*1.2/max(n.z,.2),.0035);
    float dk=1.-smoothstep(lw-aw,lw+aw,ds); float ol=exp(-pow(ds/.034,2.))*(1.-dk); vec3 der=vec3(.80,.335,.135)*(.60+.80*g); der=mix(der,der*.62,ol); vec3 alb=mix(der,vec3(.075,.066,.062)*(.7+.6*g),dk);
    float df=max(dot(n,L)+kab*1.6,0.); float yan=pow(1.-n.z,2.6); vec3 V=vec3(0,0,1), Hh=normalize(L+V); float sp=pow(max(dot(n,Hh)+kab*.5,0.),34.)*.26*(1.-dk*.4)+pow(max(dot(n,Hh),0.),7.)*.075; float yer=clamp(.5-.5*n.y,0.,1.);
    vec3 k=alb*(vec3(1.02,.98,.93)*df*1.12+vec3(.30,.31,.34)*(.55+.45*n.y)+i.r.rgb*yer*yer*.42)+vec3(1.,.96,.9)*sp+i.r.rgb*yan*.34; k*=1.-.45*smoothstep(.2,1.,yer)*smoothstep(.55,1.,sqrt(r2)); k=pow(max(k,0.),vec3(.87)); c=vec4(min(k,1.),1.)*cv; }
  else if(md==5){ float d=length((q-yr)/yr); float g=pow(max(1.-d,0.),2.4); c=vec4(i.r.rgb,1.)*g; }
  else if(md==7){ float d=kut(q-yr,yr,rr); float cv=clamp(.5-d/px,0.,1.); if(cv<=0.) discard; vec2 e=q-yr-i.m.zw-vec2(i.c.y,0.); float L=length(e), n=i.t.w, w=abs(fract((atan(e.y,e.x)+i.c.x)*n/6.2831853)-.5)*2., f=clamp((px+bl)/max(L,1.)*n/3.1416,.0,.5);
    vec3 k=mix(i.r.rgb,i.t.rgb,smoothstep(.5-f,.5+f,w)*(1.-.55*smoothstep(150.,1250.,L))); k*=1.12-.42*smoothstep(150.,1350.,L); c=vec4(k,1.)*cv; }
  c.rgb=i.v.w<0.?c.rgb*max(1.+i.v.w,0.):c.rgb+i.v.w*c.a; c=max(c,0.); c.rgb=min(c.rgb,vec3(c.a)*1.0+max(i.v.w,0.)*c.a); c*=i.p.w; c.a*=1.-i.ek; o=c; }'''
TV = '#version 460\nout vec2 p; void main(){ p=vec2(gl_VertexID&1,gl_VertexID>>1)*2.; gl_Position=vec4(p*2.-1.,0,1); }'
F_TOP = '#version 460\nin vec2 p; out vec4 o; uniform sampler2D t; uniform float w; void main(){ vec3 c=texture(t,p).rgb; o=vec4(pow(max(c,0.),vec3(2.2))*w,1.); }'
F_SAHNE = '''#version 460
in vec2 p; out vec4 o; uniform sampler2D t; uniform float a,br,bl,aci,sag,sol; uniform vec3 renk; uniform float rk;
void main(){ if(p.x>sag||p.x<sol) discard; vec4 c; if(bl<.5) c=texture(t,p); else { c=vec4(0); vec2 ts=vec2(textureSize(t,0)); float lod=max(0.,log2(bl*.5)); float a0=aci+fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)*6.2832;
  for(int j=0;j<18;j++){ float r=sqrt((float(j)+.5)/18.), q=a0+float(j)*2.39996; c+=textureLod(t,p+bl*r*vec2(cos(q),sin(q))/ts,lod);} c/=18.; }
  c.rgb=br<0.?c.rgb*(1.+br):c.rgb+br*c.a; c.rgb=mix(c.rgb,renk*c.a,rk); o=c*a; }'''
F_ESIK = '#version 460\nin vec2 p; out vec4 o; uniform sampler2D t; void main(){ vec3 c=texture(t,p).rgb; float l=max(c.r,max(c.g,c.b)); o=vec4(c*smoothstep(.70,1.05,l),1.); }'
F_SON = '''#version 460
in vec2 p; out vec4 o; uniform sampler2D t, g; uniform float an, isi, kay, vin, gren;
float hs(vec2 x){ return fract(sin(dot(x,vec2(127.1,311.7))+an*91.7)*43758.5453); }
void main(){ vec2 d=p-.5; vec3 c; if(kay>0.){ vec2 k=d*kay; c=vec3(texture(t,p-k).r,texture(t,p).g,texture(t,p+k).b); } else c=texture(t,p).rgb;
  vec3 b=vec3(0); for(int i=1;i<7;i++) b+=textureLod(g,p,float(i)).rgb*(i<4?.24:.14); c+=b*isi; c*=1.-vin*dot(d,d)*1.6; c=c/(1.+max(c-1.,0.)*.6); c=pow(max(c,0.),vec3(1./2.2));
  float n=hs(gl_FragCoord.xy)+hs(gl_FragCoord.yx+17.)-1.; c+=n*gren; o=vec4(c,1.); }'''
F_Y = '#version 460\nin vec2 p; out vec4 o; uniform sampler2D t; void main(){ vec3 c=texture(t,vec2(p.x,1.-p.y)).rgb; o=vec4((16.+219.*dot(c,vec3(.2126,.7152,.0722)))/255.); }'
F_UV = '#version 460\nin vec2 p; out vec4 o; uniform sampler2D t; void main(){ vec3 c=texture(t,vec2(p.x,1.-p.y)).rgb; float y=dot(c,vec3(.2126,.7152,.0722)); o=vec4((128.+224.*(c.b-y)/1.8556)/255.,(128.+224.*(c.r-y)/1.5748)/255.,0,1); }'

class Cizer:
    """GPU tarafi: dokular, sahne tamponlari, biriktirme, son islem."""
    def __init__(s, w=W, h=H):
        s.w, s.h = w, h; s.c = c = moderngl.create_context(standalone=True, require=460); s.v = c.vertex_array
        g = ctypes.windll.opengl32.wglGetProcAddress; g.restype, g.argtypes = ctypes.c_void_p, [ctypes.c_char_p]; s.mip = ctypes.WINFUNCTYPE(None, ctypes.c_uint)(g(b'glGenerateTextureMipmap'))
        s.pk = c.program(vertex_shader=VS, fragment_shader=FS); s.pk['F'] = ODAK; s.vk = c.vertex_array(s.pk, []); s.buf = c.buffer(reserve=1 << 23, dynamic=True); s.dk = {}; s.tut = {}
        mk = lambda f: (lambda p: (p, c.vertex_array(p, [])))(c.program(vertex_shader=TV, fragment_shader=f)); s.pt, s.ps, s.pe, s.pson, s.py, s.puv = map(mk, (F_TOP, F_SAHNE, F_ESIK, F_SON, F_Y, F_UV))
        def fb(w, h, k=4, d='f1', mip=False):
            t = c.texture((w, h), k, dtype=d); t.repeat_x = t.repeat_y = False
            if mip: t.build_mipmaps(); t.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR)
            return c.framebuffer([t])
        s.ara, s.sh, s.top, s.isik, s.son = fb(w, h), fb(w, h, mip=True), fb(w, h, 4, 'f2'), fb(w // 4, h // 4, 4, 'f2', True), fb(w, h); s.fy, s.fuv = fb(w, h, 1), fb(w // 2, h // 2, 2)
        c.enable(moderngl.BLEND); c.blend_func = moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA
    def doku(s, ad, a, dinamik=False):
        a = np.ascontiguousarray(a); k = 1 if a.ndim == 2 else a.shape[2]
        if ad in s.dk: t = s.dk[ad][0]; t.write(a); s.mip(t.glo); return
        t = s.c.texture((a.shape[1], a.shape[0]), k, a, alignment=1); t.repeat_x = t.repeat_y = ad == 'deri'; t.build_mipmaps(); t.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR); t.anisotropy = 8.
        s.dk[ad] = (t, t.get_handle(True))
    def birak(s, ad): t, _ = s.dk.pop(ad); t.get_handle(False); t.release()
    def tam(s, p, **u):
        for k, v in u.items():
            if k in p[0]: p[0][k] = v
        p[1].render(moderngl.TRIANGLES, 3)

_HB = {}
def dizgi(ad, boy, metin, aralik=0.):
    """Harflerin kerning'li konumlari: [(harf, x)], toplam en. (GPOS kerning icin harfbuzz)"""
    import uharfbuzz as hb
    yol, _, ag = ad.partition('@')
    if ad not in _HB:
        y = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../kaynak/font', yol); fc = hb.Face(hb.Blob.from_file_path(y)); f = hb.Font(fc)
        if ag: from fontTools.ttLib import TTFont; f.set_variations({a.axisTag: float(v) for a, v in zip(TTFont(y)['fvar'].axes, ag.split(','))})
        _HB[ad] = (f, fc.upem)
    f, up = _HB[ad]; b = hb.Buffer(); b.add_str(metin); b.guess_segment_properties(); hb.shape(f, b, {'kern': True, 'liga': False, 'clig': False, 'calt': False, 'ccmp': True}); x, o = 0., []
    for i, p in zip(b.glyph_infos, b.glyph_positions): o.append((metin[i.cluster], x + p.x_offset * boy / up)); x += p.x_advance * boy / up + aralik * boy
    return o, x - aralik * boy

def fnt(ad, boy, _c={}):
    k = (ad, int(boy))
    if k not in _c:
        yol, _, ag = ad.partition('@'); f = ImageFont.truetype(os.path.join(os.path.dirname(__file__), '../kaynak/font', yol), int(boy))
        if ag: f.set_variation_by_axes([float(q) for q in ag.split(',')])
        _c[k] = f
    return _c[k]

def renk(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

class K:
    """Katman. Hareketler (gir/cik/ara/har) toplanir, yani her biri ayri bir Transform gibi ust uste biner."""
    __slots__ = ('f', 'i', 'par', 'sev', 'o', 't0', 't1', 'mod', 'tex', 'w', 'h', 'ax', 'ay', 'uv', 'clip', 'renk', 'rk', 'r', 'p1', 'p2', 'ek', 'baz', 'el', 'akis', 'tit', 'sar', 'zs', 'my', 'sah', 'tur', 'ad', '__dict__')
    def __init__(s, f, **k):
        s.f, s.i, s.par, s.sev, s.o, s.t0, s.t1, s.mod, s.tex, s.w, s.h, s.ax, s.ay, s.uv, s.clip, s.renk, s.rk, s.r, s.p1, s.p2, s.ek, s.el, s.akis, s.tit, s.sar, s.zs, s.my, s.sah, s.tur, s.ad = f, len(f.L), None, 0, 0., -9., 99., -1, None, 1., 1., .5, .5, (0, 0, 1, 1), (0, 0, 1, 1), (1, 1, 1), 0., 0., 0., 0., 0., (0, 0), (0, 0, 0, 0), 0., [], False, None, None, None, None
        s.baz = [0.] * NA + [1.] * len(MUL)
        for q, v in k.items():
            if q in OZ: s.baz[OZ[q]] = float(v)
            else: setattr(s, q, v)
        if s.par is not None:
            s.sev = s.par.sev + 1; s.sah = s.sah or s.par.sah
            if 't0' not in k: s.t0 = s.par.t0
            if 't1' not in k: s.t1 = s.par.t1
        f.L.append(s)
    def har(s, oz, t0, t1, a, b, e='ara'): s.f.M.append((s.i, OZ[oz], t0, max(t1, t0 + 1e-4), a, b, EI[e])); return s
    def gir(s, oz, t, d, a, b=None, e='gir'): return s.har(oz, t, t + d, a, (1. if oz in MUL else 0.) if b is None else b, e)
    def cik(s, oz, t, d, b, a=None, e='cik'): return s.har(oz, t - d, t, (1. if oz in MUL else 0.) if a is None else a, b, e)
    def ara(s, oz, tm, d, a, b, e='ara'): return s.har(oz, tm - d / 2, tm + d / 2, a, b, e)
    def pop(s, t, d=.75, e='yay', a=.01, k=.035):          # jole giris: en ve boy birkac kare kayik
        s.har('sx', t, t + d, a, 1, e); return s.har('sy', t + k, t + k + d, a, 1, e)
    def ez(s, t, g=.25, d=.55):                             # ezil ve yaylan (vurus)
        s.har('sy', t - .035, t + .02, 1, 1 - g, 'at'); s.har('sy', t + .02, t + .02 + d, 1, 1 / (1 - g), 'yay+'); s.har('sx', t - .035, t + .02, 1, 1 + g * .7, 'at'); return s.har('sx', t + .02, t + .02 + d, 1, 1 / (1 + g * .7), 'yay+')
    def vur(s, oz, t, m, d=.3, e='gir'):                    # vurus: bir karede cikar, sonra iner (oncesi ve sonrasi degismez)
        if oz in MUL: s.har(oz, t - .016, t, 1, 1 + m, 'dog'); return s.har(oz, t, t + d, 1, 1 / (1 + m), e)
        s.har(oz, t - .016, t, 0, m, 'dog'); return s.har(oz, t, t + d, 0, -m, e)
    def sars(s, t, d, g, a=0., f=13.): s.sar.append((t, d, g, a, f, len(s.sar) * 7.1 + s.i)); return s

class Film:
    def __init__(s): s.L, s.M, s.S, s.vid, s.D, s.kes, s.efekt, s.isi = [], [], [], {}, {}, [0.], [], lambda t: .10
    def sahne(s, ad, t0, t1, o=0): g = K(s, t0=t0, t1=t1, sah=ad, ad=ad); c = K(s, t0=t0, t1=t1, sah=ad); s.S.append([ad, t0, t1, o, g, c, None]); g.f.D.setdefault('_', None); return g, c
    def bagla(s):
        L, n = s.L, len(s.L); A = lambda g, d='f4': np.array([g(k) for k in L], d); s.n = n
        s.t0, s.t1 = A(lambda k: k.t0), A(lambda k: k.t1); s.par = A(lambda k: k.par.i if k.par is not None else -1, 'i4'); s.sev = A(lambda k: k.sev, 'i4'); s.mod = A(lambda k: k.mod); s.o = A(lambda k: k.o, 'f8'); s.zs = A(lambda k: k.zs, bool)
        s.baz = np.array([k.baz for k in L], 'f4'); s.kut = A(lambda k: (k.w, k.h, k.ax, k.ay)); s.uv = A(lambda k: k.uv); s.clip = A(lambda k: k.clip); s.rn = A(lambda k: (*k.renk, k.rk)); s.m4 = A(lambda k: (k.r, k.mod, k.p1, k.p2)); s.ek = A(lambda k: k.ek)
        s.el = A(lambda k: k.el); s.akis = A(lambda k: k.akis); s.tit = A(lambda k: k.tit); s.my = A(lambda k: np.nan if k.my is None else k.my); ad = [q[0] for q in s.S]; s.si = A(lambda k: ad.index(k.sah) if k.sah else -1, 'i4')
        r = np.random.default_rng(5); s.fz = r.uniform(0, 6.283, (n, 9)).astype('f4'); M = np.array(s.M, 'f8').reshape(-1, 7); M = M[np.lexsort((M[:, 1], M[:, 0]))]; s.mi, s.mp, s.mc = M[:, 0].astype('i4'), M[:, 1].astype('i4'), M[:, 6].astype('i4'); s.ma, s.mb, s.v0, s.v1 = (M[:, q].astype('f4')[:, None] for q in (2, 3, 4, 5)); s.mk = s.mi * NP + s.mp
        s.sarli = [k for k in L if k.sar]; return s
    def coz(s, ts):
        """ts: alt anlar. Aktif katmanlarin ciziliş verisi."""
        N = len(ts); ta, tb = ts[0], ts[-1]; ak = (s.t0 <= tb) & (s.t1 > ta); T = ts.astype('f4')[None]
        m = ak[s.mi]; ix = np.full(s.n, -1, 'i4'); A = np.flatnonzero(ak); ix[A] = np.arange(len(A)); P = np.repeat(s.baz[A][:, :, None], N, 2)
        if m.any():
            u = np.clip((T - s.ma[m]) / (s.mb[m] - s.ma[m]), 0, 1) * 2048; j = np.minimum(u.astype('i4'), 2047); c = s.mc[m][:, None]; f = LUT[c, j]; f = f + (LUT[c, j + 1] - f) * (u - j); v = s.v0[m] + (s.v1[m] - s.v0[m]) * f; k = s.mk[m]
            bas = np.flatnonzero(np.r_[True, k[1:] != k[:-1]]); kk = k[bas]; li, pi = ix[kk // NP], kk % NP; ad = pi < NA; top = np.add.reduceat(v, bas, 0); P[li[ad], pi[ad]] += top[ad]
            if (~ad).any(): P[li[~ad], pi[~ad]] *= np.multiply.reduceat(v, bas, 0)[~ad]
        yas = np.maximum(T - np.maximum(s.t0[A], 0)[:, None], 0); q = s.akis[A]
        for i, o in enumerate(('x', 'y', 'rz')): P[:, OZ[o]] += q[:, i, None] * yas
        P[:, OZ['s']] *= np.exp(q[:, 3, None] * yas); e, z = s.el[A], s.fz[A]
        if e.any():                                         # el titremesi: uc sinus, katman basina ayri faz
            g = lambda a: (np.sin(T * 5.3 + z[:, a, None]) + .6 * np.sin(T * 9.1 + z[:, a + 1, None]) + .35 * np.sin(T * 15.7 + z[:, a + 2, None])) * .55
            P[:, 0] += e[:, 0, None] * g(0); P[:, 1] += e[:, 0, None] * g(3); P[:, 5] += e[:, 1, None] * g(6)
        if s.tit[A].any(): P[:, OZ['br']] += s.tit[A][:, None] * (np.sin(T * 41 + z[:, 0, None]) * .5 + np.sin(T * 67 + z[:, 1, None]) * .5)
        for k in s.sarli:
            i = ix[k.i]
            if i < 0: continue
            for (t, d, g, a, f, sd) in k.sar:
                y = np.clip((ts - t) / d, 0, 1); zr = np.where((ts >= t) & (y < 1), (1 - y) ** 2.2, 0); P[i, 0] += zr * g * np.sin(6.283 * f * (ts - t) + sd); P[i, 1] += zr * g * .8 * np.sin(6.283 * f * 1.13 * (ts - t) + sd * 2 + 1); P[i, 5] += zr * a * np.sin(6.283 * f * .8 * (ts - t) + sd * 3)
        rd = np.pi / 180; cx, sx, cy, sy, cz, sz = (g(P[:, a] * rd) for a in (3, 4, 5) for g in (np.cos, np.sin)); O = P[:, OZ['s']]; X, Y = O * P[:, OZ['sx']], O * P[:, OZ['sy']]
        U = np.stack([cz * cy, sz * cy, -sy], 1) * X[:, None]; V = np.stack([cz * sy * sx - sz * cx, sz * sy * sx + cz * cx, cy * sx], 1) * Y[:, None]; Z = np.stack([cz * sy * cx + sz * sx, sz * sy * cx - cz * sx, cy * cx], 1) * O[:, None]
        p = P[:, :3].copy(); al = P[:, OZ['a']]; bl, br = P[:, 6], P[:, 7]; yy = P[:, 1].copy(); sv = s.sev[A]; pr = s.par[A]
        for l in range(1, sv.max() + 1 if len(sv) else 0):
            i = np.flatnonzero(sv == l); j = ix[pr[i]]; g = j >= 0; i, j = i[g], j[g]; Q = lambda w: U[j] * w[:, 0:1] + V[j] * w[:, 1:2] + Z[j] * w[:, 2:3]
            p[i] = p[j] + Q(p[i]); a, b, c = Q(U[i]), Q(V[i]), Q(Z[i]); U[i], V[i], Z[i] = a, b, c; al[i] *= al[j]; bl[i] += bl[j]; br[i] += br[j]
        return A, P, p, U, V, al, np.maximum(bl, 0), br, yy, X, Y
    def veri(s, A, P, p, U, V, al, bl, br, yy, X, Y, g):
        """Cizilecek katmanlar (g: aktif dizi icindeki sirali indisler) -> GPU yapisi [alt an, katman, 36]"""
        a = A[g]; n, N = len(g), al.shape[1]; D = np.zeros((N, n, 36), 'f4'); D[..., 0:3] = p[g].transpose(2, 0, 1); D[..., 3] = np.clip(al[g], 0, 1).T; D[..., 4:7] = U[g].transpose(2, 0, 1); D[..., 7] = bl[g].T; D[..., 8:11] = V[g].transpose(2, 0, 1); D[..., 11] = br[g].T
        D[..., 12:16] = s.kut[a]; D[..., 12] += P[g, OZ['r2']].T; uv = np.repeat(s.uv[a][None], N, 0); du, dv = P[g, OZ['u']].T, P[g, OZ['v']].T; uv[..., 0] += du; uv[..., 2] += du; uv[..., 1] += dv; uv[..., 3] += dv; D[..., 16:20] = uv; cl = np.repeat(s.clip[a][None], N, 0)
        for q in range(4): cl[..., q] += P[g, OZ['c0'] + q].T
        my = s.my[a]; k = np.flatnonzero(~np.isnan(my))
        if len(k): cl[:, k, 3] = np.minimum(cl[:, k, 3], ((my[k, None] - yy[g[k]]) / np.maximum(np.abs(Y[g[k]]) * s.kut[a[k], 1:2], 1e-3) + s.kut[a[k], 3:4]).T)
        D[..., 20:24] = cl; D[..., 24:28] = s.rn[a]; D[..., 28:32] = s.m4[a]; D[..., 28] += P[g, OZ['r1']].T; D[..., 34] = s.fz[a, 0]; D[..., 35] = s.ek[a]; return D

class Oynat:
    """Filmi kare kare cizer."""
    def __init__(s, film, w=W, h=H, enaz=16, encok=72): s.f, s.g, s.enaz, s.encok = film.bagla(), Cizer(w, h), enaz, encok; s.vk = {}; s.sonk = {}; s.hal = film.L
    def doku(s, ad):
        if ad not in s.g.dk: s.g.doku(ad, s.f.D[ad]())
        return s.g.dk[ad][1]
    def klip(s, ad, t):
        d, bas, hiz, t0, fps = s.f.vid[ad]; i = int(np.clip((bas + (t - t0) * hiz) * fps + 1e-6, 0, len(d) - 1)); s.sonk[ad] = s.kn
        if s.vk.get(ad) != i: s.g.doku(ad, d[i]); s.vk[ad] = i
        return s.g.dk[ad][1]
    def kare(s, n, tn=None):
        f, g, c = s.f, s.g, s.g.c; s.kn = n; tc = (n + .5) / FPS if tn is None else tn; k0 = max([q for q in f.kes if q <= tc + 1e-9], default=0.); k1 = min([q for q in f.kes if q > tc + 1e-9], default=99.); a, b = max(tc - POZ / 2, k0), min(tc + POZ / 2, k1 - 1e-5)
        def en(ts): R = f.coz(ts); A, p, U, V = R[0], R[2], R[3], R[4]; w = f.kut[A]; q = p + (U * ((.5 - w[:, 2]) * w[:, 0])[:, None, None] + V * ((.5 - w[:, 3]) * w[:, 1])[:, None, None]); y = lambda v: v[:, :2] * (ODAK / np.maximum(ODAK + v[:, 2:3], 60)); return R, A, q, y, w, U, V
        R, A, q, y, w, U, V = en(np.linspace(a, b, 3)); gor = (f.mod[A] >= 0) & (R[5].max(1) > .002)
        if gor.any():
            h = 0
            for sx, sy in ((-1, -1), (1, 1), (1, -1)): e = y(q + U * (sx * w[:, 0] / 2)[:, None, None] + V * (sy * w[:, 1] / 2)[:, None, None])[gor]; ic = (np.abs(e[:, 0]).min(1) < 1500) & (np.abs(e[:, 1]).min(1) < 1000); d = np.hypot(np.diff(e[:, 0], axis=1), np.diff(e[:, 1], axis=1)).sum(1); h = max(h, float((d * ic).max()) if len(d) else 0)
        else: h = 0
        N = int(np.clip(math.ceil(h * g.w / SW / 3.2), s.enaz, s.encok)); ts = a + (np.arange(N) + .5) / N * (b - a); R = f.coz(ts); A, P, p, U, V, al, bl, br, yy, X, Y = R; ix = np.full(f.n, -1, 'i4'); ix[A] = np.arange(len(A))
        ciz = np.flatnonzero((f.mod[A] >= 0) & (al.max(1) > .0008) & ~((np.abs(p[:, 0]).min(1) - (np.abs(U[:, 0]) * w_(f, A, 0) + np.abs(V[:, 0]) * w_(f, A, 1)).max(1)) * ODAK / np.maximum(ODAK + p[:, 2].max(1), 60) > 1100)); an = N // 2; sira = f.o[A[ciz]] - np.where(f.zs[A[ciz]], p[ciz, 2, an] * 1e-4, 0); ciz = ciz[np.argsort(sira, kind='stable')]
        S = sorted([(o, i) for i, (_, u, v, o, *_r) in enumerate(f.S) if u <= b and v > a]); Q = []; bas = 0; V_ = []
        for o, i in S:
            k = ciz[f.si[A[ciz]] == i]
            if len(k):
                D = f.veri(A, P, p, U, V, al, bl, br, yy, X, Y, k)
                for j, q in enumerate(A[k]):
                    t = f.L[q].tex
                    if t is not None: D[:, j, 32:34].view('u4')[...] = np.array([s.klip(t, tc) if t in f.vid else s.doku(t)], 'u8').view('u4')
                V_.append(D.reshape(-1, 36)); Q.append((i, bas, len(k))); bas += D.shape[0] * D.shape[1]
            else: Q.append((i, 0, 0))
        if V_:
            d = np.concatenate(V_).tobytes()
            if len(d) > g.buf.size: g.buf.orphan(int(len(d) * 1.5))
            g.buf.write(d); g.buf.bind_to_storage_buffer(0)
        g.top.clear(); rng = np.random.default_rng(n); cp = {i: ix[f.S[i][5].i] for i, *_ in Q}
        for k in range(N):
            jx, jy = ((k * .7549 + .5) % 1 - .5) * 2 / g.w, ((k * .5698 + .5) % 1 - .5) * 2 / g.h; g.pk['jit'] = (jx, jy); g.pk['aci'] = k * 2.399 / 3; g.ara.clear(0, 0, 0, 1)
            for i, u, m in Q:
                j = cp[i]; sa, sb, sr, c2, c0 = float(al[j, k]), float(bl[j, k]), float(br[j, k]), float(P[j, OZ['c2'], k]) + 1, float(P[j, OZ['c0'], k]); ozel = sa < .999 or sb > .4 or abs(sr) > .001 or c2 < 1 or c0 > 0
                if sa <= .001: continue
                hd = g.sh if ozel else g.ara; hd.use()
                if ozel: hd.clear()
                if m: g.pk['ofs'] = u + k * m; g.vk.render(moderngl.TRIANGLE_STRIP, 4, instances=m)
                if ozel:
                    t = g.sh.color_attachments[0]
                    if sb > .4: g.mip(t.glo)
                    g.ara.use(); t.use(0); g.tam(g.ps, t=0, a=sa, br=sr, bl=sb * g.w / SW, aci=k * 2.399 / 3, sag=c2, sol=c0, renk=(0, 0, 0), rk=0.)
            g.top.use(); c.blend_func = moderngl.ONE, moderngl.ONE; g.ara.color_attachments[0].use(0); g.tam(g.pt, t=0, w=1 / N); c.blend_func = moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA
        c.disable(moderngl.BLEND); t = g.top.color_attachments[0]; g.isik.use(); t.use(0); g.tam(g.pe, t=0); g.mip(g.isik.color_attachments[0].glo); g.son.use(); t.use(0); g.isik.color_attachments[0].use(1); kay = sum(q[1] * max(0, 1 - (tc - q[0]) / q[2]) ** 2 for q in f.efekt if q[0] <= tc < q[0] + q[2])
        g.tam(g.pson, t=0, g=1, an=(n * .618) % 1, isi=f.isi(tc), kay=kay, vin=.16, gren=.011); c.enable(moderngl.BLEND); s.N = N; s.nk = len(ciz)
        for ad in [q for q, v in s.sonk.items() if v < n - 90]: g.birak(ad); s.vk.pop(ad); s.sonk.pop(ad)
        return g.son
    def rgb(s, b=1): d = np.frombuffer(s.g.son.read(components=3, alignment=1), 'u1').reshape(s.g.h, s.g.w, 3)[::-1]; return d[::b, ::b]
    def nv12(s):
        g = s.g; g.c.disable(moderngl.BLEND); t = g.son.color_attachments[0]; t.use(0); g.fy.use(); g.tam(g.py, t=0); g.fuv.use(); g.tam(g.puv, t=0); g.c.enable(moderngl.BLEND); return g.fy.read(components=1, alignment=1) + g.fuv.read(components=2, alignment=1)
def w_(f, A, i): return (f.kut[A, i] * .9 + 40)[:, None]
