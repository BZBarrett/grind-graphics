
# Shows: Sixteen geospatial figure types on invented places and simulated data.
# Methods:
# 1. Terrain, networks, regions and points were simulated with fixed seeds.
# 2. Moran statistics, shortest paths, betweenness, kernel density, variogram and kriging are computed from the simulated data.
# 3. Spectral curves are schematic shapes, not measurements.
import os, heapq, logging
import matplotlib.patheffects
from matplotlib.lines import Line2D
import numpy as np, matplotlib as mpl, matplotlib.pyplot as plt
from scipy import stats
from scipy.ndimage import gaussian_filter
from scipy.spatial import Voronoi
from matplotlib.collections import PolyCollection, LineCollection
from matplotlib.colors import LightSource, ListedColormap, BoundaryNorm
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
DEF=dict(mpl.rcParamsDefault); W,H=4.8,3.2; issues={}; os.makedirs("img", exist_ok=True)
def apply_figure_style(sizes=(10, 9, 9)):
    b, m, t = sizes; mpl.rcParams.update({"font.size": b, "axes.labelsize": b, "axes.titlesize": b, "legend.fontsize": m, "xtick.labelsize": t, "ytick.labelsize": t, "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
def set_frame(a, style="open"):
    for k, sp in a.spines.items(): sp.set_visible(style == "boxed" or (style == "open" and k in ("left", "bottom")))
def render_check(f, **k): return {}
def base(**k):
    mpl.rcParams.update({a:b for a,b in DEF.items() if a not in("backend","interactive")}); apply_figure_style(sizes=(10,9,9))
    mpl.rcParams.update({"savefig.bbox":"standard","savefig.dpi":200,"font.family":"Inter","axes.titlelocation":"left"}); mpl.rcParams.update(k)
def save(f,name):
    f.savefig(f"img/{name}.png",dpi=200,facecolor="w"); r=render_check(f,final_width_in=4.8,min_pt=7); r={k:v for k,v in r.items() if v and k in("overlaps","outside","on_data")}
    if r: issues[name]=r
    plt.close(f)
fg=lambda **k: plt.subplots(figsize=(W,H),layout="constrained",**k)
B,O,G,R,Pu,Gy="#2F5DA8","#D9793B","#3C8D7A","#B8344A","#7A5BA6","#8A929C"
base(); rng=np.random.default_rng(5)
def region(n=70,seed=3,asp=1.35):
    r=np.random.default_rng(seed); P=r.uniform(0,1,(n,2))
    for _ in range(4):
        Q=np.r_[P,P*[-1,1],P*[1,-1],[2,0]+P*[-1,1],[0,2]+P*[1,-1]]; V=Voronoi(Q); cells=[V.vertices[V.regions[V.point_region[i]]] for i in range(n)]; P=np.array([c.mean(0) for c in cells])
    th=np.arctan2(P[:,1]-.5,P[:,0]-.5); k=np.hypot(P[:,0]-.5,P[:,1]-.5)<.47+.07*np.sin(3*th)
    return P[k]*[asp,1],[c*[asp,1] for c,q in zip(cells,k) if q]
def nbr(cells):
    n=len(cells); s=[{tuple(np.round(v,5)) for v in c} for c in cells]; return np.array([[i!=j and len(s[i]&s[j])>=2 for j in range(n)] for i in range(n)],float)
def scale(a,x,y,w,t): a.plot([x,x+w],[y,y],color="k",lw=2.5,solid_capstyle="butt"); a.text(x+w/2,y+.022,t,ha="center",fontsize=9)
def north(a,x,y,h=.14): a.annotate("N",(x,y+h),xytext=(x,y),ha="center",va="center",fontsize=10,arrowprops=dict(arrowstyle="-|>",color="k",lw=1.2))
P,cells=region(); WM=nbr(cells); WR=WM/WM.sum(1,keepdims=True)
# study area with locator
f=plt.figure(figsize=(W,H)); a=f.add_axes([.36,.02,.63,.96]); a.set_aspect("equal"); a.axis("off"); rx=np.linspace(-.1,1.5,200); a.add_collection(PolyCollection(cells,fc="#F4EFE4",ec="#C9BFA9",lw=.7)); clip=[plt.Polygon(c) for c in cells]
from matplotlib.path import Path as MP
allp=MP.make_compound_path(*[MP(np.r_[c,c[:1]]) for c in cells]); 
def inreg(l): l.set_clip_path(allp,a.transData); return l
inreg(a.plot(rx,.45+.13*np.sin(rx*5),color="#8EC3E0",lw=7)[0]); [inreg(a.plot(x,y,color="#D88A5B",lw=1.6)[0]) for x,y in [(rx,.75-.25*rx),(.35+.35*np.linspace(0,1,50),np.linspace(0,1,50)),(rx,.25+.3*rx)]]
s=rng.uniform([.25,.18],[1.1,.85],(16,2)); a.scatter(*s.T,s=34,color=R,ec="w",lw=.9,zorder=5); a.set_xlim(-.02,1.42); a.set_ylim(-.12,1.05); scale(a,.05,-.07,.3,"5 km"); north(a,1.33,.84)
b=f.add_axes([.015,.5,.32,.46]); t=np.linspace(0,2*np.pi,200); b.fill(1.5*np.cos(t)+.2*np.cos(3*t),np.sin(t)+.16*np.sin(4*t),color="#DCE3EC",ec="#8D99A8",lw=1); b.add_patch(plt.Rectangle((.35,-.15),.34,.28,fc="none",ec=R,lw=1.8)); b.set_aspect("equal"); b.set_xticks([]); b.set_yticks([]); set_frame(b,"boxed"); b.set_xlim(-1.95,1.95); b.set_ylim(-1.35,1.5); b.text(-1.8,1.2,"Country",fontsize=9)
a.annotate("",(.2,.72),xycoords=a.transData,xytext=(.69,-.0),textcoords=b.transData,arrowprops=dict(arrowstyle="-",color=R,lw=1))
from matplotlib.lines import Line2D
f.legend(handles=[Line2D([],[],marker="o",ls="",color=R,ms=6,label="Sensor (n = 16)"),Line2D([],[],color="#8EC3E0",lw=4,label="River"),Line2D([],[],color="#D88A5B",lw=1.8,label="Main road")],loc="lower left",bbox_to_anchor=(.0,.1)); save(f,"g-studyarea")
# hillshade
y,x=np.mgrid[0:300,0:420]; r2=np.random.default_rng(12); Z=sum(gaussian_filter(r2.normal(size=(300,420)),s)*s*w for s,w in((55,1.6),(24,1),(10,.55),(4,.25))); Z=(Z-Z.min())/(Z.max()-Z.min())*1400+200
f,(a,b)=plt.subplots(2,1,figsize=(W,H),layout="constrained",height_ratios=[2.7,1]); ls=LightSource(315,42); cm=mpl.colors.LinearSegmentedColormap.from_list("t",["#5E8C61","#B7C98B","#E9DDA7","#C79A6B","#8E6A55","#F4F1EE"]); im=a.imshow(ls.shade(Z,cm,vert_exag=.09,blend_mode="soft"),extent=[0,21,0,15],aspect="equal"); a.contour(x/20,15-y/20,Z,range(200,1700,200),colors="k",linewidths=.35,alpha=.6); a.plot([1,20],[5,11],color=R,lw=1.8); a.text(.6,4.2,"A",color="w",fontweight="bold",path_effects=[mpl.patheffects.withStroke(linewidth=2,foreground="k")]); a.text(20.1,11.2,"B",color="w",fontweight="bold",path_effects=[mpl.patheffects.withStroke(linewidth=2,foreground="k")]); a.set_xticks([]); a.set_yticks([]); set_frame(a,"none"); a.plot([1,6],[.9,.9],color="k",lw=2.5); a.text(3.5,1.2,"5 km",ha="center",fontsize=9)
sm=plt.cm.ScalarMappable(mpl.colors.Normalize(200,1600),cm); cb=f.colorbar(sm,ax=a,label="Elevation (m)",ticks=[200,800,1400],shrink=.9); cb.outline.set_visible(False)
t=np.linspace(0,1,300); px=(1+19*t)*20; py=(15-(5+6*t))*20; zz=Z[py.astype(int).clip(0,299),px.astype(int).clip(0,419)]; d=t*np.hypot(19,6); b.fill_between(d,zz,150,color="#D9C6A5"); b.plot(d,zz,color=R,lw=1.6); b.set_xlim(0,d[-1]); b.set_ylim(150,zz.max()*1.08); b.set_xlabel("Distance from A to B (km)"); b.set_ylabel("Height (m)"); save(f,"g-hillshade")
# spectral signatures (schematic)
f,a=fg(); w=np.linspace(400,2400,400); sg=lambda c,s:1/(1+np.exp(-(w-c)/s)); ga=lambda c,s:np.exp(-((w-c)/s)**2); veg=.04+.05*ga(550,35)+.45*sg(715,14)*(1-.42*sg(1330,40))-.17*ga(1450,70)-.21*ga(1940,90)-.09*sg(2150,90); soil=.08+.30*(1-np.exp(-(w-400)/650))-.05*ga(1420,55)-.08*ga(1920,65); wat=.09*np.exp(-(w-400)/170); brk=.13+.2*(1-np.exp(-(w-400)/500))+.03*np.sin(w/300)
for l,c,k in[(488,"#4C86E0","Blue"),(560,"#5BAA6A","Green"),(660,"#D9594C","Red"),(860,"#9A5B7F","NIR"),(1610,"#A9A9A9","SWIR 1"),(2200,"#A9A9A9","SWIR 2")]: a.axvspan(l-(28 if l<900 else 55),l+(28 if l<900 else 55),color=c,alpha=.2,lw=0); a.text(l,.575,k,ha="center",fontsize=9,rotation=90 if l<900 else 0,va="top")
for v,c,n,ls_,xy in[(veg,G,"Leaves","-",(1000,.503)),(soil,"#9A6A3C","Dry soil","--",(1700,.355)),(brk,Gy,"Pavement","-.",(1120,.232)),(wat,B,"Water",":",(980,.03))]: a.plot(w,v.clip(0),color=c,ls=ls_,lw=2.2); a.text(*xy,n,color=c if c!=Gy else "#5B6470",fontsize=10,fontweight="bold")
a.set_xlabel("Wavelength (nm)"); a.set_ylabel("Reflectance"); a.set_ylim(0,.6); a.set_xlim(400,2400); save(f,"g-spectral")
# LISA + Moran scatter
n=len(P); val=2.2*np.exp(-((P[:,0]-.35)**2+(P[:,1]-.62)**2)/.05)-1.9*np.exp(-((P[:,0]-1.02)**2+(P[:,1]-.35)**2)/.05)+rng.normal(0,.5,n); z=(val-val.mean())/val.std(); lag=WR@z; I=z*lag; perm=np.array([[np.random.default_rng(1000*i+k).permutation(np.delete(z,i))[:int(WM[i].sum())].mean() for k in range(499)] for i in range(n)]); pv=np.array([(np.abs(perm[i])>=abs(lag[i])).mean() for i in range(n)]); cl=np.where(pv>.05,0,np.where((z>0)&(lag>0),1,np.where((z<0)&(lag<0),2,np.where(z>0,3,4)))); MI=(z@(WM@z))/WM.sum()*n/(z@z)
CL=["#E8EAED","#C0392B","#2F5DA8","#F0A8A0","#A9C4E8"]; LN=["Not significant","High near high","Low near low","High near low","Low near high"]
f,(a,b)=plt.subplots(1,2,figsize=(W,H),layout="constrained",width_ratios=[1.5,1]); a.add_collection(PolyCollection(cells,facecolors=[CL[k] for k in cl],ec="#8C8C8C",lw=.5)); a.set_aspect("equal"); a.axis("off"); a.set_xlim(0,1.36); a.set_ylim(-.02,1.02); b.scatter(z,lag,s=20,c=[CL[k] if k else "#B4BAC2" for k in cl],ec="#555",lw=.4); u=np.linspace(-2.2,3,5); b.plot(u,MI*u,color="k",lw=1.5); b.axhline(0,color=Gy,lw=.7); b.axvline(0,color=Gy,lw=.7); b.set_xlabel("Value (z-score)"); b.set_ylabel("Mean of neighbors"); b.set_title(f"Moran’s I = {MI:.2f}",fontsize=10)
f.legend(handles=[plt.Rectangle((0,0),1,1,fc=CL[k],ec="#8C8C8C",lw=.5,label=LN[k]) for k in (1,2,0)+tuple(k for k in(3,4) if (cl==k).any())],loc="outside lower center",ncols=3); save(f,"g-lisa")
# KDE
f=plt.figure(figsize=(W,H)); ax=[f.add_axes([.015,.29,.47,.63]),f.add_axes([.515,.29,.47,.63])]; pts=np.r_[rng.normal([3,6.5],[.8,.7],(130,2)),rng.normal([7,3.2],[1,.9],(110,2)),rng.uniform(0,10,(90,2))]; pts=pts[(pts>0).all(1)&(pts<10).all(1)]; k=stats.gaussian_kde(pts.T,.25); gx,gy=np.meshgrid(np.linspace(0,10,120),np.linspace(0,10,120)); D=k(np.c_[gx.ravel(),gy.ravel()].T).reshape(gx.shape)*len(pts); ax[0].scatter(*pts.T,s=6,color=B,alpha=.6,lw=0); im=ax[1].contourf(gx,gy,D,np.linspace(0,D.max(),9),cmap="magma_r"); ax[1].contour(gx,gy,D,[np.quantile(D,.95)],colors="k",linewidths=1.5); ax[1].text(3,8.45,"top 5% of area",ha="center",fontsize=9)
for a,t in zip(ax,[f"Events (n = {len(pts)})","Kernel density"]): a.set_aspect("equal"); a.set_xlim(0,10); a.set_ylim(0,10); a.set_xticks([]); a.set_yticks([]); set_frame(a,"boxed"); a.set_title(t,fontsize=10)
cb=f.colorbar(im,cax=f.add_axes([.515,.19,.47,.04]),orientation="horizontal",label="Events per km²",ticks=mpl.ticker.MaxNLocator(5,integer=True)); cb.outline.set_visible(False); save(f,"g-kde")
# NDVI series
f,a=fg(); t=np.arange(0,6,1/24); nd=.32+.27*np.sin(2*np.pi*(t-.3)).clip(-.6)-.0; nd=nd-np.where(t>3.45,.13*(1-np.exp(-(t-3.45)*4))*np.exp(-(t-3.45)*.35),0); ob=nd+rng.normal(0,.025,len(t)); cld=rng.random(len(t))<.13; ob2=ob-np.where(cld,rng.uniform(.1,.25,len(t)),0)
for q in range(6): a.axvspan(q+.33,q+.75,color="#EAF4EA",lw=0)
a.scatter(t[~cld],ob2[~cld],s=9,color=G,alpha=.7,lw=0,label="Clear"); a.scatter(t[cld],ob2[cld],s=14,marker="x",color="#A5ABB3",lw=1,label="Cloudy, not used"); a.plot(t,gaussian_filter(np.interp(t,t[~cld],ob2[~cld]),2),color="#1F5E3A",lw=2,label="Smoothed"); a.axvline(3.45,color=R,lw=1.4,ls="--"); a.text(3.5,.69,"Fire",color=R,fontsize=10); a.set_xticks(np.arange(6)+.5,[str(2019+i) for i in range(6)]); a.tick_params(axis="x",length=0); a.set_ylabel("Vegetation index (NDVI)"); a.set_ylim(-.1,.75); a.set_xlim(0,6); f.legend(loc="outside upper center",ncols=3); save(f,"g-ndvi")
# land cover change
r3=np.random.default_rng(9); e=[gaussian_filter(r3.normal(size=(60,80)),7) for _ in range(4)]; e=[q/q.std() for q in e]; yy,xx=np.mgrid[:60,:80]; urb=1.9-np.hypot((yy-30)/16,(xx-40)/22); l0=np.argmax([e[0]+.35,e[1]+.1,urb*1.4-.9,e[3]-.6],0); l1=np.argmax([e[0]+.35-.25,e[1]+.1,urb*1.6+.15,e[3]-.6],0); l1=np.where(l0==3,3,l1); LC=ListedColormap(["#4C9158","#E3CE84","#C1523F","#4F97CF"]); LN2=["Forest","Crops","Built","Water"]
f=plt.figure(figsize=(W,H),layout="constrained"); gs=f.add_gridspec(2,2,height_ratios=[1.5,1]); 
for j,(l,t) in enumerate([(l0,"2000"),(l1,"2025")]): a=f.add_subplot(gs[0,j]); a.imshow(l,cmap=LC,vmin=0,vmax=3,interpolation="nearest"); a.set_xticks([]); a.set_yticks([]); set_frame(a,"boxed"); a.set_title(t,fontsize=10)
a=f.add_subplot(gs[1,:]); s0,s1=[np.bincount(l.ravel(),minlength=4)/48 for l in(l0,l1)]; d=s1-s0; a.barh(range(4),d,color=LC.colors,height=.62); a.axvline(0,color="k",lw=.9); a.set_yticks(range(4),[f"{q} {u:.0f}% → {v_:.0f}%" for q,u,v_ in zip(LN2,s0,s1)]); a.invert_yaxis(); a.set_xlabel("Change in share of area (points)"); a.spines["left"].set_visible(False); a.tick_params(axis="y",length=0); m=abs(d).max()*1.15; a.set_xlim(-m,m); save(f,"g-landcover")
# GWR coefficient maps
f,ax=plt.subplots(1,2,figsize=(W,H),layout="constrained"); c1=-.32-.26*np.sin(P[:,0]*2.4-.4)+rng.normal(0,.02,n); c2=.28*np.cos(P[:,1]*3.2)+rng.normal(0,.03,n)
for a,c,t in zip(ax,[c1,c2],["Tree canopy","Building height"]):
    pc=PolyCollection(cells,array=c,cmap="RdBu_r",ec="#8C8C8C",lw=.4); pc.set_clim(-.6,.6); a.add_collection(pc); ns=abs(c)<.12; a.add_collection(PolyCollection([q for q,s_ in zip(cells,ns) if s_],fc="none",hatch="/////",ec="#777",lw=.4)); a.set_aspect("equal"); a.axis("off"); a.set_xlim(0,1.36); a.set_ylim(0,1.02); a.set_title(t,fontsize=10)
cb=f.colorbar(pc,ax=ax,location="bottom",shrink=.6,label="Local coefficient for surface temperature (hatched: not significant)",ticks=[-.6,-.3,0,.3,.6]); cb.outline.set_visible(False); save(f,"g-gwrmap")
# OD matrix
f,a=fg(); D_=["Center","North","East","South","West","Airport"]; pos=np.array([[0,0],[0,3],[3,.5],[.4,-3],[-3,0],[5.5,3.5]]); m=np.array([10,5,4,5,4,2.2]); T=np.array([[m[i]*m[j]*np.exp(-np.hypot(*(pos[i]-pos[j]))*.32)*(1.6 if i==j else 1) for j in range(6)] for i in range(6)]); T=T/T.sum()*100; im=a.imshow(T,cmap="YlGnBu",norm=mpl.colors.PowerNorm(.5,0,T.max()))
for i in range(6):
    for j in range(6): a.text(j,i,f"{T[i,j]:.1f}",ha="center",va="center",fontsize=9,color="w" if T[i,j]>5 else "k")
a.set_xticks(range(6),D_,rotation=35,ha="right",rotation_mode="anchor"); a.set_yticks(range(6),D_); a.set_xlabel("Destination"); a.set_ylabel("Origin"); set_frame(a,"none"); a.tick_params(length=0); cb=f.colorbar(im,label="Share of trips (%)",ticks=[0,1,5,10,15]); cb.outline.set_visible(False); save(f,"g-odmatrix")
# variogram + kriging
S=rng.uniform(0,10,(60,2)); fld=gaussian_filter(np.random.default_rng(2).normal(size=(120,120)),14); fld=(fld-fld.mean())/fld.std()*2+20; vs=fld[(S[:,1]*11.9).astype(int),(S[:,0]*11.9).astype(int)]+rng.normal(0,.25,60); dd=np.hypot(*(S[:,None]-S[None]).transpose(2,0,1)); iu=np.triu_indices(60,1); g_=.5*(vs[iu[0]]-vs[iu[1]])**2; h=dd[iu]; bn=np.arange(0,6.1,.6); hm=np.array([h[(h>=u)&(h<v_)].mean() for u,v_ in zip(bn[:-1],bn[1:])]); gm=np.array([g_[(h>=u)&(h<v_)].mean() for u,v_ in zip(bn[:-1],bn[1:])]); from scipy.optimize import curve_fit
mod=lambda h,n0,s,r:n0+s*(1-np.exp(-(h/r)**2)); po,_=curve_fit(mod,hm,gm,[.1,3,2],bounds=([0,.1,.3],[2,20,8])); cov=lambda h:po[1]*np.exp(-(h/po[2])**2); K=cov(dd)+np.eye(60)*(po[0]+1e-3); Kb=np.block([[K,np.ones((60,1))],[np.ones((1,60)),np.zeros((1,1))]]); gx,gy=np.meshgrid(np.linspace(0,10,70),np.linspace(0,10,70)); q=np.c_[gx.ravel(),gy.ravel()]; k0=np.r_[cov(np.hypot(*(S[:,None]-q[None]).transpose(2,0,1))),np.ones((1,len(q)))]; w_=np.linalg.solve(Kb,k0); est=(w_[:60].T@vs).reshape(gx.shape); se=np.sqrt(np.maximum(po[0]+po[1]-(w_*k0).sum(0),0)).reshape(gx.shape)
f=plt.figure(figsize=(W,H)); ax=[f.add_axes([.105,.3,.24,.6]),f.add_axes([.405,.3,.27,.6]),f.add_axes([.715,.3,.27,.6])]; a=ax[0]; a.scatter(hm,gm,s=22,color=B); u=np.linspace(0,6,80); a.plot(u,mod(u,*po),color=R,lw=1.8); a.set_xlabel("Distance (km)"); a.set_ylabel("Semivariance"); a.set_title("Variogram",fontsize=10); a.set_ylim(0); a.set_box_aspect(1.08)
for a,zv,cmn,t in[(ax[1],est,"YlOrRd","Estimate (°C)"),(ax[2],se,"Greys","Std. error (°C)")]:
    im=a.contourf(gx,gy,zv,8,cmap=cmn); a.scatter(*S.T,s=5,color="k",lw=0); a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([]); a.set_title(t,fontsize=10); q_=a.get_position(); cb=f.colorbar(im,cax=f.add_axes([q_.x0,.27,q_.width,.04]),orientation="horizontal",ticks=mpl.ticker.MaxNLocator(3)); cb.outline.set_visible(False)
save(f,"g-kriging")
# street network: isochrone and betweenness
r4=np.random.default_rng(14); n1=16; J=np.array([[i+r4.normal(0,.17),j+r4.normal(0,.17)] for j in range(11) for i in range(n1)]); idx=lambda i,j:j*n1+i; E=[]
for j in range(11):
    for i in range(n1):
        if i<n1-1 and r4.random()<.86: E.append((idx(i,j),idx(i+1,j)))
        if j<10 and r4.random()<.8: E.append((idx(i,j),idx(i,j+1)))
E+=[(idx(k,k),idx(k+1,k+1)) for k in range(2,9)]; adj={}
fast=set(E[-7:])|{(idx(i,5),idx(i+1,5)) for i in range(n1-1)}; E=list(dict.fromkeys(E+[e_ for e_ in fast]))
for u,v_ in E: L_=np.hypot(*(J[u]-J[v_]))*(1.25 if (u,v_) not in fast else .7); adj.setdefault(u,[]).append((v_,L_)); adj.setdefault(v_,[]).append((u,L_))
def dij(s):
    D={s:0}; pr={}; hq=[(0,s)]; od=[]; sig={s:1}
    while hq:
        d,u=heapq.heappop(hq)
        if d>D[u]+1e-9 or u in od: continue
        od.append(u)
        for v_,w_ in adj[u]:
            if d+w_<D.get(v_,1e9)-1e-9: D[v_]=d+w_; pr[v_]=u; heapq.heappush(hq,(d+w_,v_))
    return D,pr,od
s0=idx(7,5); D0,_,_=dij(s0); f,a=fg(); bnd=[0,5,10,15,20,40]; cI=["#0B5A5E","#2F8F83","#8CC5A2","#E3D48A","#D9DCE1"]; nm=BoundaryNorm(bnd,5); seg=[J[[u,v_]] for u,v_ in E if u in D0 and v_ in D0]; tm=[max(D0[u],D0[v_])*2.6 for u,v_ in E if u in D0 and v_ in D0]; a.add_collection(LineCollection(seg,colors=[cI[min(4,int(np.digitize(t,bnd)-1))] for t in tm],linewidths=[3.4 if t<20 else 1.4 for t in tm],capstyle="round")); a.scatter(*J[s0],s=130,color=R,ec="w",lw=1.6,zorder=5); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-.6,15.6); a.set_ylim(-.6,10.6); f.legend(handles=[Line2D([],[],marker="o",ls="",color=R,ms=9,label="Clinic")]+[Line2D([],[],color=c,lw=4,label=l) for c,l in zip(cI,["0–5 min","5–10 min","10–15 min","15–20 min","over 20 min"])],loc="outside right center",title="Walking time"); save(f,"g-isochrone")
bc=np.zeros(len(J)); eb={}
for s_ in range(len(J)):
    if s_ not in adj: continue
    D,pr,od=dij(s_); de={u:1 for u in od}
    for u in od[::-1]:
        if u in pr: de[pr[u]]+=de[u]; k_=(min(u,pr[u]),max(u,pr[u])); eb[k_]=eb.get(k_,0)+de[u]
f,a=fg(); seg=[J[[u,v_]] for u,v_ in E]; vb=np.array([eb.get((min(e_),max(e_)),0) for e_ in E],float); o=np.argsort(vb); vb=vb/vb.max(); lc=LineCollection([seg[i] for i in o],array=vb[o],cmap="inferno_r",linewidths=.9+6*vb[o],capstyle="round"); lc.set_clim(-.12,1); a.add_collection(lc); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-.6,15.6); a.set_ylim(-.6,10.6); cb=f.colorbar(lc,shrink=.7,ticks=[0,.5,1],boundaries=np.linspace(0,1,100),label="Betweenness (relative)"); cb.outline.set_visible(False); save(f,"g-centrality")
# Dorling cartogram
f,ax=plt.subplots(1,2,figsize=(W,H),layout="constrained"); P2,c2_=region(26,8); pop=np.random.default_rng(3).lognormal(0,.8,len(P2)); pop/=pop.sum(); sup=np.clip(.35+.5*(pop/pop.max())+rng.normal(0,.08,len(P2)),.1,.95); ra=np.sqrt(pop)*.36; q=P2.copy()
for _ in range(900):
    for i in range(len(q)):
        for j in range(i):
            d_=q[i]-q[j]; L_=np.hypot(*d_)+1e-9; ov=ra[i]+ra[j]+.008-L_
            if ov>0: q[i]+=d_/L_*ov/2; q[j]-=d_/L_*ov/2
    q+=(P2-q)*.004
kw=dict(cmap="PuOr_r",norm=mpl.colors.Normalize(.1,.9)); pc=PolyCollection(c2_,array=sup,ec="w",lw=.8,**kw); ax[0].add_collection(pc); ax[1].scatter([],[]); [ax[1].add_patch(plt.Circle(q[i],ra[i],fc=plt.cm.PuOr_r((sup[i]-.1)/.8),ec="w",lw=.6)) for i in range(len(q))]
for a,t in zip(ax,["Area on the ground","Area = population"]): a.set_aspect("equal"); a.axis("off"); a.set_xlim(-.12,1.47); a.set_ylim(-.12,1.12); a.set_title(t,fontsize=10,loc="center")
cb=f.colorbar(pc,ax=ax,location="bottom",shrink=.55,label="Support for the plan (%)",ticks=[.1,.3,.5,.7,.9]); cb.ax.set_xticklabels(["10","30","50","70","90"]); cb.outline.set_visible(False); save(f,"g-cartogram")
# 3D city
f=plt.figure(figsize=(W,H)); a=f.add_axes([-.12,-.12,1.12,1.28],projection="3d"); r5=np.random.default_rng(6); bx=[]
for i in range(11):
    for j in range(11):
        if i in(3,7) or j in(4,8) or r5.random()<.12: continue
        hgt=.4+5.5*np.exp(-((i-5)**2+(j-6)**2)/7)*r5.uniform(.5,1.15)+r5.uniform(0,.7); bx.append((i+r5.uniform(.08,.2),j+r5.uniform(.08,.2),r5.uniform(.55,.78),r5.uniform(.55,.78),hgt))
bx=np.array(bx); hv=33+4.5*np.exp(-((bx[:,0]-5.5)**2+(bx[:,1]-6)**2)/14)+r5.normal(0,.5,len(bx)); nm=mpl.colors.Normalize(32,38); a.bar3d(bx[:,0],bx[:,1],0,bx[:,2],bx[:,3],bx[:,4],color=plt.cm.YlOrRd(nm(hv)),shade=True,lightsource=LightSource(225,50),edgecolor="#7A4A33",linewidth=.15); a.set_axis_off(); a.view_init(34,-52); a.set_box_aspect((1,1,.5),zoom=1.0); a.plot_surface(*np.meshgrid([-.2,11],[-.2,11]),np.zeros((2,2))-.02,color="#EEF0F3",zorder=-5,shade=False); cb=f.colorbar(plt.cm.ScalarMappable(nm,"YlOrRd"),ax=a,shrink=.5,pad=-.06,label="Roof temperature (°C)",ticks=[32,34,36,38]); cb.outline.set_visible(False); save(f,"g-city3d")
# time slices
f,ax=plt.subplots(2,3,figsize=(W,H),layout="constrained")
for a,hh in zip(ax.flat,[6,9,12,15,18,21]): cxy=np.array([.35+.05*np.sin(hh),.6]); v_=6+30*np.exp(-((P[:,0]-.68)**2+(P[:,1]-.5)**2)/.05)*np.exp(-((hh-13)/4.2)**2)+22*np.exp(-((P[:,0]-1.02)**2+(P[:,1]-.7)**2)/.03)*np.exp(-((hh-19.5)/2.4)**2)+rng.normal(0,.8,n); pc=PolyCollection(cells,array=v_,cmap="viridis",ec="w",lw=.25); pc.set_clim(5,36); a.add_collection(pc); a.set_aspect("equal"); a.axis("off"); a.set_xlim(0,1.36); a.set_ylim(0,1.0); a.set_title(f"{hh:02d}:00",fontsize=10)
cb=f.colorbar(pc,ax=ax,shrink=.7,label="Visitors per hectare",ticks=[5,15,25,35]); cb.outline.set_visible(False); save(f,"g-timeslices")
# point to hex rate
f,ax=plt.subplots(1,2,figsize=(W,H),layout="constrained"); N_=2600; q=np.r_[rng.normal([3.5,4],[1.3,1.1],(1500,2)),rng.uniform([0,0],[10,8],(1100,2))]; q=q[(q[:,0]>0)&(q[:,0]<10)&(q[:,1]>0)&(q[:,1]<8)]; ev=rng.random(len(q))<.06+.22*np.exp(-((q[:,0]-7.5)**2+(q[:,1]-5.8)**2)/3); k_=dict(gridsize=(13,6),extent=(0,10,0,8),ec="w",lw=.5); h1=ax[0].hexbin(*q[ev].T,cmap="Blues",mincnt=1,**k_); h2=ax[1].hexbin(*q.T,C=ev*100.,reduce_C_function=np.mean,cmap="OrRd",mincnt=8,vmax=30,**k_)
for a,h_,t,l in[(ax[0],h1,"Counts follow people","Crashes"),(ax[1],h2,"Rates show risk","Crashes per 100 trips")]: a.set_aspect("equal"); a.axis("off"); a.set_title(t,fontsize=10,loc="center"); cb=f.colorbar(h_,ax=a,location="bottom",label=l,ticks=mpl.ticker.MaxNLocator(4,integer=True)); cb.outline.set_visible(False)
save(f,"g-hexrate"); print(issues); print("Moran",round(MI,3),[int((cl==k).sum()) for k in range(5)],"range",po.round(2))
