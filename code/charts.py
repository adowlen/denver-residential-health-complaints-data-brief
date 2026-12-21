import json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
PKG=pathlib.Path(__file__).resolve().parent.parent
S=json.loads((PKG/"stats.json").read_text())
plt.rcParams.update({"font.size":9,"axes.edgecolor":"#444444"})
# outcome chart
labels=["Founded","Unsubstantiated","Unfounded","Other outcomes*","No outcome recorded"]
vals=[2723,2979,29,24,2232]
cols=["#B7791F","#2A7F7F","#888888","#BBBBBB","#DDDDDD"]
fig,ax=plt.subplots(figsize=(7.2,3.6))
ax.barh(labels[::-1], vals[::-1], color=cols[::-1])
for i,v in enumerate(vals[::-1]): ax.text(v+60,i,str(v),va="center")
ax.set_xlabel("Complaints (of 7,987 total, opened 2022-05-13 to 2026-12-18)")
ax.set_title("Residential health complaints by recorded outcome")
fig.text(0.01,0.01,"*Other outcomes: Probable 9, Unenforcable 9, Suspected 4, Other 2. Blank outcome excluded from outcome shares.",fontsize=7)
plt.tight_layout(rect=[0,0.06,1,1]); plt.savefig(PKG/"charts/chart_outcomes.png",dpi=200); plt.close()
# district founded share
d=S["by_district"]
fig,ax=plt.subplots(figsize=(7.2,3.8))
ax.barh([f"District {x['district']} (n={x['with_outcome']})" for x in d], [x["founded_share_with_outcome_pct"] for x in d], color="#2A7F7F")
for i,x in enumerate(d): ax.text(x["founded_share_with_outcome_pct"]+1,i,f"{x['founded_share_with_outcome_pct']}%",va="center")
ax.set_xlim(0,62); ax.set_xlabel("Founded share of complaints with a recorded outcome (%)")
ax.set_title("Founded share by council district (outcome-recorded complaints only)")
plt.tight_layout(); plt.savefig(PKG/"charts/chart_district_founded.png",dpi=200); plt.close()
print("charts ok")
