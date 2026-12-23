# まるね型v3の部品（1222版から、47本目で使う分だけ写した）
INK="#4A3B30";LINE="#6B5444";FONT="Yusei Magic";PAPER="#F7F0E3"
BODY="#DDA772";BELLY="#FBF1E2";ARM="#CD9461";TAIL="#C4894F";EAR_IN="#F0C9BC";LEAF="#9DBB86";LEAF_D="#6F8F5E"
OUT=f'stroke="{LINE}" stroke-width="4.2" stroke-linejoin="round" stroke-linecap="round"'
DEFS=f'''<defs>
<filter id="hand" x="-15%" y="-15%" width="130%" height="130%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.5" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.11" numOctaves="2" seed="11" result="t"/><feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0.5 0 0 0 0.78" result="a"/><feComposite in="d" in2="a" operator="in"/></filter>
<filter id="handtxt" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="wash" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="34" result="b"/><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="2" result="t"/><feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.1 0 0 0 0.35" result="a"/><feComposite in="b" in2="a" operator="in"/></filter>
<filter id="blush" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="5" result="t"/><feColorMatrix in="t" type="matrix" values="0 0 0 0 0.42  0 0 0 0 0.33  0 0 0 0 0.24  0.42 0 0 0 -0.06"/></filter>
<radialGradient id="bodyg" cx="38%" cy="30%" r="80%"><stop offset="0" stop-color="#E8B987"/><stop offset="1" stop-color="{BODY}"/></radialGradient></defs>'''
def eye(cx,cy):return f'<ellipse cx="{cx}" cy="{cy}" rx="5" ry="6.4" fill="#3B2F27"/><circle cx="{cx-1.6}" cy="{cy-2.4}" r="1.6" fill="#FFF"/>'
def face_parts(face):
    p=[];ln='fill="none" stroke="#3B2F27" stroke-linecap="round" stroke-linejoin="round"'
    blush='<g filter="url(#blush)"><ellipse cx="107" cy="187" rx="10" ry="6" fill="#F0A99A" opacity="0.8"/><ellipse cx="193" cy="187" rx="10" ry="6" fill="#F0A99A" opacity="0.8"/></g>'
    m=f'<path d="M142 193 Q146 198 150 194 Q154 198 158 193" {ln} stroke-width="3"/>'
    if face=="normal":p+=[eye(126,170),eye(174,170),m,blush]
    elif face=="tired":p+=['<path d="M117 170 Q126 184 135 170 Z" fill="#3B2F27"/><path d="M165 170 Q174 184 183 170 Z" fill="#3B2F27"/>',f'<path d="M114 170 L138 170 M162 170 L186 170" {ln} stroke-width="3.4"/>',f'<path d="M144 196 Q150 194 156 196" {ln} stroke-width="3"/>']
    elif face=="sleep":p+=[f'<path d="M116 170 Q126 179 136 170 M164 170 Q174 179 184 170" {ln} stroke-width="3.6"/>',m,blush]
    elif face=="trouble":p+=[f'<path d="M117 163 L133 170 L117 177 M183 163 L167 170 L183 177" {ln} stroke-width="3.8"/>',f'<path d="M140 196 Q145 191 150 196 Q155 201 160 196" {ln} stroke-width="3"/>']
    elif face=="blank":p+=[eye(126,170),eye(174,170),'<ellipse cx="150" cy="197" rx="3.6" ry="4.4" fill="#3B2F27"/>']
    p.append('<path d="M144 182 Q150 179 156 182 Q150 190 144 182 Z" fill="#8A5A34"/>');return "".join(p)
FUR='fill="none" stroke="#A9743F" stroke-width="3" stroke-linecap="round"'
def plume(d,f):return f'<path d="{d}" fill="{TAIL}" {OUT}/><path d="{f}" {FUR}/>'
TF=plume("M196 246 Q258 262 272 206 Q282 158 252 146 Q228 142 230 170 Q236 204 208 212 Z","M252 168 Q258 190 250 214 M240 182 Q244 198 236 218")
TS=plume("M104 246 Q42 262 28 206 Q18 158 48 146 Q72 142 70 170 Q64 204 92 212 Z","M48 168 Q42 190 50 214 M60 182 Q56 198 64 218")
FEET=f'<ellipse cx="124" cy="258" rx="17" ry="9" fill="{ARM}" {OUT}/><ellipse cx="176" cy="258" rx="17" ry="9" fill="{ARM}" {OUT}/>'
def paw(cx,cy,r=0,rx=11,ry=15):return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{ARM}" {OUT} transform="rotate({r} {cx} {cy})"/>'
def master(face,look=0):
    s=look*.5
    return (f'<path d="M80 124 Q76 98 98 97 Q118 98 118 120" fill="{BODY}" {OUT}/><path d="M182 120 Q182 98 202 97 Q224 98 220 124" fill="{BODY}" {OUT}/>'
    f'<ellipse cx="98" cy="119" rx="9" ry="10" fill="{EAR_IN}"/><ellipse cx="202" cy="119" rx="9" ry="10" fill="{EAR_IN}"/><ellipse cx="150" cy="183" rx="85" ry="78" fill="url(#bodyg)" {OUT}/>'
    f'<ellipse cx="{150+look}" cy="205" rx="54" ry="47" fill="{BELLY}"/><path d="M{150+s} 110 Q{148+s} 124 {151+s} 140" fill="none" stroke="#8A5A34" stroke-width="8" stroke-linecap="round"/>'
    f'<path d="M{136+s} 114 Q{135+s} 122 {137+s} 130 M{165+s} 114 Q{166+s} 122 {164+s} 130" fill="none" stroke="#B9814C" stroke-width="4" stroke-linecap="round"/><g transform="translate({look} 0)">{face_parts(face)}</g>')
def cover(d,v):return f'<path d="{d}" fill="{LEAF}" {OUT}/><path d="{v}" fill="none" stroke="{LEAF_D}" stroke-width="3.4" stroke-linecap="round"/>'
def zz():return f'<g font-family="{FONT}" fill="#7C8A99"><text x="228" y="98" font-size="30">z</text><text x="250" y="70" font-size="44">Z</text></g>'
def marune(pose,face):
    if pose=="stand":return TF+master(face)+FEET+paw(76,216,18)+paw(224,216,-18)
    if pose=="side":return TS+FEET+master(face,14)+paw(76,216,18)+paw(224,216,-18)
    if pose=="hold":return TF+master(face)+FEET+paw(112,232,-35)+paw(188,232,35)
    if pose=="blanket":
        return TF+master(face)+cover("M60 218 Q150 190 240 218 Q248 254 226 266 Q150 280 74 266 Q52 254 60 218 Z","M80 234 Q150 214 220 234 M150 224 L150 270 M112 226 L104 262 M188 226 L196 262")+paw(112,216,0,10,10)+paw(188,216,0,10,10)+(zz() if face=="sleep" else "")
    if pose=="lie":
        return f'<path d="M44 150 Q40 96 96 98 L204 98 Q260 96 256 150 L256 196 Q260 236 204 234 L96 234 Q40 236 44 196 Z" fill="#FFFDF8" {OUT}/>'+master(face)+cover("M48 214 Q150 176 252 214 Q262 256 236 268 Q150 284 64 268 Q38 256 48 214 Z","M70 232 Q150 204 230 232 M150 214 L150 272 M108 222 L98 264 M192 222 L202 264")+paw(108,210,0,10,10)+paw(192,210,0,10,10)+(zz() if face=="sleep" else "")
O=f'stroke="{LINE}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
W_="#FFFDF8"
def T(x,y,t,s,fill=INK,a="middle"):return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="{FONT}" font-size="{s}" fill="{fill}">{t}</text>'
def bowl():return f'<path d="M-120 -120 Q-112 0 0 0 Q112 0 120 -120 Z" fill="#C97B63" {O}/><ellipse cx="0" cy="-120" rx="120" ry="28" fill="#B9C98F" {O}/>'
def tv(label="23:10"):
    s=f'<path d="M-90 0 H90 M0 0 V-40" {O} fill="none"/><rect x="-230" y="-330" width="460" height="292" rx="26" fill="#5A5F66" {O}/><rect x="-204" y="-304" width="408" height="240" rx="12" fill="#2F3A4A"/>'
    return s+T(0,-150,label,120,"#F6DFA0")
def clock():
    return f'<circle cx="0" cy="-200" r="190" fill="{W_}" {O}/><path d="M0 -200 V-340 M0 -200 L-58 -292" fill="none" stroke="{LINE}" stroke-width="16" stroke-linecap="round"/><circle cx="0" cy="-200" r="14" fill="{LINE}"/>'+''.join(f'<circle cx="{round(160*__import__("math").sin(i*0.5236),1)}" cy="{round(-200-160*__import__("math").cos(i*0.5236),1)}" r="8" fill="#DCCFBC"/>' for i in range(12))
def calendar(m="1月",d="1"):
    return f'<rect x="-190" y="-390" width="380" height="390" rx="22" fill="{W_}" {O}/><path d="M-190 -300 V-368 Q-190 -390 -168 -390 H168 Q190 -390 190 -368 V-300 Z" fill="#E0796B" {O}/>'+T(0,-322,m,62,"#FFF")+T(0,-90,d,230,INK)
