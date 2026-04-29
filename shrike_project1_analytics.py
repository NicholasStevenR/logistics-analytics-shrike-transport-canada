import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED=1802
OUT=os.path.join(os.path.dirname(__file__),"chart_p1.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"

rng=np.random.default_rng(SEED)
print(f"Chart script SEED={SEED}, OUT={OUT}")

months=np.arange(1,25); ct=1950; btt=24.0
seasonal=120*np.sin(2*np.pi*(months-1)/12)
cost=(ct+seasonal+rng.normal(0,80,24)).clip(1200)
tt=(btt+2.5*np.sin(2*np.pi*(months-4)/12)+rng.normal(0,1.2,24)).clip(8)
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150,sharex=True)
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months,cost,color=TEAL,linewidth=2,marker="o",markersize=3)
ax1.axhline(ct,color=RED,linestyle="--",linewidth=1.2,label=f"Contract ${ct:,}/TEU")
ax1.set_ylabel("Freight Cost (CAD/TEU)",color=SLATE); ax1.legend(fontsize=8)
ax1.set_title("Shrike Transport -- Freight Cost & Transit Time",color=NAVY,fontweight="bold",fontsize=10)
ax2.plot(months,tt,color=AMBER,linewidth=2,marker="s",markersize=3)
ax2.set_ylabel("Transit Time (days)",color=SLATE); ax2.set_xlabel("Month",color=SLATE)
ax2.axhline(btt,color=RED,linestyle="--",linewidth=1.2,label=f"Base TT {btt}d")
ax2.legend(fontsize=8)
plt.tight_layout(); plt.savefig(OUT,dpi=150,bbox_inches="tight"); plt.close(); print("Saved:",OUT)
