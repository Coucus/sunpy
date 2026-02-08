import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import pearsonr
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("plasma",15)
tmap=mpl.cm.get_cmap("terrain",10)
# 读取Excel文件

df1 = pd.read_excel('/Users/duan/Desktop/Finalfig/SolarErupDB_Kazachenko2023_V2_back.xlsx')

# 定义速度的范围和标签
bins = [0,359,float('inf')]
labels = [1,2]

# 使用 pd.cut() 进行分类
width = df1['width(deg)']





Unsigned = df1['Unsigned AR flux [Mx]']
flux = df1['Flare peak X-ray flux[W/m^2]']
cmespeed = df1['Vcme(km/s)']
E_total = df1['E_TOTAL[erg cm^-1] ']
sep = df1['SEP']
area_hed = df1['AREA_HED[CM^2]']
area_hed = pd.to_numeric(area_hed, errors='coerce')
flux_hed = df1['Flux_HED [Mx]']
flux_hed = pd.to_numeric(flux_hed, errors='coerce')
shear = df1['SHEAR[DEG]']
uj_mean = df1['UJ_MEAN[mA m^-2]']
j_t = df1['J_TOTAL[A]']
uhc_mean = df1['UHC_MEAN[G^2 m^-1]']
hc_total = df1['HC_TOTAL[G^2 m^-1]']
gbh_mean = df1['GBH_MEAN[G m^-1]']
alp = df1['ALP_MEAN [Mm^-1]']
nl=df1['LPIL [Mm]']

mask_pho =  ~np.isnan(E_total)
mask_cme =  ~np.isnan(cmespeed)
mask_2016= df1['GOES Peak X-ray flux [W/m^2]']!=0
mask_sep = sep !=1
mask_sep1 = sep == 1

widthtype = pd.cut(width[mask_cme], bins=bins, labels=labels, right=False)



fig8 = plt.figure(figsize=(18,18))
g1= fig8.add_subplot(5,3,1)
g2= fig8.add_subplot(5,3,2)
g3= fig8.add_subplot(5,3,3)
g4= fig8.add_subplot(5,3,4)
g5= fig8.add_subplot(5,3,5)
g6= fig8.add_subplot(5,3,6)
g7= fig8.add_subplot(5,3,7)
g8= fig8.add_subplot(5,3,8)
g9= fig8.add_subplot(5,3,9)
g10= fig8.add_subplot(5,3,10)
g11= fig8.add_subplot(5,3,11)
g12= fig8.add_subplot(5,3,12)
g13= fig8.add_subplot(5,3,13)
g14= fig8.add_subplot(5,3,14)
g15= fig8.add_subplot(5,3,15)


fig7 = plt.figure(figsize=(18,18))
a1= fig7.add_subplot(5,3,1)
a2= fig7.add_subplot(5,3,2)
a3= fig7.add_subplot(5,3,3)
a4= fig7.add_subplot(5,3,4)
a5= fig7.add_subplot(5,3,5)
a6= fig7.add_subplot(5,3,6)
a7= fig7.add_subplot(5,3,7)
a8= fig7.add_subplot(5,3,8)
a9= fig7.add_subplot(5,3,9)
a10= fig7.add_subplot(5,3,10)
a11= fig7.add_subplot(5,3,11)
a12= fig7.add_subplot(5,3,12)
a13= fig7.add_subplot(5,3,13)
a14= fig7.add_subplot(5,3,14)
a15= fig7.add_subplot(5,3,15)



fig6= plt.figure(figsize=(18,18))
b1= fig6.add_subplot(5,3,1)
b2= fig6.add_subplot(5,3,2)
b3= fig6.add_subplot(5,3,3)
b4= fig6.add_subplot(5,3,4)
b5= fig6.add_subplot(5,3,5)
b6= fig6.add_subplot(5,3,6)
b7= fig6.add_subplot(5,3,7)
b8= fig6.add_subplot(5,3,8)
b9= fig6.add_subplot(5,3,9)
b10 = fig6.add_subplot(5,3,10)
b11 = fig6.add_subplot(5,3,11)
b12 = fig6.add_subplot(5,3,12)
b13 = fig6.add_subplot(5,3,13)
b14 = fig6.add_subplot(5,3,14)
b15 = fig6.add_subplot(5,3,15)


for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       num_bins = 10
       bin_width = (np.log10(E_total[mask_pho&mask_cme].max()) - np.log10(E_total[mask_pho&mask_cme].min())) / num_bins
       bins = np.arange(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(E_total[mask_pho&mask_cme&mask]), bins=bins)
       a1.bar(bin_edges[:-1], hist/80, width=bin_width, align='edge', color=cmap(5), alpha=0.4, label='None halo N=80')
       a1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho&mask_cme&mask].mean()), np.linspace(0, 100), color=cmap(5),
                linestyle='--',label='Mean value={:.2g}'.format(E_total[mask_pho&mask_cme&mask].mean()))
       a1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(5),alpha=0.5,
               linestyle='-', label='Median value={:.2g}'.format(E_total[mask_pho & mask_cme & mask].median()))

       bin_width = (np.log10(j_t[mask_pho].max()) - np.log10(j_t[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(j_t[mask_pho&mask_cme].min()), np.log10(j_t[mask_pho&mask_sep&mask_cme].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(j_t[mask_pho&mask&mask_cme]), bins=bins)
       a2.bar(bin_edges[:-1], hist/80, width=bin_width, align='edge',color=cmap(5),alpha=0.4)
       a2.plot(np.linspace(0,100)*0+np.log10(j_t[mask_pho&mask_cme&mask].mean()),np.linspace(0,100),color=cmap(5),linestyle='--',
               label='Mean value={:.2f}'.format(j_t[mask_pho&mask_cme&mask].mean()))
       a2.plot(np.linspace(0,100)*0+np.log10(j_t[mask_pho&mask_cme&mask].median()),np.linspace(0,100),color=cmap(5),linestyle='--',
               label='Median value={:.2f}'.format(j_t[mask_pho&mask_cme&mask].median()))
       bin_width = (np.log10(flux_hed[mask_pho].max()) - np.log10(flux_hed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(flux_hed[mask_pho &mask_cme].min()), np.log10(flux_hed[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho &mask_cme&mask]), bins=bins)
       a3.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho &mask_cme&mask].mean()), np.linspace(0, 100), color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(area_hed[mask_pho &mask_cme&mask].mean()))
       a3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho &mask_cme&mask].median()), np.linspace(0, 100), color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(flux_hed[mask_pho &mask_cme&mask].median()))
       bin_width = (np.log10(area_hed[mask_pho ].max()) - np.log10(area_hed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(area_hed[mask_pho &mask_cme].min()),
                        np.log10(area_hed[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(area_hed[mask_pho & mask_sep&mask_cme]), bins=bins)
       a4.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho &mask_cme&mask].mean()), np.linspace(0, 100), color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(area_hed[mask_pho &mask_cme&mask].mean()))
       a4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho &mask_cme&mask].median()), np.linspace(0, 100), color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho &mask_cme&mask].median()))
       bin_width = (0.2) / num_bins
       bins = np.arange(0,
                       0.2 + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(abs(alp[mask_pho &mask_cme&mask]), bins=bins)
       a5.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho &mask_cme&mask]).mean(), np.linspace(0, 100), color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(abs(alp[mask_pho &mask_cme&mask]).mean()))
       a5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_cme & mask]).median(), np.linspace(0, 100),
               color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Media  value={:.2f}'.format(abs(alp[mask_pho & mask_cme & mask]).median()))

       bin_width = (nl[mask_pho ].max() - nl[mask_pho ].min()) / num_bins
       bins = np.arange(nl[mask_pho & mask_sep].min(),
                        nl[mask_pho & mask_sep].max() + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(nl[mask_pho &mask_cme&mask], bins=bins)
       a6.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a6.plot(np.linspace(0, 100) * 0 + nl[mask_pho &mask_cme&mask].mean(), np.linspace(0, 100), color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(nl[mask_pho &mask_cme&mask].mean()))
       a6.plot(np.linspace(0, 100) * 0 + nl[mask_pho &mask_cme&mask].median(), np.linspace(0, 100), color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(nl[mask_pho &mask_cme&mask].median()))
       bin_width = (np.log10(cmespeed[mask_pho ].max()) - np.log10(cmespeed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(cmespeed[mask_pho &mask_cme].min()),
                        np.log10(cmespeed[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(cmespeed[mask_pho &mask_cme&mask]), bins=bins)
       a7.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho &mask_cme&mask].mean()), np.linspace(0, 100), color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(cmespeed[mask_pho &mask_cme&mask].mean()))
       a7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho &mask_cme&mask].median()), np.linspace(0, 100), color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(cmespeed[mask_pho &mask_cme&mask].median()))
       bin_width = (np.log10(flux[mask_pho ].max()) - np.log10(flux[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(flux[mask_pho &mask_cme].min()),
                        np.log10(flux[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(flux[mask_pho &mask_cme&mask]), bins=bins)
       a8.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho &mask_cme&mask].mean()), np.linspace(0, 100), color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(flux[mask_pho &mask_cme&mask].mean()))
       a8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Median value={:.2f}'.format(flux[mask_pho & mask_cme & mask].median()))
       bin_width = (np.log10(Unsigned[mask_pho].max()) - np.log10(Unsigned[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(Unsigned[mask_pho & mask_cme].min()),
                        np.log10(Unsigned[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask]), bins=bins)
       a9.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(Unsigned[mask_pho & mask_cme & mask].mean()))
       a9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(Unsigned[mask_pho & mask_cme & mask].median()))
       ratio = abs(alp[mask_pho &mask_cme])/Unsigned[mask_pho & mask_cme]
       bin_width = (np.log10(ratio[mask].max()) - np.log10(ratio[mask].min())) / num_bins
       bins = np.arange(np.log10(ratio.min()),
                        np.log10(ratio.max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(ratio[mask_pho & mask_cme & mask]), bins=bins)
       a10.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(ratio[mask_pho & mask_cme & mask].mean()))
       a10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(ratio[mask_pho & mask_cme & mask].median()))
       bin_width = (shear[mask_pho].max() - shear[mask_pho].min()) / num_bins
       bins = np.arange(shear[mask_pho & mask_cme].min(),
                        shear[mask_pho & mask_cme].max() + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(shear[mask_pho & mask_cme & mask], bins=bins)
       a11.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme & mask].mean(), np.linspace(0, 100),
               color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(shear[mask_pho & mask_cme & mask].mean()))
       a11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme & mask].median(), np.linspace(0, 100),
               color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(shear[mask_pho & mask_cme & mask].median()))
       bin_width = (np.log10(uj_mean[mask_pho].max()) - np.log10(uj_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(uj_mean[mask_pho & mask_cme].min()),
                        np.log10(uj_mean[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(uj_mean[mask_pho & mask_cme & mask]), bins=bins)
       a12.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask].mean()))
       a12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask].median()))
       bin_width = (np.log10(uhc_mean[mask_pho].max()) - np.log10(uhc_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(uhc_mean[mask_pho & mask_cme].min()),
                        np.log10(uhc_mean[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(uhc_mean[mask_pho & mask_cme & mask]), bins=bins)
       a13.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask].mean()))
       a13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask].median()))
       bin_width = (np.log10(hc_total[mask_pho].max()) - np.log10(hc_total[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(hc_total[mask_pho & mask_cme].min()),
                        np.log10(hc_total[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(hc_total[mask_pho & mask_cme & mask]), bins=bins)
       a14.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask].mean()))
       a14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask].median()))
       bin_width = (np.log10(gbh_mean[mask_pho].max()) - np.log10(gbh_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(gbh_mean[mask_pho & mask_cme].min()),
                        np.log10(gbh_mean[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(gbh_mean[mask_pho & mask_cme & mask]), bins=bins)
       a15.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(5), alpha=0.4)
       a15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask].mean()))
       a15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(5),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask].median()))



    elif type == 2:
        bin_width = (np.log10(E_total[mask_pho & mask_cme].max()) - np.log10(
            E_total[mask_pho & mask_cme ].min())) / num_bins
        bins = np.arange(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()) + bin_width, bin_width)
        hist, bin_edges = np.histogram(np.log10(E_total[mask_pho & mask_cme&mask]), bins=bins)
        a1.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(3), alpha=0.4,
               label='halo N=50')
        a1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_cme&mask].mean()), np.linspace(0, 100),
                color=cmap(3),alpha=0.5,
                linestyle='--', label='Mean value={:.2g}'.format(E_total[mask_pho & mask_cme & mask].mean()))
        a1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                color=cmap(3),alpha=0.5,
                linestyle='-', label='Median value={:.2g}'.format(E_total[mask_pho & mask_cme & mask].median()))

        bin_width = (np.log10(j_t[mask_pho].max()) - np.log10(j_t[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(j_t[mask_pho & mask_cme].min()),
                         np.log10(j_t[mask_pho & mask_sep & mask_cme].max()) + bin_width, bin_width)
        hist, bin_edges = np.histogram(np.log10(j_t[mask_pho & mask & mask_cme]), bins=bins)
        a2.bar(bin_edges[:-1], hist / 50, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                color=cmap(3), linestyle='--',alpha=0.5,
                label='Mean value={:.2f}'.format(j_t[mask_pho & mask_cme & mask].mean()))
        a2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                color=cmap(3), linestyle='-',alpha=0.5,
                label='Mean value={:.2f}'.format(j_t[mask_pho & mask_cme & mask].median()))

        bin_width = (np.log10(flux_hed[mask_pho].max()) - np.log10(flux_hed[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(flux_hed[mask_pho & mask_cme].min()),
                         np.log10(flux_hed[mask_pho & mask_cme].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho & mask_cme & mask]), bins=bins)
        a3.bar(bin_edges[:-1], hist / 50, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                color=cmap(3),alpha=0.5,
                linestyle='--',
                label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask].mean()))
        a3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='-',alpha=0.5,
                label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask].median()))
        bin_width = (np.log10(area_hed[mask_pho].max()) - np.log10(area_hed[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(area_hed[mask_pho & mask_cme].min()),
                         np.log10(area_hed[mask_pho & mask_cme].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(area_hed[mask_pho & mask_sep & mask_cme]), bins=bins)
        a4.bar(bin_edges[:-1], hist / 50, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                color=cmap(3),alpha=0.5,
                linestyle='--',
                label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask].mean()))
        a4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='-',alpha=0.5,
                label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask].median()))
        bin_width = (0.2) / num_bins
        bins = np.arange(0,
                         0.2 + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(abs(alp[mask_pho & mask_cme & mask]), bins=bins)

        a5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_cme & mask]).mean(), np.linspace(0, 100),
                color=cmap(3),
                linestyle='--',alpha=0.5,
                label='Mean value={:.2f}'.format(abs(alp[mask_pho & mask_cme & mask]).mean()))
        a5.bar(bin_edges[:-1], hist / 50, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_cme & mask]).median(), np.linspace(0, 100),
                color=cmap(3),
                linestyle='-',alpha=0.5,
                label='Mean value={:.2f}'.format(abs(alp[mask_pho & mask_cme & mask]).median()))

        bin_width = (nl[mask_pho].max() - nl[mask_pho].min()) / num_bins
        bins = np.arange(nl[mask_pho & mask_sep].min(),
                         nl[mask_pho & mask_sep].max() + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(nl[mask_pho & mask_cme & mask], bins=bins)
        a6.bar(bin_edges[:-1], hist / 50, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_cme & mask].mean(), np.linspace(0, 100), color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(nl[mask_pho & mask_cme & mask].mean()))
        a6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_cme & mask].median(), np.linspace(0, 100),
                color=cmap(3),
                linestyle='-',alpha=0.5,
                label='Mean value={:.2f}'.format(nl[mask_pho & mask_cme & mask].median()))
        bin_width = (np.log10(cmespeed[mask_pho].max()) - np.log10(cmespeed[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(cmespeed[mask_pho & mask_cme].min()),
                         np.log10(cmespeed[mask_pho & mask_cme].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(cmespeed[mask_pho & mask_cme & mask]), bins=bins)
        a7.bar(bin_edges[:-1], hist / 50, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='--',alpha=0.5,
                label='Mean value={:.2f}'.format(cmespeed[mask_pho & mask_cme & mask].mean()))
        a7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='-',alpha=0.5,
                label='Mean value={:.2f}'.format(cmespeed[mask_pho & mask_cme & mask].median()))
        bin_width = (np.log10(flux[mask_pho].max()) - np.log10(flux[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(flux[mask_pho & mask_cme].min()),
                         np.log10(flux[mask_pho & mask_cme].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(flux[mask_pho & mask_cme & mask]), bins=bins)
        a8.bar(bin_edges[:-1], hist / 50, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(flux[mask_pho & mask_cme & mask].mean()))
        a8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='-',alpha=0.5,
                label='Mean value={:.2f}'.format(flux[mask_pho & mask_cme & mask].median()))
        bin_width = (np.log10(Unsigned[mask_pho].max()) - np.log10(Unsigned[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(Unsigned[mask_pho & mask_cme].min()),
                         np.log10(Unsigned[mask_pho & mask_cme].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask]), bins=bins)
        a9.bar(bin_edges[:-1], hist / 50, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(Unsigned[mask_pho & mask_cme & mask].mean()))
        a9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='-',alpha=0.5,
                label='Mean value={:.2f}'.format(Unsigned[mask_pho & mask_cme & mask].median()))
        bin_width = (np.log10(ratio.max()) - np.log10(ratio.min())) / num_bins
        bins = np.arange(np.log10(ratio.min()),
                         np.log10(ratio.max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(ratio[ mask]), bins=bins)
        a10.bar(bin_edges[:-1], hist / 50, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask].mean()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(ratio[mask].mean()))
        a10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[mask].median()), np.linspace(0, 100),
                color=cmap(3),
                linestyle='-',alpha=0.5,
                label='Mean value={:.2f}'.format(ratio[mask].median()))
        bin_width = (shear[mask_pho].max() - shear[mask_pho].min()) / num_bins
        bins = np.arange(shear[mask_pho & mask_cme].min(),
                         shear[mask_pho & mask_cme].max() + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(shear[mask_pho & mask_cme & mask], bins=bins)
        a11.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme & mask].mean(), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--',
                 label='Mean value={:.2f}'.format(shear[mask_pho & mask_cme & mask].mean()))
        a11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme & mask].median(), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='-',alpha=0.5,
                 label='Mean value={:.2f}'.format(shear[mask_pho & mask_cme & mask].median()))
        bin_width = (np.log10(uj_mean[mask_pho].max()) - np.log10(uj_mean[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(uj_mean[mask_pho & mask_cme].min()),
                         np.log10(uj_mean[mask_pho & mask_cme].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(uj_mean[mask_pho & mask_cme & mask]), bins=bins)
        a12.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--',
                 label='Mean value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask].mean()))
        a12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='-',alpha=0.5,
                 label='Mean value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask].median()))
        bin_width = (np.log10(uhc_mean[mask_pho].max()) - np.log10(uhc_mean[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(uhc_mean[mask_pho & mask_cme].min()),
                         np.log10(uhc_mean[mask_pho & mask_cme].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(uhc_mean[mask_pho & mask_cme & mask]), bins=bins)
        a13.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--',
                 label='Mean value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask].mean()))
        a13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='-',alpha=0.5,
                 label='Mean value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask].median()))
        bin_width = (np.log10(hc_total[mask_pho].max()) - np.log10(hc_total[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(hc_total[mask_pho & mask_cme].min()),
                         np.log10(hc_total[mask_pho & mask_cme].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(hc_total[mask_pho & mask_cme & mask]), bins=bins)
        a14.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--',
                 label='Mean value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask].mean()))
        a14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='-',alpha=0.5,
                 label='Mean value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask].median()))
        bin_width = (np.log10(gbh_mean[mask_pho].max()) - np.log10(gbh_mean[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(gbh_mean[mask_pho & mask_cme].min()),
                         np.log10(gbh_mean[mask_pho & mask_cme].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(gbh_mean[mask_pho & mask_cme & mask]), bins=bins)
        a15.bar(bin_edges[:-1], hist / 80, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
        a15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask].mean()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='--',
                 label='Mean value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask].mean()))
        a15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
                 color=cmap(3),
                 linestyle='-',alpha=0.5,
                 label='Mean value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask].median()))
for type in widthtype.unique():
    mask = widthtype == type
    if type ==1:
       num_bins = 10
       bin_width = (np.log10(E_total[mask_pho].max()) - np.log10(E_total[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(E_total[mask_pho&mask_sep]), bins=bins)
       g1.bar(bin_edges[:-1], hist/122, width=bin_width, align='edge', color=amap(8), alpha=0.4, label='None sep N=122')
       g1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_sep].mean()), np.linspace(0, 100), color=amap(8),
                linestyle='--',alpha=0.5,label='Mean value={:.2g}'.format(E_total[mask_pho & mask_sep].mean()))
       g1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_sep].median()), np.linspace(0, 100),
               color=amap(8),
               linestyle='-',alpha=0.5, label='Median value={:.2g}'.format(E_total[mask_pho & mask_sep].median()))
       bin_width = (np.log10(j_t[mask_pho].max()) - np.log10(j_t[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(j_t[mask_pho&mask_sep].min()), np.log10(j_t[mask_pho&mask_sep].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(j_t[mask_pho&mask_sep]), bins=bins)
       g2.bar(bin_edges[:-1], hist/122, width=bin_width, align='edge',color=amap(8),alpha=0.4)
       g2.plot(np.linspace(0,100)*0+np.log10(j_t[mask_pho&mask_sep].mean()),np.linspace(0,100),color=amap(8),linestyle='--',
               alpha=0.5,label='Mean value={:.2f}'.format(j_t[mask_pho&mask_sep].mean()))
       g2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_sep].median()), np.linspace(0, 100), color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(j_t[mask_pho & mask_sep].median()))
       bin_width = (np.log10(flux_hed[mask_pho ].max()) - np.log10(flux_hed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(flux_hed[mask_pho & mask_sep].min()), np.log10(flux_hed[mask_pho & mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho & mask_sep]), bins=bins)
       g3.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_sep].mean()), np.linspace(0, 100), color=amap(8),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_sep].mean()))
       g3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_sep].median()), np.linspace(0, 100),
               color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho & mask_sep].median()))

       bin_width = (np.log10(area_hed[mask_pho ].max()) - np.log10(area_hed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(area_hed[mask_pho & mask_sep].min()),
                        np.log10(area_hed[mask_pho & mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(area_hed[mask_pho & mask_sep]), bins=bins)
       g4.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_sep].mean()), np.linspace(0, 100), color=amap(8),
               linestyle='--',
               label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_sep].mean()))
       g4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_sep].median()), np.linspace(0, 100),
               color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho & mask_sep].median()))
       bin_width = (0.2) / num_bins
       bins = np.arange(0,
                       0.2 + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(abs(alp[mask_pho & mask_sep]), bins=bins)
       g5.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_sep]).mean(), np.linspace(0, 100), color=amap(8),
               linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(abs(alp[mask_pho & mask_sep]).mean()))
       g5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_sep]).median(), np.linspace(0, 100), color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(abs(alp[mask_pho & mask_sep]).median()))

       bin_width = (nl[mask_pho ].max() - nl[mask_pho ].min()) / num_bins
       bins = np.arange(nl[mask_pho & mask_sep].min(),
                        nl[mask_pho & mask_sep].max() + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(nl[mask_pho & mask_sep], bins=bins)
       g6.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_sep].mean(), np.linspace(0, 100), color=amap(8),
               linestyle='--',
               label='Mean value={:.2f}'.format(nl[mask_pho & mask_sep].mean()))
       g6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_sep].median(), np.linspace(0, 100), color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(nl[mask_pho & mask_sep].median()))
       bin_width = (np.log10(cmespeed[mask_pho ].max()) - np.log10(cmespeed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(cmespeed[mask_pho & mask_sep].min()),
                        np.log10(cmespeed[mask_pho & mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(cmespeed[mask_pho & mask_sep]), bins=bins)
       g7.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_sep].mean()), np.linspace(0, 100), color=amap(8),
               linestyle='--',
               label='Mean value={:.2f}'.format(cmespeed[mask_pho & mask_sep].mean()))
       g7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_sep].median()), np.linspace(0, 100),
               color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(cmespeed[mask_pho & mask_sep].median()))
       bin_width = (np.log10(flux[mask_pho ].max()) - np.log10(flux[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(flux[mask_pho & mask_sep].min()),
                        np.log10(flux[mask_pho & mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(flux[mask_pho & mask_sep]), bins=bins)
       g8.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_sep].mean()), np.linspace(0, 100), color=amap(8),
               linestyle='--',
               label='Mean value={:.2f}'.format(flux[mask_pho & mask_sep].mean()))
       g8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_sep].median()), np.linspace(0, 100),
               color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(flux[mask_pho & mask_sep].median()))
       bin_width = (np.log10(Unsigned[mask_pho].max()) - np.log10(Unsigned[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(Unsigned[mask_pho & mask_sep].min()),
                        np.log10(Unsigned[mask_pho & mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(Unsigned[mask_pho & mask_sep]), bins=bins)
       g9.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_sep].mean()), np.linspace(0, 100), color=amap(8),
               linestyle='--',
               label='Mean value={:.2f}'.format(Unsigned[mask_pho & mask_sep].mean()))
       g9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_sep].median()), np.linspace(0, 100),
               color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(Unsigned[mask_pho & mask_sep].median()))
       bin_width = (np.log10(ratio.max()) - np.log10(ratio.min())) / num_bins
       bins = np.arange(np.log10(ratio[mask_sep].min()),
                        np.log10(ratio[mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(ratio[mask_sep]), bins=bins)
       g10.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[mask_sep].mean()), np.linspace(0, 100),
               color=amap(8),
               linestyle='--',
               label='Mean value={:.2f}'.format(ratio[mask_sep].mean()))
       g10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[mask_sep].median()), np.linspace(0, 100),
               color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(ratio[mask_sep].median()))

       bin_width = (shear[mask_pho].max() - shear[mask_pho].min()) / num_bins
       bins = np.arange(shear[mask_pho].min(),
                        shear[mask_pho].max() + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(shear[mask_sep&mask_pho], bins=bins)
       g11.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g11.plot(np.linspace(0, 100) * 0 + shear[mask_sep&mask_pho].mean(), np.linspace(0, 100),
                color=amap(8),
                linestyle='--',
                label='Mean value={:.2f}'.format(shear[mask_sep&mask_pho].mean()))
       g11.plot(np.linspace(0, 100) * 0 + shear[mask_sep&mask_pho].median(), np.linspace(0, 100),
                color=amap(8),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(shear[mask_sep&mask_pho].median()))
       bin_width = (np.log10(uj_mean[mask_pho].max()) - np.log10(uj_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(uj_mean[mask_pho & mask_sep].min()),
                        np.log10(uj_mean[mask_pho & mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(uj_mean[mask_pho & mask_sep]), bins=bins)
       g12.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_sep].mean()), np.linspace(0, 100),
               color=amap(8),
               linestyle='--',
               label='Mean value={:.2f}'.format(uj_mean[mask_pho & mask_sep].mean()))
       g12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_sep].median()), np.linspace(0, 100),
               color=amap(8),
               linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(uj_mean[mask_pho & mask_sep].median()))
       bin_width = (np.log10(uhc_mean[mask_pho].max()) - np.log10(uhc_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(uhc_mean[mask_pho & mask_sep].min()),
                        np.log10(uhc_mean[mask_pho & mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(uhc_mean[mask_pho & mask_sep]), bins=bins)
       g13.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_sep].mean()), np.linspace(0, 100),
                color=amap(8),
                linestyle='--',
                label='Mean value={:.2f}'.format(uhc_mean[mask_pho & mask_sep].mean()))
       g13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_sep].median()), np.linspace(0, 100),
                color=amap(8),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(uhc_mean[mask_pho & mask_sep].median()))
       bin_width = (np.log10(hc_total[mask_pho].max()) - np.log10(hc_total[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(hc_total[mask_pho & mask_sep].min()),
                        np.log10(hc_total[mask_pho & mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(hc_total[mask_pho & mask_sep]), bins=bins)
       g14.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_sep].mean()), np.linspace(0, 100),
                color=amap(8),
                linestyle='--',
                label='Mean value={:.2f}'.format(hc_total[mask_pho & mask_sep].mean()))
       g14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_sep].median()), np.linspace(0, 100),
                color=amap(8),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(hc_total[mask_pho & mask_sep].median()))
       bin_width = (np.log10(gbh_mean[mask_pho].max()) - np.log10(gbh_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(gbh_mean[mask_pho & mask_sep].min()),
                        np.log10(gbh_mean[mask_pho & mask_sep].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(gbh_mean[mask_pho & mask_sep]), bins=bins)
       g15.bar(bin_edges[:-1], hist / 122, width=bin_width, align='edge', color=amap(8), alpha=0.4)
       g15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_sep].mean()), np.linspace(0, 100),
                color=amap(8),
                linestyle='--',
                label='Mean value={:.2f}'.format(gbh_mean[mask_pho & mask_sep].mean()))
       g15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_sep].median()), np.linspace(0, 100),
                color=amap(8),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(gbh_mean[mask_pho & mask_sep].median()))


    elif type == 2:
        bin_width = (np.log10(E_total[mask_pho].max()) - np.log10(E_total[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()) + bin_width, bin_width)
        hist, bin_edges = np.histogram(np.log10(E_total[mask_pho & mask_sep1]), bins=bins)
        g1.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4,
               label='sep N=25')
        g1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                color=cmap(1),alpha=0.5,
                linestyle='--', label='Mean value={:.2g}'.format(E_total[mask_pho & mask_sep1].mean()))
        g1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                color=cmap(1),alpha=0.5,
                linestyle='-', label='Median value={:.2g}'.format(E_total[mask_pho & mask_sep1].median()))

        bin_width = (np.log10(j_t[mask_pho].max()) - np.log10(j_t[mask_pho ].min())) / num_bins
        bins = np.arange(np.log10(j_t[mask_pho & mask_sep1].min()), np.log10(j_t[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(j_t[mask_pho & mask_sep1]), bins=bins)
        g2.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_sep1].mean()), np.linspace(0, 100), color=cmap(1),
                linestyle='--',alpha=0.5,
                label='Mean value={:.2f}'.format(j_t[mask_pho & mask_sep1].mean()))
        g2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                color=cmap(1),alpha=0.5,
                linestyle='-',
                label='Median value={:.2f}'.format(j_t[mask_pho & mask_sep1].median()))

        bin_width = (np.log10(flux_hed[mask_pho ].max()) - np.log10(
            flux_hed[mask_pho ].min())) / num_bins
        bins = np.arange(np.log10(flux_hed[mask_pho & mask_sep1].min()),
                         np.log10(flux_hed[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho & mask_sep1]), bins=bins)
        g3.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_sep1].mean()))
        g3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(flux_hed[mask_pho & mask_sep1].median()))
        bin_width = (np.log10(area_hed[mask_pho ].max()) - np.log10(
            area_hed[mask_pho ].min())) / num_bins
        bins = np.arange(np.log10(area_hed[mask_pho & mask_sep1].min()),
                         np.log10(area_hed[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(area_hed[mask_pho & mask_sep1]), bins=bins)
        g4.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_sep1].mean()))
        g4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(area_hed[mask_pho & mask_sep1].median()))
        bin_width = (0.2 ) / num_bins
        bins = np.arange(0,
                         0.2 + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(abs(alp[mask_pho & mask_sep1]), bins=bins)
        g5.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_sep1]).mean(), np.linspace(0, 100), color=cmap(1),
                linestyle='--',alpha=0.5,
                label='Mean value={:.2f}'.format(abs(alp[mask_pho & mask_sep1]).mean()))
        g5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_sep1]).median(), np.linspace(0, 100), color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(abs(alp[mask_pho & mask_sep1]).median()))
        bin_width = (nl[mask_pho ].max() - nl[mask_pho ].min()) / num_bins
        bins = np.arange(nl[mask_pho & mask_sep1].min(),
                         nl[mask_pho & mask_sep1].max() + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(nl[mask_pho & mask_sep1], bins=bins)
        g6.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_sep1].mean(), np.linspace(0, 100), color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(nl[mask_pho & mask_sep1].mean()))
        g6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_sep1].median(), np.linspace(0, 100), color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(nl[mask_pho & mask_sep1].median()))
        bin_width = (np.log10(cmespeed[mask_pho ].max()) - np.log10(
            cmespeed[mask_pho ].min())) / num_bins
        bins = np.arange(np.log10(cmespeed[mask_pho & mask_sep1].min()),
                         np.log10(cmespeed[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(cmespeed[mask_pho & mask_sep1]), bins=bins)
        g7.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(cmespeed[mask_pho & mask_sep1].mean()))
        g7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(cmespeed[mask_pho & mask_sep1].median()))
        bin_width = (np.log10(flux[mask_pho ].max()) - np.log10(flux[mask_pho ].min())) / num_bins
        bins = np.arange(np.log10(flux[mask_pho & mask_sep1].min()),
                         np.log10(flux[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(flux[mask_pho & mask_sep1]), bins=bins)
        g8.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(flux[mask_pho & mask_sep1].mean()))
        g8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(flux[mask_pho & mask_sep1].median()))
        bin_width = (np.log10(Unsigned[mask_pho].max()) - np.log10(Unsigned[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(Unsigned[mask_pho & mask_sep1].min()),
                         np.log10(Unsigned[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(Unsigned[mask_pho & mask_sep1]), bins=bins)
        g9.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(Unsigned[mask_pho & mask_sep1].mean()))
        g9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(Unsigned[mask_pho & mask_sep1].median()))
        bin_width = (np.log10(ratio.max()) - np.log10(ratio.min())) / num_bins
        bins = np.arange(np.log10(ratio[ mask_sep1].min()),
                         np.log10(ratio[mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(ratio[mask_sep1]), bins=bins)
        g10.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask_sep1].mean()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(ratio[ mask_sep1].mean()))
        g10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask_sep1].median()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(ratio[ mask_sep1].median()))
        bin_width = (shear[mask_pho].max() - shear[mask_pho].min()) / num_bins
        bins = np.arange(shear[mask_pho].min(),
                         shear[mask_pho].max() + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(shear[mask_pho & mask_sep1], bins=bins)
        g11.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_sep1].mean(), np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(shear[mask_pho & mask_sep1].mean()))
        g11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_sep1].median(), np.linspace(0, 100),
                color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(shear[mask_pho & mask_sep1].median()))
        bin_width = (np.log10(uj_mean[mask_pho].max()) - np.log10(uj_mean[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(uj_mean[mask_pho & mask_sep1].min()),
                         np.log10(uj_mean[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(uj_mean[mask_pho & mask_sep1]), bins=bins)
        g12.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(uj_mean[mask_pho & mask_sep1].mean()))
        g12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                color=cmap(1),
                linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(uj_mean[mask_pho & mask_sep1].median()))
        bin_width = (np.log10(uhc_mean[mask_pho].max()) - np.log10(uhc_mean[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(uhc_mean[mask_pho & mask_sep1].min()),
                         np.log10(uhc_mean[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(uhc_mean[mask_pho & mask_sep1]), bins=bins)
        g13.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                 color=cmap(1),
                 linestyle='--',
                 label='Mean value={:.2f}'.format(uhc_mean[mask_pho & mask_sep1].mean()))
        g13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                 color=cmap(1),
                 linestyle='-',alpha=0.5,
                 label='Median value={:.2f}'.format(uhc_mean[mask_pho & mask_sep1].median()))
        bin_width = (np.log10(hc_total[mask_pho].max()) - np.log10(hc_total[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(hc_total[mask_pho & mask_sep1].min()),
                         np.log10(hc_total[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(hc_total[mask_pho & mask_sep1]), bins=bins)
        g14.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                 color=cmap(1),
                 linestyle='--',
                 label='Mean value={:.2f}'.format(hc_total[mask_pho & mask_sep1].mean()))
        g14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                 color=cmap(1),
                 linestyle='-',alpha=0.5,
                 label='Median value={:.2f}'.format(hc_total[mask_pho & mask_sep1].median()))
        bin_width = (np.log10(gbh_mean[mask_pho].max()) - np.log10(gbh_mean[mask_pho].min())) / num_bins
        bins = np.arange(np.log10(gbh_mean[mask_pho & mask_sep1].min()),
                         np.log10(gbh_mean[mask_pho & mask_sep1].max()) + bin_width,
                         bin_width)
        hist, bin_edges = np.histogram(np.log10(gbh_mean[mask_pho & mask_sep1]), bins=bins)
        g15.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
        g15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_sep1].mean()), np.linspace(0, 100),
                 color=cmap(1),
                 linestyle='--',
                 label='Mean value={:.2f}'.format(gbh_mean[mask_pho & mask_sep1].mean()))
        g15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_sep1].median()), np.linspace(0, 100),
                 color=cmap(1),
                 linestyle='-',alpha=0.5,
                 label='Median value={:.2f}'.format(gbh_mean[mask_pho & mask_sep1].median()))









for type in widthtype.unique():
    mask = widthtype == type
    if type ==2:
       num_bins = 10
       bin_width = (np.log10(E_total[mask_pho&mask_cme].max()) - np.log10(E_total[mask_pho&mask_cme].min())) / num_bins
       bins = np.arange(np.log10(E_total[mask_pho].min()), np.log10(E_total[mask_pho].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(E_total[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(E_total[mask_pho & mask_cme & mask&mask_sep1]), bins=bins)
       b1.bar(bin_edges[:-1], hist/25, width=bin_width, align='edge', color=cmap(3), alpha=0.4, label='None SEP but Halo N=25')
       b1.bar(bin_edges1[:-1], hist1/ 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4,
              label='SEP N=25 (All Halo)')
       b1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
                linestyle='--',alpha=0.5,label='Mean value={:.2g}'.format(E_total[mask_pho&mask_cme&mask&mask_sep].mean()))
       b1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_cme & mask & mask_sep].median()),
               np.linspace(0, 100), color=cmap(3),
               linestyle='-',alpha=0.5, label='Median value={:.2g}'.format(E_total[mask_pho & mask_cme & mask].median()))
       b1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',alpha=0.5, label='Mean value={:.2g}'.format(E_total[mask_pho & mask_cme & mask_sep1].mean()))
       b1.plot(np.linspace(0, 100) * 0 + np.log10(E_total[mask_pho & mask_cme  & mask_sep1].median()),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='-', alpha=0.5,label='Median value={:.2g}'.format(E_total[mask_pho & mask_cme & mask].median()))
       bin_width = (np.log10(j_t[mask_pho].max()) - np.log10(j_t[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(j_t[mask_pho&mask_cme].min()), np.log10(j_t[mask_pho&mask_sep&mask_cme].max()) + bin_width, bin_width)
       hist, bin_edges = np.histogram(np.log10(j_t[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(j_t[mask_pho & mask & mask_cme&mask_sep1]), bins=bins)
       b2.bar(bin_edges[:-1], hist/25, width=bin_width, align='edge',color=cmap(3),alpha=0.4)
       b2.bar(bin_edges1[:-1], hist1/25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b2.plot(np.linspace(0,100)*0+np.log10(j_t[mask_pho&mask_cme&mask&mask_sep].mean()),np.linspace(0,100),color=cmap(3),linestyle='--',
               alpha=0.5,label='Mean value={:.2f}'.format(j_t[mask_pho&mask_cme&mask&mask_sep].mean()))
       b2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_cme & mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(j_t[mask_pho&mask_cme&mask&mask_sep].median()))
       b2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1), linestyle='--',alpha=0.5,
               label='Mean value={:.2f}'.format(j_t[mask_pho & mask_cme & mask&mask_sep1].mean()))
       b2.plot(np.linspace(0, 100) * 0 + np.log10(j_t[mask_pho & mask_cme & mask&mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(j_t[mask_pho & mask_cme & mask&mask_sep1].median()))
       bin_width = (np.log10(flux_hed[mask_pho].max()) - np.log10(flux_hed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(flux_hed[mask_pho &mask_cme].min()), np.log10(flux_hed[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(flux_hed[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(flux_hed[mask_pho & mask_cme & mask&mask_sep1]), bins=bins)
       b3.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b3.bar(bin_edges1[:-1], hist1/ 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(area_hed[mask_pho&mask_cme&mask&mask_sep].mean()))
       b3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_cme & mask].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho&mask_cme&mask&mask_sep].median()))
       b3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),linestyle='--',label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask_sep1].mean()))
       b3.plot(np.linspace(0, 100) * 0 + np.log10(flux_hed[mask_pho & mask_cme & mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho & mask_cme &mask_sep1].median()))
       bin_width = (np.log10(area_hed[mask_pho ].max()) - np.log10(area_hed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(area_hed[mask_pho &mask_cme].min()),
                        np.log10(area_hed[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(area_hed[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(area_hed[mask_pho &mask & mask_cme&mask_sep1]), bins=bins)
       b4.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b4.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(area_hed[mask_pho&mask_cme&mask&mask_sep].mean()))
       b4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho&mask_cme&mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho&mask_cme&mask&mask_sep].median()))
       b4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_cme &mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask_sep1].mean()))
       b4.plot(np.linspace(0, 100) * 0 + np.log10(area_hed[mask_pho & mask_cme & mask&mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(area_hed[mask_pho & mask_cme & mask_sep1].median()))
       bin_width = (0.2) / num_bins
       bins = np.arange(0,
                       0.2 + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(abs(alp[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(abs(alp[mask_pho & mask_cme & mask&mask_sep1]), bins=bins)
       b5.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b5.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho&mask_cme&mask&mask_sep]).mean(), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(abs(alp[mask_pho&mask_cme&mask&mask_sep]).mean()))
       b5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho&mask_cme&mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(abs(alp[mask_pho&mask_cme&mask&mask_sep].median())))
       b5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_cme & mask_sep1]).mean(), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(abs(alp[mask_pho & mask_cme & mask_sep1]).mean()))
       b5.plot(np.linspace(0, 100) * 0 + abs(alp[mask_pho & mask_cme &mask_sep1]).median(), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(abs(alp[mask_pho & mask_cme & mask_sep1].median())))
       bin_width = (nl[mask_pho ].max() - nl[mask_pho ].min()) / num_bins
       bins = np.arange(nl[mask_pho & mask_sep].min(),
                        nl[mask_pho & mask_sep].max() + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(nl[mask_pho&mask_cme&mask&mask_sep], bins=bins)
       hist1, bin_edges1 = np.histogram(nl[mask_pho & mask_cme & mask&mask_sep1], bins=bins)
       b6.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b6.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b6.plot(np.linspace(0, 100) * 0 + nl[mask_pho&mask_cme&mask&mask_sep].mean(), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(nl[mask_pho&mask_cme&mask&mask_sep].mean()))
       b6.plot(np.linspace(0, 100) * 0 + nl[mask_pho&mask_cme&mask&mask_sep].median(), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(nl[mask_pho&mask_cme&mask&mask_sep].median()))
       b6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_cme & mask&mask_sep1].mean(), np.linspace(0, 100), color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(nl[mask_pho & mask_cme & mask&mask_sep1].mean()))
       b6.plot(np.linspace(0, 100) * 0 + nl[mask_pho & mask_cme & mask&mask_sep1].median(), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(nl[mask_pho & mask_cme & mask_sep1].median()))
       bin_width = (np.log10(cmespeed[mask_pho ].max()) - np.log10(cmespeed[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(cmespeed[mask_pho &mask_cme].min()),
                        np.log10(cmespeed[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(cmespeed[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(cmespeed[mask_pho & mask_cme & mask&mask_sep1]), bins=bins)
       b7.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(cmespeed[mask_pho&mask_cme&mask&mask_sep].mean()))
       b7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho&mask_cme&mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(cmespeed[mask_pho&mask_cme&mask&mask_sep].median()))
       b7.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(cmespeed[mask_pho & mask_cme & mask&mask_sep1].mean()))
       b7.plot(np.linspace(0, 100) * 0 + np.log10(cmespeed[mask_pho & mask_cme & mask&mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(cmespeed[mask_pho & mask_cme & mask_sep1].median()))
       bin_width = (np.log10(flux[mask_pho ].max()) - np.log10(flux[mask_pho ].min())) / num_bins
       bins = np.arange(np.log10(flux[mask_pho &mask_cme].min()),
                        np.log10(flux[mask_pho &mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(flux[mask_pho&mask_cme&mask&mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(flux[mask_pho & mask_cme & mask&mask_sep1]), bins=bins)
       b8.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho&mask_cme&mask&mask_sep].mean()), np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(flux[mask_pho&mask_cme&mask&mask_sep].mean()))
       b8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho&mask_cme&mask&mask_sep].median()), np.linspace(0, 100),
               color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(flux[mask_pho&mask_cme&mask&mask_sep].median()))
       b8.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_cme & mask&mask_sep1].mean()), np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(flux[mask_pho & mask_cme & mask_sep1].mean()))
       b8.plot(np.linspace(0, 100) * 0 + np.log10(flux[mask_pho & mask_cme & mask&mask_sep1].median()), np.linspace(0, 100),
               color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(flux[mask_pho & mask_cme & mask_sep1].median()))
       bin_width = (np.log10(Unsigned[mask_pho].max()) - np.log10(Unsigned[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(Unsigned[mask_pho & mask_cme].min()),
                        np.log10(Unsigned[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       b9.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep].mean()),
               np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(Unsigned[mask_pho&mask_cme&mask&mask_sep].mean()))
       b9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask & mask_sep].median()),
               np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(Unsigned[mask_pho&mask_cme&mask&mask_sep].median()))
       b9.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme  & mask_sep1].mean()),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(Unsigned[mask_pho & mask_cme & mask & mask_sep1].mean()))
       b9.plot(np.linspace(0, 100) * 0 + np.log10(Unsigned[mask_pho & mask_cme & mask_sep1].median()),
               np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(Unsigned[mask_pho & mask_cme & mask_sep1].median()))
       bin_width = (np.log10(ratio.max()) - np.log10(ratio.min())) / num_bins
       bins = np.arange(np.log10(ratio.min()),
                        np.log10(ratio.max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(ratio[  mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(ratio[ mask & mask_sep1]), bins=bins)
       b10.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask & mask_sep].mean()),
               np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(ratio[mask_sep& mask].mean()))
       b10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask & mask_sep].median()),
               np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(ratio[ mask&mask_sep].median()))
       b10.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask & mask_sep1].mean()),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(ratio[ mask & mask_sep1].mean()))
       b10.plot(np.linspace(0, 100) * 0 + np.log10(ratio[ mask & mask_sep1].median()),
               np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(ratio[mask_sep1& mask].median()))
       bin_width = (shear[mask_pho].max() - shear[mask_pho].min()) / num_bins
       bins = np.arange(shear[mask_pho & mask_cme].min(),
                       shear[mask_pho & mask_cme].max() + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(shear[mask_pho & mask_cme & mask & mask_sep], bins=bins)
       hist1, bin_edges1 = np.histogram(shear[mask_pho & mask_cme & mask & mask_sep1], bins=bins)
       b11.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme & mask & mask_sep].mean(),
               np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(shear[mask_pho & mask_cme & mask&mask_sep].mean()))
       b11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme & mask & mask_sep].median(),
               np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(shear[mask_pho & mask_cme & mask&mask_sep].median()))
       b11.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme  & mask_sep1].mean(),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(shear[mask_pho & mask_cme & mask_sep1].mean()))
       b11.plot(np.linspace(0, 100) * 0 + shear[mask_pho & mask_cme &  mask_sep1].median(),
               np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(shear[mask_pho & mask_cme & mask_sep1].median()))
       bin_width = (np.log10(uj_mean[mask_pho].max()) - np.log10(uj_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(uj_mean[mask_pho & mask_cme].min()),
                        np.log10(uj_mean[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       b12.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep].mean()),
               np.linspace(0, 100), color=cmap(3),
               linestyle='--',
               label='Mean value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask_sep&mask].mean()))
       b12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme & mask & mask_sep].median()),
               np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask&mask_sep].median()))
       b12.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme  & mask_sep1].mean()),
               np.linspace(0, 100),
               color=cmap(1),
               linestyle='--',
               label='Mean value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask_sep1].mean()))
       b12.plot(np.linspace(0, 100) * 0 + np.log10(uj_mean[mask_pho & mask_cme  & mask_sep1].median()),
               np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
               label='Median value={:.2f}'.format(uj_mean[mask_pho & mask_cme & mask_sep1].median()))
       bin_width = (np.log10(uhc_mean[mask_pho].max()) - np.log10(uhc_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(uhc_mean[mask_pho & mask_cme].min()),
                        np.log10(uhc_mean[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       b13.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep].mean()),
                np.linspace(0, 100), color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask&mask_sep].mean()))
       b13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme & mask & mask_sep].median()),
                np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask&mask_sep].median()))
       b13.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme  & mask_sep1].mean()),
                np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(uhc_mean[mask_pho & mask_cme  & mask_sep1].mean()))
       b13.plot(np.linspace(0, 100) * 0 + np.log10(uhc_mean[mask_pho & mask_cme  & mask_sep1].median()),
                np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(uhc_mean[mask_pho & mask_cme & mask_sep1].median()))
       bin_width = (np.log10(hc_total[mask_pho].max()) - np.log10(hc_total[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(hc_total[mask_pho & mask_cme].min()),
                        np.log10(hc_total[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       b14.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep].mean()),
                np.linspace(0, 100), color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask&mask_sep].mean()))
       b14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme & mask & mask_sep].median()),
                np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask&mask_sep].median()))
       b14.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme &  mask_sep1].mean()),
                np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(hc_total[mask_pho & mask_cme &  mask_sep1].mean()))
       b14.plot(np.linspace(0, 100) * 0 + np.log10(hc_total[mask_pho & mask_cme &  mask_sep1].median()),
                np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(hc_total[mask_pho & mask_cme & mask_sep1].median()))
       bin_width = (np.log10(gbh_mean[mask_pho].max()) - np.log10(gbh_mean[mask_pho].min())) / num_bins
       bins = np.arange(np.log10(gbh_mean[mask_pho & mask_cme].min()),
                        np.log10(gbh_mean[mask_pho & mask_cme].max()) + bin_width,
                        bin_width)
       hist, bin_edges = np.histogram(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep]), bins=bins)
       hist1, bin_edges1 = np.histogram(np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1]), bins=bins)
       b15.bar(bin_edges[:-1], hist / 25, width=bin_width, align='edge', color=cmap(3), alpha=0.4)
       b15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep].mean()),
                np.linspace(0, 100), color=cmap(3),
                linestyle='--',
                label='Mean value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask&mask_sep].mean()))
       b15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep].median()),
                np.linspace(0, 100), color=cmap(3), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask].median()))
       b15.bar(bin_edges1[:-1], hist1 / 25, width=bin_width, align='edge', color=cmap(1), alpha=0.4)
       b15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1].mean()),
                np.linspace(0, 100),
                color=cmap(1),
                linestyle='--',
                label='Mean value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask_sep1].mean()))
       b15.plot(np.linspace(0, 100) * 0 + np.log10(gbh_mean[mask_pho & mask_cme & mask & mask_sep1].median()),
                np.linspace(0, 100), color=cmap(1), linestyle='-',alpha=0.5,
                label='Median value={:.2f}'.format(gbh_mean[mask_pho & mask_cme & mask_sep1].median()))





g1.set_xlabel('E_total (erg)')
g1.set_ylim(0,1)
g1.legend(fontsize=7)

g2.set_xlabel('J_total (A)')
g2.set_ylim(0,1)

g3.set_ylim(0,1)
g3.set_xlabel('Flux HED (Mx)')


g4.set_ylim(0,1)
g4.set_xlabel('Area HED (cm^-2)')

g5.set_ylim(0,1)
g5.set_xlabel('ALp_mean (Mm^-1)')

g6.set_ylim(0,1)
g6.set_xlabel('Lpil (Mm)')

g7.set_ylim(0,1)
g7.set_xlabel('CME speed (km/s)')

g8.set_ylim(0,1)
g8.set_xlabel('Flux (W/m^2)')

g9.set_ylim(0,1)
g9.set_xlabel('Unsigned AR Flux (Mx)')

g10.set_ylim(0,1)
g10.set_xlabel('ALp/Unsigned (Mm^-1 Mx^-1)')

g11.set_ylim(0,1)
g11.set_xlabel('shear angle (Deg)')

g12.set_ylim(0,1)
g12.set_xlabel('uj_mean (mA m^-2)')

g13.set_ylim(0,1)
g13.set_xlabel('uhc_mean (G^2 m^-1)')

g14.set_ylim(0,1)
g14.set_xlabel('hc_total (G^2 m^-1)')

g15.set_ylim(0,1)
g15.set_xlabel('GBH_mean (G m^-1)')

a1.set_xlabel('E_total (erg)')
a1.set_ylim(0,1)
a1.legend(fontsize=7)

a2.set_xlabel('J_total (A)')
a2.set_ylim(0,1)

a3.set_ylim(0,1)
a3.set_xlabel('Flux HED (Mx)')


a4.set_ylim(0,1)
a4.set_xlabel('Area HED (Mx)')

a5.set_ylim(0,1)
a5.set_xlabel('ALp_mean (Mm^-1)')

a6.set_ylim(0,1)
a6.set_xlabel('Lpil (Mm)')

a7.set_ylim(0,1)
a7.set_xlabel('CME speed (km/s)')

a8.set_ylim(0,1)
a8.set_xlabel('Flux (W/m^2)')

a9.set_ylim(0,1)
a9.set_xlabel('Unsigned AR Flux (Mx)')

a10.set_ylim(0,1)
a10.set_xlabel('ALp/Unsigned (Mm^-1 Mx^-1)')

a11.set_ylim(0,1)
a11.set_xlabel('shear angle (Deg)')

a12.set_ylim(0,1)
a12.set_xlabel('uj_mean (mA m^-2)')

a13.set_ylim(0,1)
a13.set_xlabel('uhc_mean (G^2 m^-1)')

a14.set_ylim(0,1)
a14.set_xlabel('hc_total (G^2 m^-1)')

a15.set_ylim(0,1)
a15.set_xlabel('GBH_mean (G m^-1)')


b1.set_xlabel('E_total (erg)')
b1.set_ylim(0,1)
b1.legend(fontsize=7)

b2.set_xlabel('J_total (A)')
b2.set_ylim(0,1)

b3.set_ylim(0,1)
b3.set_xlabel('Flux HED (Mx)')


b4.set_ylim(0,1)
b4.set_xlabel('Area HED (cm^-2)')

b5.set_ylim(0,1)
b5.set_xlabel('ALp_mean (Mm^-1)')

b6.set_ylim(0,1)
b6.set_xlabel('Lpil (Mm)')

b7.set_ylim(0,1)
b7.set_xlabel('CME speed (km/s)')

b8.set_ylim(0,1)
b8.set_xlabel('Flux (W/m^2)')

b9.set_ylim(0,1)
b9.set_xlabel('Unsigned AR Flux (Mx)')

b10.set_ylim(0,1)
b10.set_xlabel('ALp/Unsigned (Mm^-1 Mx^-1)')

b11.set_ylim(0,1)
b11.set_xlabel('shear angle (Deg)')

b12.set_ylim(0,1)
b12.set_xlabel('uj_mean (mA m^-2)')

b13.set_ylim(0,1)
b13.set_xlabel('uhc_mean (G^2 m^-1)')

b14.set_ylim(0,1)
b14.set_xlabel('hc_total (G^2 m^-1)')

b15.set_ylim(0,1)
b15.set_xlabel('GBH_mean (G m^-1)')




plt.show()