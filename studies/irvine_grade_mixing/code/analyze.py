"""Irvine school-level grade mixing pilot. Run python analyze.py /path/to/Irvine output_dir."""
import sys, re, subprocess, hashlib
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

root=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(exist_ok=True,parents=True)
days=range(3,8)
def pdf(p): return subprocess.check_output(['pdftotext','-layout',str(p),'-'],text=True)
names={'Beacon Park School':'Beacon Park K-8','Cadence Park School':'Cadence Park K - 8','Solis Park K-8 School':'Solis Park K - 8','Vista Verde School':'Vista Verde K-8'}
grade_map={'PK':'PK','Kindergarten':'K','1st':'G1'}
mealre=re.compile(r'(.+?)\s{2,}(Breakfast|Lunch)\s{2,}(\S+)\s{2,}(Breakfast|Lunch) Meal(.*?)(?=\s{2,})\s{2,}([\d,]+)\s{2,}(\d+/\d+/\d+)')
attre=re.compile(r'^(.*?)\s+((?:\d+\.\d+\s+){4}\d+\.\d+)\s*$')
a=[]; m=[]; audit=[]
for grade,pdfgrade in [('K','K'),('PK','PK'),('G1','1st')]:
 p=root/f'RR {pdfgrade} Attendance 11.3.25 to 11.7.25.pdf'
 for line in pdf(p).splitlines():
  r=attre.fullmatch(line)
  if r and r[1] and r[1][0].isalpha():
   for day,n in zip(days,r[2].split()): a.append((r[1],grade,day,int(float(n))))
 expected={'K':(30,8703),'PK':(28,5401),'G1':(30,None)}[grade]
 got=[x for x in a if x[1]==grade]
 print(grade,len(got),sum(x[3] for x in got),expected)
 assert len(got)==expected[0]*5 and (expected[1] is None or sum(x[3] for x in got)==expected[1])
for day in days:
 p=root/f'Meals Served 2025.11.{day:02}.pdf'
 amounts=[]; totals=[]
 for line in pdf(p).splitlines():
  line=line.strip()
  if not line or line.startswith('Serving Building'): continue
  if re.fullmatch('[\\d,]+',line):
   totals.append(int(line.replace(',',''))); continue
  r=mealre.fullmatch(line)
  assert r, line
  site,session,grade,item,suffix,quantity,date=r.groups()
  assert session==item and date==f'11/{day}/2025'
  q=int(quantity.replace(',','')); amounts.append(q)
  if grade in grade_map:
   assert not suffix, line
   school=names.get(site.replace('‐','-'),site)
   m.append((school,grade_map[grade],day,session,q))
 assert totals==[sum(amounts)], (p.name,totals,sum(amounts))
 audit.append((p.name,len(amounts),totals[0],sum(amounts)))
pd.DataFrame(audit,columns=['file','rows','printed_total','parsed_total']).to_csv(out/'daily_report_audit.csv',index=False)
att=pd.DataFrame(a,columns=['school','grade','day','attendance'])
meal=pd.DataFrame(m,columns=['school','grade','day','session','quantity'])
assert not att.duplicated(['school','grade','day']).any()
assert not meal.duplicated(['school','grade','day','session']).any()
assert (meal.merge(att,how='left',on=['school','grade','day']).attendance.notna()).all()
assert set(att.school)-set(meal.school)=={'IUSD Virtual Academy Elementary'}
att=att[att.school!='IUSD Virtual Academy Elementary']
daily=att.merge(meal[meal.session=='Lunch'].drop(columns='session'),how='left',on=['school','grade','day'])
daily['reported']=daily.quantity.notna()
daily['quantity_if_omissions_zero']=daily.quantity.fillna(0)
daily.to_csv(out/'daily_grade_lunch.csv',index=False)
g=daily.groupby(['school','grade']).agg(student_days=('attendance','sum'),lunches=('quantity_if_omissions_zero','sum'),reported_days=('reported','sum')).unstack('grade')
g.columns=[f'{b}_{a}' for a,b in g.columns]; g=g.fillna(0)
for grade in ['PK','K','G1']:
 g[grade+'_ADA']=g[grade+'_student_days']/5
 g[grade+'_daily_lunches']=g[grade+'_lunches']/5
g['PK_K_ADA']=g.PK_ADA+g.K_ADA
g['PK_K_daily_lunches']=g.PK_daily_lunches+g.K_daily_lunches
g['total_ADA']=g.PK_K_ADA+g.G1_ADA
g['total_daily_lunches']=g.PK_K_daily_lunches+g.G1_daily_lunches
g['G1_share']=g.G1_ADA/g.total_ADA
g['lunches_per_attendance_day']=g.total_daily_lunches/g.total_ADA
g['actual_PK_K_rate']=g.PK_K_daily_lunches/g.PK_K_ADA
g['actual_G1_rate']=g.G1_daily_lunches/g.G1_ADA
g['K_G1_ADA']=g.K_ADA+g.G1_ADA
g['K_G1_lunches']=g.K_daily_lunches+g.G1_daily_lunches
g['K_G1_share']=g.G1_ADA/g.K_G1_ADA
g['K_G1_rate']=g.K_G1_lunches/g.K_G1_ADA
g.to_csv(out/'school_pilot.csv')
def ols(x,y):
 x=np.asarray(x);y=np.asarray(y);n,k=x.shape
 xx=np.linalg.inv(x.T@x); b=xx@x.T@y; r=y-x@b; h=np.einsum('ij,ij->i',x@xx,x)
 classic=xx*(r@r/(n-k)); robust=xx@((x.T*((r/(1-h))**2))@x)@xx
 return b,robust,classic,n-k,1-r@r/((y-y.mean())@(y-y.mean())),h
def coef(label,fit,c,model):
 b,v,vc,df,r2,h=fit
 est=c@b; se=(c@v@c)**.5; sec=(c@vc@c)**.5; t=stats.t.ppf(.975,df)
 return dict(model=model,term=label,n=int(df+len(b)),estimate=est,HC3_SE=se,HC3_CI_low=est-t*se,HC3_CI_high=est+t*se,HC3_p=2*stats.t.sf(abs(est/se),df),conventional_SE=sec,conventional_p=2*stats.t.sf(abs(est/sec),df),R2=r2)
def model(sub,spec,x1='PK_K_ADA',y='total_daily_lunches',sx='G1_share',sy='lunches_per_attendance_day'):
 f=ols(np.c_[np.ones(len(sub)),sub[x1],sub.G1_ADA],sub[y])
 s=ols(np.c_[np.ones(len(sub)),sub[sx]],sub[sy])
 rows=[coef(l,f,np.array(c),spec+' / daily lunches') for l,c in [('intercept',[1,0,0]),(x1,[0,1,0]),('G1_ADA',[0,0,1]),('G1 minus younger',[0,-1,1])]]
 rows.extend([coef('G1 share slope',s,np.array([0,1]),spec+' / ratio scatter')])
 return rows,f,s
rows,full,scatter=model(g,'All 29 in-person schools')
strict=g[(g.PK_ADA==0)|(g.PK_reported_days==5)]
rows+=model(strict,'Complete PK lunch rows (or no PK attendance)')[0]
rows+=model(g[g.PK_reported_days==5],'Complete PK lunch rows only')[0]
rows+=model(g,'K and 1st only','K_ADA','K_G1_lunches','K_G1_share','K_G1_rate')[0]
pd.DataFrame(rows).to_csv(out/'regressions.csv',index=False)
loo=[]
for name in g.index:
 rr=model(g.drop(name),'leave one site out')[0]
 loo.append([name,rr[3]['estimate'],rr[3]['HC3_p'],rr[4]['estimate'],rr[4]['HC3_p']])
pd.DataFrame(loo,columns=['omitted_school','G1_minus_younger','contrast_p','scatter_slope','slope_p']).to_csv(out/'leave_one_out.csv',index=False)
validation=[]
for label,gs in [('PK',['PK']),('K',['K']),('G1',['G1']),('PK+K',['PK','K'])]:
 d=daily[daily.grade.isin(gs)]
 validation.append([label,d.attendance.sum(),d.quantity_if_omissions_zero.sum(),d.quantity_if_omissions_zero.sum()/d.attendance.sum(),(~d.reported).sum(),d.quantity.sum()/d.loc[d.reported,'attendance'].sum()])
pd.DataFrame(validation,columns=['grades','student_days','recorded_lunches','rate_if_omissions_zero','missing_lunch_rows','rate_on_reported_rows']).to_csv(out/'observed_grade_rates.csv',index=False)
fig,ax=plt.subplots(figsize=(8,5.5))
ax.scatter(g.G1_share,g.lunches_per_attendance_day,color='#1b6477',s=43,alpha=.85)
xx=np.linspace(g.G1_share.min(),g.G1_share.max(),150); X=np.c_[np.ones(len(xx)),xx]; b,v,vc,df,r2,h=scatter
yy=X@b; conf=stats.t.ppf(.975,df)*np.sqrt(np.einsum('ij,ij->i',X@v,X))
ax.plot(xx,yy,color='#a95020',label='School-level OLS fit');ax.fill_between(xx,yy-conf,yy+conf,color='#a95020',alpha=.16,label='95% HC3 confidence band')
ax.xaxis.set_major_formatter(PercentFormatter(1));ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.set_xlabel('First grade share of PK + K + first-grade attendance')
ax.set_ylabel('Recorded lunches per attended student-day')
ax.set_title('Irvine grade-mixing pilot | Nov. 3–7, 2025',loc='left',fontweight='bold')
ax.text(0,-.24,'29 in-person schools; PK is the district report label.\nMissing PK lunch rows treated as zero recorded lunches in this specification.',transform=ax.transAxes,fontsize=9)
ax.spines[['right','top']].set_visible(False);ax.grid(axis='y',alpha=.2);ax.legend(frameon=False,loc='best');fig.subplots_adjust(bottom=.25)
fig.savefig(out/'irvine_scatter.png',dpi=180,bbox_inches='tight');plt.close(fig)
with (out/'source_checksums.sha256').open('w') as f:
 for p in sorted(root.glob('*.pdf')):f.write(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n')
print(pd.DataFrame(rows).to_string(index=False))
print(pd.DataFrame(validation).to_string(index=False))
print('PK missing by school:',g[g.PK_reported_days<5][['PK_ADA','PK_reported_days','K_reported_days','G1_reported_days']])
print('corr',g.PK_K_ADA.corr(g.G1_ADA),'x range',g.G1_share.min(),g.G1_share.max())
print('leave-one-out ranges',pd.DataFrame(loo).describe())
