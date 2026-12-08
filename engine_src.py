import json,urllib.request,os
SQ=[f"{chr(97+(i%4)*2+(1 if (i//4)%2 else 0))}{i//4+1}" for i in range(32)]
S_D="0E0E0E0E F0F0F0F0 3 4 0F0F0F0F 70707070 4 5 0E0E0E0E F0F0F0F0 -5 -4 0F0F0F0F 70707070 -4 -3".split()
S=[(int(S_D[i],16),int(S_D[i+1],16),int(S_D[i+2]),int(S_D[i+3])) for i in range(0,16,4)]
N=[[-1]*4 for _ in range(32)]
for i in range(32):
    b=1 << i
    for d in range(4):
        me,mo,se,so=S[d]
        s=((b&me)<<se if se>0 else (b&me)>>-se)|((b&mo)<<so if so>0 else (b&mo)>>-so)
        if s&0xFFFFFFFF:N[i][d]=s.bit_length()-1
INV=[[-1]*32 for _ in range(4)]
for s in range(32):
    for d in range(4):
        if N[s][d]!=-1:INV[d][N[s][d]]=s
SHIFTS=S; NB=N
def ry(dirs):
    out=[]
    for s in range(32):
        f=1 << s; m=0
        for _ in range(7):
            nf=0
            for d in dirs:
                me,mo,se,so=SHIFTS[d]
                nf|=((f&me)<<se if se>0 else (f&me)>>-se)|((f&mo)<<so if so>0 else (f&mo)>>-so)
            f=nf&0xFFFFFFFF; m|=f
        out.append(m)
    return out
BR,WR=ry((0,1)),ry((2,3))
PB=[3, 9, 10, 6, 3, 7, 6, 0, 2, 8, 9, 5, 9, 13, 12, 6, 11, 17, 18, 14, 21, 25, 24, 18, 28, 34, 35, 31, 1, 5, 4, -2];PW=[PB[(7-(i//4))*4+(3-(i&3))] for i in range(32)];KP=[-4, 4, 6, 0, 0, 6, 4, -4, -2, 6, 8, 2, 2, 8, 6, -2, -2, 6, 8, 2, 2, 8, 6, -2, -4, 4, 6, 0, 0, 6, 4, -4]
def bt(vals):return tuple(tuple(sum(vals[c*8+i] for i in range(8) if (b>>i)&1) for b in range(256)) for c in range(4))
T1,T2,T3,T4=bt([100+PB[i] for i in range(32)]),bt([275+KP[i] for i in range(32)]),bt([-(100+PW[i]) for i in range(32)]),bt([-(275+KP[i]) for i in range(32)])
def ev(st,clk):
    bm,bk,wm,wk,stm=st; o=bm|bk|wm|wk; t=o.bit_count()
    sc=(T1[0][bm&255]+T2[0][bk&255]+T3[0][wm&255]+T4[0][wk&255] +
        T1[1][(bm>>8)&255]+T2[1][(bk>>8)&255]+T3[1][(wm>>8)&255]+T4[1][(wk>>8)&255] +
        T1[2][(bm>>16)&255]+T2[2][(bk>>16)&255]+T3[2][(wm>>16)&255]+T4[2][(wk>>16)&255] +
        T1[3][(bm>>24)&255]+T2[3][(bk>>24)&255]+T3[3][(wm>>24)&255]+T4[3][(wk>>24)&255])
    e=~o&0xFFFFFFFF
    for m,dirs,sgn in [(bm,(2,3),2),(bk,(0,1,2,3),3),(wm,(0,1),-2),(wk,(0,1,2,3),-3)]:
        if dirs==(0,1): ms=((m&SHIFTS[0][0])<<SHIFTS[0][2] if SHIFTS[0][2]>0 else (m&SHIFTS[0][0])>>-SHIFTS[0][2])|((m&SHIFTS[0][1])<<SHIFTS[0][3] if SHIFTS[0][3]>0 else (m&SHIFTS[0][1])>>-SHIFTS[0][3])|((m&SHIFTS[1][0])<<SHIFTS[1][2] if SHIFTS[1][2]>0 else (m&SHIFTS[1][0])>>-SHIFTS[1][2])|((m&SHIFTS[1][1])<<SHIFTS[1][3] if SHIFTS[1][3]>0 else (m&SHIFTS[1][1])>>-SHIFTS[1][3])
        elif dirs==(2,3): ms=((m&SHIFTS[2][0])<<SHIFTS[2][2] if SHIFTS[2][2]>0 else (m&SHIFTS[2][0])>>-SHIFTS[2][2])|((m&SHIFTS[2][1])<<SHIFTS[2][3] if SHIFTS[2][3]>0 else (m&SHIFTS[2][1])>>-SHIFTS[2][3])|((m&SHIFTS[3][0])<<SHIFTS[3][2] if SHIFTS[3][2]>0 else (m&SHIFTS[3][0])>>-SHIFTS[3][2])|((m&SHIFTS[3][1])<<SHIFTS[3][3] if SHIFTS[3][3]>0 else (m&SHIFTS[3][1])>>-SHIFTS[3][3])
        else: ms=((m&SHIFTS[0][0])<<SHIFTS[0][2] if SHIFTS[0][2]>0 else (m&SHIFTS[0][0])>>-SHIFTS[0][2])|((m&SHIFTS[0][1])<<SHIFTS[0][3] if SHIFTS[0][3]>0 else (m&SHIFTS[0][1])>>-SHIFTS[0][3])|((m&SHIFTS[1][0])<<SHIFTS[1][2] if SHIFTS[1][2]>0 else (m&SHIFTS[1][0])>>-SHIFTS[1][2])|((m&SHIFTS[1][1])<<SHIFTS[1][3] if SHIFTS[1][3]>0 else (m&SHIFTS[1][1])>>-SHIFTS[1][3])|((m&SHIFTS[2][0])<<SHIFTS[2][2] if SHIFTS[2][2]>0 else (m&SHIFTS[2][0])>>-SHIFTS[2][2])|((m&SHIFTS[2][1])<<SHIFTS[2][3] if SHIFTS[2][3]>0 else (m&SHIFTS[2][1])>>-SHIFTS[2][3])|((m&SHIFTS[3][0])<<SHIFTS[3][2] if SHIFTS[3][2]>0 else (m&SHIFTS[3][0])>>-SHIFTS[3][2])|((m&SHIFTS[3][1])<<SHIFTS[3][3] if SHIFTS[3][3]>0 else (m&SHIFTS[3][1])>>-SHIFTS[3][3])
        sc+=sgn*(ms&e&0xFFFFFFFF).bit_count()
    b_adv,w_adv=bm&0xFF00000,wm&0xFF0
    while b_adv:
        i=(b_adv&-b_adv).bit_length()-1; 
        if not(BR[i]&(wm|wk)):sc+=80
        b_adv&=b_adv-1
    while w_adv:
        i=(w_adv&-w_adv).bit_length()-1; 
        if not(WR[i]&(bm|bk)):sc-=80
        w_adv&=w_adv-1
    for m,k,dirs in [(bm|bk,bm,(2,3)),(wm|wk,wm,(0,1))]:
        if dirs==(0,1): ms=((m&SHIFTS[0][0])<<SHIFTS[0][2] if SHIFTS[0][2]>0 else (m&SHIFTS[0][0])>>-SHIFTS[0][2])|((m&SHIFTS[0][1])<<SHIFTS[0][3] if SHIFTS[0][3]>0 else (m&SHIFTS[0][1])>>-SHIFTS[0][3])|((m&SHIFTS[1][0])<<SHIFTS[1][2] if SHIFTS[1][2]>0 else (m&SHIFTS[1][0])>>-SHIFTS[1][2])|((m&SHIFTS[1][1])<<SHIFTS[1][3] if SHIFTS[1][3]>0 else (m&SHIFTS[1][1])>>-SHIFTS[1][3])
        else: ms=((m&SHIFTS[2][0])<<SHIFTS[2][2] if SHIFTS[2][2]>0 else (m&SHIFTS[2][0])>>-SHIFTS[2][2])|((m&SHIFTS[2][1])<<SHIFTS[2][3] if SHIFTS[2][3]>0 else (m&SHIFTS[2][1])>>-SHIFTS[2][3])|((m&SHIFTS[3][0])<<SHIFTS[3][2] if SHIFTS[3][2]>0 else (m&SHIFTS[3][0])>>-SHIFTS[3][2])|((m&SHIFTS[3][1])<<SHIFTS[3][3] if SHIFTS[3][3]>0 else (m&SHIFTS[3][1])>>-SHIFTS[3][3])
        sc+=(4 if k==bm else -4 if k==wm else 0)*(ms&0xFFFFFFFF&(bm if k==bm else wm)).bit_count()
    sc+=(100*(bm.bit_count()-wm.bit_count())+300*(bk.bit_count()-wk.bit_count()))*(24-t)//120
    if clk>=24:sc+=(-12 if t>4 and sc>50 else 12 if t>4 and sc<-50 else 0)
    return (sc if stm else -sc)+4
def dsc(bm,bk,wm,wk,stm):
    m=(100*(bm.bit_count()-wm.bit_count())+350*(bk.bit_count()-wk.bit_count()))*(1 if stm else -1)
    return -12 if m>30 else 12 if m<-30 else 0
def gm(st):
    bm,bk,wm,wk,stm=st; f=(bm|bk) if stm else (wm|wk); en=(wm|wk) if stm else (bm|bk); o=bm|bk|wm|wk; e=~o&0xFFFFFFFF; men=bm if stm else wm; k=bk if stm else wk; fd=(0,1) if stm else (2,3); j=0; ast=[]
    for d in range(4):
        me,mo,se,so=SHIFTS[d]; p=(men if d in fd else 0)|k; sb=(((p&me)<<se if se>0 else (p&me)>>-se)|((p&mo)<<so if so>0 else (p&mo)>>-so))&0xFFFFFFFF; tb=sb&e
        while tb:
            to=(tb&-tb).bit_length()-1; tb&=tb-1; fs=INV[d][to]
            if fs!=-1 and ((1<<fs)&f):
                c=(not((1<<fs)&(bk if stm else wk))) and ((stm and to>=28) or (not stm and to<=3)); ast.append((fs,to,0,c,(fs,to),0))
        jo=sb&en
        if jo:
            me2,mo2,se2,so2=SHIFTS[d]; l=(((jo&me2)<<se2 if se2>0 else (jo&me2)>>-se2)|((jo&mo2)<<so2 if so2>0 else (jo&mo2)>>-so2))&0xFFFFFFFF&e
            if l:
                inv=d^3; me3,mo3,se3,so3=SHIFTS[inv]; mid=(((l&me3)<<se3 if se3>0 else (l&me3)>>-se3)|((l&mo3)<<so3 if so3>0 else (l&mo3)>>-so3))&0xFFFFFFFF; sm=(((mid&me3)<<se3 if se3>0 else (mid&me3)>>-se3)|((mid&mo3)<<so3 if so3>0 else (mid&mo3)>>-so3))&0xFFFFFFFF; j|=(sm&p)
    if j:
        aj=[]; ik=bk if stm else wk; em=wm if stm else bm; ek=wk if stm else bk
        def dfs(sq,ce,co,cm,path):
            is_k=bool((1<<path[0])&ik); cn=(not is_k) and ((stm and sq>=28) or (not stm and sq<=3))
            if cn: val=100*(cm&em).bit_count()+275*(cm&ek).bit_count(); aj.append((path[0],sq,cm,True,path,val)); return
            m=False
            for d in (range(4) if is_k else fd):
                mid=NB[sq][d]
                if mid!=-1 and ((1<<mid)&ce) and not ((1<<mid)&cm):
                    to=NB[mid][d]
                    if to!=-1 and not ((1<<to)&co):
                        m=True; dfs(to,ce&~(1<<mid),co&~(1<<mid)^((1<<sq)|(1<<to)),cm|(1<<mid),path+(to,))
            if not m and cm!=0: val=100*(cm&em).bit_count()+275*(cm&ek).bit_count(); aj.append((path[0],sq,cm,False,path,val))
        while j: s=(j&-j).bit_length()-1; j&=j-1; dfs(s,en,o,0,(s,))
        return aj
    return ast
def mk(st,mv):
    bm,bk,wm,wk,stm=st; fs,ts,cm,c,p,v=mv; bm&=~cm; bk&=~cm; wm&=~cm; wk&=~cm
    if stm:
        if (1<<fs)&bk: bk^=(1<<fs); bk|=(1<<ts)
        else: bm^=(1<<fs); bk|=(1<<ts) if c else 0; bm|=(0 if c else (1<<ts))
    else:
        if (1<<fs)&wk: wk^=(1<<fs); wk|=(1<<ts)
        else: wm^=(1<<fs); wk|=(1<<ts) if c else 0; wm|=(0 if c else (1<<ts))
    return (bm,bk,wm,wk,not stm)
TT,HI,KI,PATH,NODES,MN,AB={}, {'b':{},'w':{}},[None]*1024,set(),0,0,False
def odr(ms,tm,ek,stm,ply,k1,k2,bkm):
    ts='b' if stm else 'w'; sc=[]
    for m in ms:
        if m==tm: s=2000000
        elif m[2]!=0: s=100000+m[5]+HI[ts].get((m[0],m[1]),0)
        elif m==k1: s=90000
        elif m==k2: s=89000
        elif (not((1<<m[0])&bkm)) and ((stm and m[1]>=28) or (not stm and m[1]<=3)): s=9500+HI[ts].get((m[0],m[1]),0)
        else: s=HI[ts].get((m[0],m[1]),0)
        sc.append((s,m))
    sc.sort(key=lambda x:x[0],reverse=True); return [m for _,m in sc]
def qs(st,clk,tp,a,b,d,h,ce=None):
    global NODES,AB; NODES+=1
    if NODES>=MN: AB=True; return 0
    if clk>=40 or tp>=400: return dsc(*st)
    if d<=0: return ce if ce is not None else ev(st,clk)
    ms=gm(st)
    if not ms: return -100000+tp
    if ms[0][2]==0:
        s=ce if ce is not None else ev(st,clk)
        if s>=b: return s
        if s>a: a=s
        bt=s
        for m in [m for m in ms if m[3]]:
            ns=mk(st,m); sc=-qs(ns,clk+1,tp+1,-b,-a,d-1,None)
            if AB: return 0
            if sc>bt: bt=sc; a=max(a,bt)
            if a>=b: break
        return bt
    sc=sorted([(100000+m[5],m) for m in ms],key=lambda x:x[0],reverse=True); bt=-200000
    for _,m in sc:
        ns=mk(st,m); s=-qs(ns,0,tp+1,-b,-a,d-1,None)
        if AB: return 0
        if s>bt: bt=s; a=max(a,bt)
        if a>=b: break
    return bt
def nm(st,clk,tp,d,a,b):
    global NODES,AB; NODES+=1
    if NODES>=MN: AB=True; return 0
    if clk>=40 or tp>=400: return dsc(*st)
    bm,bk,wm,wk,stm=st; h=(st,clk) if clk>=24 else st
    if h in PATH: return dsc(*st)
    PATH.add(h)
    try:
        ao=a; ce=None; tm=None
        if h in TT:
            depth,bb,m,s,ev_v=TT[h]; tm=m; ce=ev_v
            if depth>=d:
                if bb==0: return s
                if bb==1 and s>=b: return s
                if bb==2 and s<=a: return s
        if d<=0: return qs(st,clk,tp,a,b,32,h,ce)
        ms=gm(st)
        if not ms: return -100000+tp
        ply=max(0,min(511,tp)); k1,k2=KI[ply*2],KI[ply*2+1]; bkm=bk if stm else wk; ms=odr(ms,tm,wm|wk if stm else bm|bk,stm,ply,k1,k2,bkm); bm_m,bs=ms[0],-200000
        for i,m in enumerate(ms):
            ns=mk(st,m); ic=(m[2]!=0); cd=d if (len(ms)==1 or ic) else d-1
            if i==0: s=-nm(ns,clk+(0 if ic else 1),tp+1,cd,-b,-a)
            else:
                red=1 if (i>=3 and d>=3 and not ic and not m[3]) else 0
                s=-nm(ns,clk+(0 if ic else 1),tp+1,cd-red,-a-1,-a)
                if s>a and (red>0 or s<b): s=-nm(ns,clk+(0 if ic else 1),tp+1,cd,-b,-a)
            if AB: return 0
            if s>bs: bs,bm_m=s,m
            a=max(a,s)
            if a>=b:
                if not ic:
                    ts='b' if stm else 'w'
                    if KI[ply*2]!=m: KI[ply*2+1]=KI[ply*2]; KI[ply*2]=m
                    HI[ts][(m[0],m[1])]=HI[ts].get((m[0],m[1]),0)+d*d
                break
        bb=0 if ao<bs<b else (1 if bs>=b else 2)
        if h not in TT or d>=TT[h][0]: TT[h]=(d,bb,bm_m,bs,ce if ce is not None else ev(st,clk))
        return bs
    finally: PATH.discard(h)
def sv(st,clk,tp,bud):
    global NODES,MN,AB,TT,PATH; NODES,MN,AB,PATH=0,bud,False,set(); ms=gm(st)
    if len(ms)==1: return ms[0]
    bm_m,ls,ln=ms[0],0,0; h=(st,clk) if clk>=24 else st
    for d in range(1,20):
        if d>3 and NODES+1.3*ln>bud*1.35: break
        in_n=NODES; a,b,ib,is_s,comp=ls-40,ls+40,None,ls,True
        for _ in range(3):
            s=nm(st,clk,tp,d,a,b)
            if AB: comp=False; break
            if s<=a: a=-200000
            elif s>=b: b=200000
            else: is_s=s; ib=TT[h][2] if h in TT else None; break
        if not comp or AB: break
        ln=NODES-in_n; bm_m=ib or bm_m; ls=is_s
    if len(TT)>8e5: TT.clear()
    return bm_m
def main():
    global HI
    u=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:18100'); pl,us,pl_d,cg=14000000,0,0,None
    while pl_d<24:
        try:
            req=urllib.request.Request(f"{u}/game",data=b'{}',headers={'Content-Type':'application/json'},method='POST')
            with urllib.request.urlopen(req) as res: g=json.loads(res.read().decode())
        except Exception: break
        if g.get('status')=='done': break
        while g.get('status')=='your_move':
            if g['game']!=cg: TT.clear(); HI={'b':{},'w':{}}; cg=g['game']
            p=g['position'].split(); bm=bk=wm=wk=0
            for i,c_ in enumerate(p[0]):
                if c_=='b': bm|=(1<<i)
                elif c_=='B': bk|=(1<<i)
                elif c_=='w': wm|=(1<<i)
                elif c_=='W': wk|=(1<<i)
            st=(bm,bk,wm,wk,(p[1]=='b')); clk=int(p[2]); tp=g['plies']
            if len(g['legal_moves'])==1: mv=g['legal_moves'][0]
            else:
                est=(24-pl_d)*52+max(8,56-tp//2); b=(pl-us)//est
                pc=(bm|bk|wm|wk).bit_count(); b=b*6//5 if pc>=20 else b*5//2 if pc<=6 else b*9//5 if pc<=10 else b
                b=max(1500,min(60000,b)); b=min(b,9000) if len(g['legal_moves'])==2 else b
                mv_t=sv(st,clk,tp,b); us+=NODES; mv=''.join(SQ[i] for i in mv_t[4])
            if mv not in g['legal_moves']: mv=g['legal_moves'][0]
            req=urllib.request.Request(f"{u}/move",data=json.dumps({'game':g['game'],'move':mv}).encode(),headers={'Content-Type':'application/json'},method='POST')
            with urllib.request.urlopen(req) as res: g=json.loads(res.read().decode())
        pl_d+=1
if __name__=='__main__':main()
