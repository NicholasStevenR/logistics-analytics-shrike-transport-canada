import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED=1803
OUT=os.path.join(os.path.dirname(__file__),"chart_p2.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"

rng=np.random.default_rng(SEED)
print(f"Chart script SEED={SEED}, OUT={OUT}")

months=np.arange(1,25); bc=97.5; be=3.8
compliance=(bc+rng.normal(0,0.9,24)).clip(90,100)
exceptions=(be+rng.normal(0,0.7,24)).clip(0.5)
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150,sharex=True)
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months,compliance,color=TEAL,linewidth=2,marker="o",markersize=3)
ax1.axhline(bc,color=RED,linestyle="--",linewidth=1.2,label=f"Base Compliance {bc}%")
ax1.set_ylabel("Compliance Rate (%)",color=SLATE); ax1.legend(fontsize=8); ax1.set_ylim(85,101)
ax1.set_title("Shrike Transport -- Trade Compliance & Documentation",color=NAVY,fontweight="bold",fontsize=10)
ax2.plot(months,exceptions,color=AMBER,linewidth=2,marker="s",markersize=3)
ax2.axhline(be,color=RED,linestyle="--",linewidth=1.2,label=f"Base Exceptions {be}%")
ax2.set_ylabel("Exception Rate (%)",color=SLATE); ax2.set_xlabel("Month",color=SLATE)
ax2.legend(fontsize=8)
plt.tight_layout(); plt.savefig(OUT,dpi=150,bbox_inches="tight"); plt.close(); print("Saved:",OUT)
