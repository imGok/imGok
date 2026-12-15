import random as R, math
def rect(x,y,w,h,c,extra=''):
 a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#{c}" {extra}/>')
def poly(p,c):a(f'<polygon points="{p}" fill="#{c}"/>')
def oval(x,y,w,h,c):
 for j in range(-h,h+1):
  k=round(w*math.sqrt(1-(j/(h+.35))**2))
  rect(x-k,y+j,2*k+1,1,c)
def group(s):a('<g class="'+s+'">')
def end():a('</g>')
def scene(mode,weather='clear',season=0):
 global a
 R.seed(18)
 n=mode=='night'
 s=[];a=s.append
 a('''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="544" viewBox="0 0 400 136" shape-rendering="crispEdges">
 <title>imGok • Living Desk in Toulouse</title><style>
 @keyframes drift{to{transform:translateX(19px)}}.cloud{animation:drift 18s steps(19) infinite alternate}
 @keyframes breath{50%{transform:translateY(-1px)}}.cat{animation:breath 4s steps(2) infinite}
 @keyframes ear{0%,74%,81%,100%{transform:none}77%{transform:translate(-1px,2px) rotate(-12deg)}}.ear{transform-origin:292px 97px;animation:ear 6s infinite}
 @keyframes fade{50%{opacity:.15}}.star{animation:fade 3s infinite}.cursor{animation:fade 1s steps(2) infinite}
 @keyframes rise{0%{opacity:0}40%{opacity:.8}100%{opacity:0;transform:translate(2px,-10px)}}.steam,.steam2{animation:rise 3s steps(12) infinite}.steam2{animation-delay:-1.5s}
 @keyframes type{0%,10%{transform:scaleX(.05)}80%,100%{transform:scaleX(1)}}.code{transform-origin:169px 0;animation:type 6s steps(12) infinite}
 @keyframes fall{to{transform:translate(-4px,18px)}}.rain{animation:fall .55s linear infinite}.snow{animation:fall 3s linear infinite}
 @media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>''')
 colors=('151839','554783','fc927b') if n else ('539dd5','96d8ea','ffdfb6')
 if weather=='rain':colors=('181d36','354864','808499') if n else ('536e91','93adbf','d5d9d4')
 for y in range(0,86,2):
  t=y/43;i=int(t);f=t-i
  rect(0,y,400,2,''.join('%02x'%round(int(colors[i][j:j+2],16)*(1-f)+int(colors[i+1][j:j+2],16)*f) for j in (0,2,4)))
 if n:
  group('star')
  for i in range(75):rect(R.randrange(400),R.randrange(53),1,1,'fff4cf')
  end()
 if weather=='clear':
  for r in [15,11,8]:rect(0,0,1,1,'ffffff');a(f'<circle cx="273" cy="17" r="{r}" fill="#fff3c9" opacity="{1 if r==10 else .09}"/>')
  oval(273,17,8,8,"fff3c9")
 group('cloud')
 for x,y in [(27,23),(87,12),(107,39),(225,42),(330,28),(375,11),(-15,46)]:
  for i in range(12):
   j=R.randint(-23,23);h=R.randint(1,10-int(abs(j)/3))
   rect(x+j,y-h,14,h,'84609a' if n else 'fff6df','opacity=".55"')
  rect(x-32,y+2,43,1,'faad99' if n else 'fff6df')
 end()
 for i in range(0,401,4):rect(i,57+round(4*math.cos(i/17))+R.randrange(3),4,32,'775881' if n else '99a8bd')
 for layer in range(2):
  x=0
  while x<400:
   y=R.randrange(57,70)+layer*11;w=R.randrange(12,30)
   c=(['644669','443855'] if n else ['dc947c','b46c62'])[layer]
   d=(['48385e','302b49'] if n else ['ab5758','763f4c'])[layer]
   rect(x,y,w,32,c);rect(x+3,y-7,3,7,d)
   poly(f'{x-1},{y} {x+4},{y-5} {x+w-5},{y-5} {x+w+1},{y}',d)
   rect(x,y,w,1,'e78d76')
   for j in range(x+2,x+w-2,5):
    for k in range(y+3,88,7):rect(j,k,2,4,'ffd48b' if R.random()<.35 and n else d)
   x+=w
 # Saint-Sernin
 for j,w in enumerate([12,10,8,7,5]):
  y=64-j*8;rect(327-w,y,2*w,9,'ad6366' if n else 'ed9b73');rect(327,y,w,9,'703f59' if n else 'bd6857')
  rect(326-w,y,2*w+2,1,'ffd099')
  for i in range(328-w,327+w-1,4):rect(i,y+2,2,5,'ffd48b' if n else '653c51')
 poly('321,32 327,13 333,32','343655');rect(327,10,1,7,'413654');rect(325,12,5,1,'413654')
 if weather in ('rain','snow'):
  group(weather)
  for i in range(240):rect(R.randrange(400),R.randrange(-17,88),1,4 if weather=='rain' else 1,'ffffff','opacity=".54"')
  end()
 dark='15152a'
 for x in [0,98,286,394]:
  rect(x,0,6,91,dark);rect(x+5,0,1,88,'87566b');rect(x+6,0,1,88,'e8a181')
 rect(0,86,400,16,dark);rect(0,86,400,2,'a26466');rect(0,89,400,3,'54364f')
 rect(0,101,400,35,'63394b' if n else 'b87155');rect(0,101,400,2,'f99c70')
 for i in range(110):rect(R.randrange(400),R.randrange(104,136),R.randrange(3,34),1,R.choice(['422640','f39462']),'opacity=".32"')
 for y in [114,131]:rect(0,y,400,1,'48293e')
 # bonsai
 oval(54,108,39,4,'36223c')
 poly('42,93 53,82 44,69 52,61 68,56 63,44 68,43 74,58 56,69 64,79 58,94','362032')
 poly('49,90 58,79 51,69 69,58 54,69 61,79','96504a')
 poly('52,72 29,61 24,53 31,60 52,66 81,70 88,61 83,73','392034')
 palette=[['142e39','19504d','28806a','75bb70'],['332845','873e60','e98491','ffd4b0'],['392338','8e3937','ee6436','ffba4c']][season]
 for x,y,w in [(28,54,23),(69,42,20),(85,61,17),(46,37,17),(57,29,18),(16,69,13)]:
  for j,c in enumerate(palette):
   for i in range(16):
    u=R.randint(-w,w);v=int(5*(u/w)**2)
    rect(x+u-3,y+v-j*3+R.randint(-3,1),R.randrange(3,9),R.randrange(2,6),c)
 oval(52,92,24,4,palette[1]);rect(30,104,8,4,dark);rect(66,104,8,4,dark)
 poly('24,92 80,92 74,105 30,105','23213b');rect(24,92,56,3,'62708a');rect(30,96,44,2,'394260')
 # mac
 oval(195,110,66,4,'402339')
 poly('184,90 206,90 210,107 180,107','888299');rect(177,106,36,3,'ccc5c2')
 rect(129,22,132,75,dark);rect(131,20,128,79,dark);rect(133,24,124,62,'1b2136')
 rect(130,87,130,10,'bdbcc8');rect(132,97,126,2,'84829c');rect(193,91,4,4,'55546f');rect(196,89,1,1,'55546f')
 rect(133,24,124,6,'343653')
 for j,c in enumerate(['ff8278','f8c575','70ceae']):rect(136+j*4,26,2,2,c)
 rect(133,30,22,56,'242b43')
 for j in range(10):rect(137+j%3*2,35+j*4,10,1,'646782')
 for j in range(12):
  x=160+[0,4,8,12,16,20,20,16,12,8,4,0][j]
  if j==8:group('code')
  for i in range(R.randint(2,4)):
   w=R.randint(4,10);rect(x,35+j*4,w,2,R.choice(['83ded5','72bafa','dc8ff5','ffc076','f47e98']));x+=w+2
  if j==8:end()
 group('cursor');rect(169,79,1,3,'ffffff');end()
 rect(214,34,40,47,'11192b');rect(214,34,40,4,'49506c')
 for j in range(3):rect(216+j*3,35,1,1,'b7c8e1')
 for y,row in enumerate(["xx         xx","xxx       xxx","xxxx     xxxx","xxxxxxxxxxxxx","xxxxxxxxxxxxx","xx  xxxxx  xx","xx  xxxxx  xx","xxxxx   xxxxx"," xxxxx xxxxx ","   xxxxxxx   "]):
  for x,k in enumerate(row):
   if k=='x':rect(221+x*2,44+y*2,2,2,'a4c6de')
 for j in range(5):rect(218+2-abs(j-2),70+j,2,1,'83ded5')
 rect(224,74,5,1,'83ded5')
 poly('149,116 229,116 235,128 143,128',dark)
 for j in range(3):
  for i in range(13):rect(150+i*6-j,117+j*3,5,2,'bdb7ca' if i else 'ed8977')
 oval(253,122,8,5,'b7b1c8')
 # mug
 rect(95,99,13,12,'f1a469');rect(98,102,7,6,dark);rect(104,94,18,21,'d56c4f');rect(105,94,5,19,'ffae70');rect(104,94,18,2,'ffe0a6')
 for x,g in [(110,'steam'),(116,'steam2')]:
  group(g)
  for i in range(9):rect(x+round(math.sin(i*.7)*2),90-i,2,1,'ffedd7')
  end()
 # british shorthair
 oval(331,119,57,7,'342038')
 fur='737998';light='a1a5bd';shade='474865'
 group('cat')
 for x,y,w,h,c in [(342,101,37,20,dark),(342,101,35,19,shade),(343,98,32,16,fur),(342,89,23,7,light),(325,104,18,15,fur)] :oval(x,y,w,h,c)
 end()
 for x,k in [(287,1),(319,-1)]:
  if k==1:group('ear')
  poly(f'{x},104 {x},84 {x+k*17},97',dark);poly(f'{x+k*2},101 {x+k*2},88 {x+k*14},98',fur);poly(f'{x+k*4},99 {x+k*4},91 {x+k*11},97','ce8690')
  if k==1:end()
 oval(303,106,22,15,shade);oval(303,104,21,14,fur);oval(303,96,13,5,light)
 for x in [294,309]:
  oval(x+1,111,6,4,'c6bfd0');rect(x-3,105,7,2,dark);rect(x-4,104,1,2,dark);rect(x+4,104,1,2,dark)
 rect(300,109,5,2,'57374c');rect(302,111,1,2,dark);rect(299,113,3,1,dark);rect(303,113,3,1,dark)
 for x in [286,318]:
  for y in [110,113]:rect(x-5,y,9,1,'dfcbd1')
 for x in [290,316]:oval(x,119,8,3,light)
 oval(356,116,22,7,shade);oval(351,115,22,5,fur);oval(335,115,7,5,light)
 a('</svg>')
 return ''.join(s)
if __name__=='__main__':
 for m in ['day','night']:open(m+'.svg','w').write(scene(m))
