"""Previsioni nominali per tutte le selezioni, senza carico sulla sonda."""
from calcolo_pohl import solve,mu,coil,mutual,kit,np
import csv
data=solve(ns=2)
a,z=coil(100,data['field'],.00087)
b,t=coil(30,np.array([.0101175,.0103525]),.000235)
M=mutual(a[:,None],b[None,:],z[:,None]-t[None,:]).sum(1).reshape(7,100).sum(1)
assert abs(sum(M)-data['M'])<1e-12
R=(data['lens']+.60)*data['R']/data['wire']
amp=.5
with (kit/'127-configurazioni.csv').open('w',encoding='utf-8',newline='') as fp:
    writer=csv.writer(fp,lineterminator='\n')
    writer.writerow(['Gusci attivi','Spire','R20_ohm','I_A','H_A_m','B_mT','P_W','Impulso_60spire_uVs'])
    for mask in sorted(range(1,128),key=lambda n:(n.bit_count(),n)):
        idx=[i for i in range(7) if mask & (1<<i)]
        h=amp*data['sections'][idx].sum()
        r=R[idx].sum()
        writer.writerow([' + '.join('G'+str(i+1) for i in idx),100*len(idx),round(r,4),amp,round(h,2),round(mu*1000*h,5),round(r*amp**2,4),round(amp*1e6*M[idx].sum(),3)])
