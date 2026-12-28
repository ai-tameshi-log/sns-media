s=open('scenes.js').read();m=open('main.js').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b,1)
def q(a,b):
    global m
    assert a in m,a; m=m.replace(a,b,1)
r("cal.position.set(0,2.28,-.8);s.add(cal)","cal.position.set(0,2.28,-.8)")
r("P.position.set(.4,1.95,-.6)","P.position.set(.3,1.95,-.6)")
r("sg.position.set(0,2.72,-.6);s.add(sg)","sg.position.set(0,2.72,-.6)")
r("x.position.set(.62,.32,1.0)","x.position.set(.44,.3,1.1)")
r("X4.position.set(.72,.75,1.3)","X4.position.set(.52,.8,1.3)")
r("x.position.set(.52,.42,1.35)","x.position.set(.38,.42,1.35)")
q("6年、かかった…","5年、やり直した…");q("5年分の、|本番|","4年分の、|本番|")
q("2:[[.4,1.7,'え、また元日？',330,700],[2.3,5.1,'わしは、今年も9時に寝る',600,700]]","2:[[.4,1.8,'え、また元日？',330,620],[2.3,5.2,'わしは、今年も9時に寝る',640,620]]")
q("['主人公','2周目'],['主人公','2周目']","['1月1日','2周目'],['大みそか','2周目']");q("['主人公','3周目'],['主人公','4周目'],['主人公','5周目']","['大みそか','3周目'],['大みそか','4周目'],['大みそか','5周目']")
q("[5.4,7.2,'また、2026年…？'","[5.9,7.3,'また、2026年…？'")
q("['今夜0時、',Y]","['年越しの瞬間、',Y]")
open('scenes.js','w').write(s);open('main.js','w').write(m)
