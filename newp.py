import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import pearsonr
import matplotlib as mpl
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring",10)
amap=mpl.cm.get_cmap("plasma",15)
tmap=mpl.cm.get_cmap("terrain",10)
df2 = pd.read_excel('/Users/duan/Desktop/sep/Finalfig/Halo(none sep).xlsx')
df3 = pd.read_excel('/Users/duan/Desktop/sep/class_c.xlsx', sheet_name='Sheet1')
df4 = pd.read_excel('/Users/duan/Desktop/sep/class_m.xlsx', sheet_name='Sheet1')
df5 = pd.read_excel('/Users/duan/Desktop/sep/class_x.xlsx', sheet_name='Sheet1')
haloAR=df2['type']
haloflux=df2['flux']
halocme=df2['cmespeed']
halolon=df2['lon']
flux3 = df3['Flux']
flux4 = df4['Flux']
flux5 = df5['Flux']
speed3=df3['CMEspeed(km/s)']
speed4=df4['CMEspeed(km/s)']
speed5=df5['CMEspeed(km/s)']
lon3=df3['lon']
lon4=df4['lon']
lon5=df5['lon']
ARtype3=df3['ARtype']
ARtype4=df4['ARtype']
ARtype5=df5['ARtype']
flux_data_array = pd.concat([flux3, flux4, flux5])
speed_data_array = np.concatenate([speed3, speed4, speed5])
lonarray=np.concatenate([lon3, lon4, lon5])
ARtype=np.concatenate([ARtype3, ARtype4, ARtype5])

fig= plt.figure(figsize=(18,18))
plt.subplots_adjust(hspace=0.3)
ax1 = fig.add_subplot(331)
ax2 = fig.add_subplot(332)
ax3 = fig.add_subplot(333)
ax4 = fig.add_subplot(334)
ax5 = fig.add_subplot(335)
ax6 = fig.add_subplot(336)
'''ax7 = fig.add_subplot(437)
ax8 = fig.add_subplot(438)
ax9 = fig.add_subplot(439)'''
ax10 = fig.add_subplot(3,3,7)
ax11 = fig.add_subplot(3,3,8)
ax12 = fig.add_subplot(3,3,9)

for type,type2 in zip(np.unique(ARtype),np.unique(haloAR)):
    mask = ARtype == type
    mask2 = haloAR == type2
    if type ==1:
        ax1.scatter(flux_data_array[mask],  speed_data_array[mask],color=cmap(1),s=90,marker='o',alpha=1,facecolor='none')


        ax1.scatter(haloflux[mask2], halocme[mask2],color=cmap(5),s=70,marker='o',alpha=1,facecolor='none')
        ax1.grid(True, linestyle='-', alpha=0.3)
        ax2.grid(True, linestyle='-', alpha=0.3)
        ax3.grid(True, linestyle='-', alpha=0.3)
        ax4.grid(True, linestyle='-', alpha=0.3)
        ax5.grid(True, linestyle='-', alpha=0.3)
        ax6.grid(True, linestyle='-', alpha=0.3)

        ax10.grid(True, axis='y',linestyle='-', alpha=0.3)
        ax12.grid(True, axis='y',linestyle='-', alpha=0.3)
        ax11.grid(True, axis='y',linestyle='-', alpha=0.3)
        ax1.set_xlim(10 ** (-6.5), 10 ** (-2.9))
        print(len(haloflux[mask2]))
        print(len(flux_data_array[mask]))
        ax1.set_xscale('log')
        ax1.set_yscale('log')
        ax1.set_ylim(10 ** (2.4), 10 ** (3.6))
        ax1.set_yticks([10 ** (2.5), 10 ** (3.0), 10 ** (3.5)])
        ax1.set_yticklabels(['$10^{2.5}$', '$10^{3.0}$', '$10^{3.5}$'])
        ax4.scatter(lonarray[mask], speed_data_array[mask], color=cmap(1),s=90,marker='o',alpha=1,facecolor='none')
        ax4.set_xlim(-90,90)
        ax4.scatter(halolon[mask2], halocme[mask2], color=cmap(5), s=70, marker='o', alpha=1,facecolor='none')
        ax4.set_yscale('log')
        ax4.set_ylim(10 ** (2.4), 10 ** (3.6))

        ax4.set_yticks([10 ** (2.5), 10 ** (3.0), 10 ** (3.5)])
        ax4.set_yticklabels(['$10^{2.5}$', '$10^{3.0}$', '$10^{3.5}$'])

        ax10.set_ylim(0, 100)
        ax10.bar('SEP',100*len(flux_data_array[mask])/(len(haloflux[mask2])+len(flux_data_array[mask])), facecolor = 'none',edgecolor = cmap(1),width=0.5)
        ax10.bar('No-SEP', 100*len(haloflux[mask2]) / (len(haloflux[mask2]) + len(flux_data_array[mask])), facecolor='none', edgecolor=cmap(5),hatch='/',width=0.5)
        ax10.tick_params(axis='x', labelsize=15)
        ax10.text(0.8, 85, '{:.1f}%'.format(
            100 * len(haloflux[mask2]) / (len(haloflux[mask2]) + len(flux_data_array[mask]))), color=cmap(5),
                  fontsize=18)
        ax10.text(-0.2, 25, '{:.1f}%'.format(
            100 * len(flux_data_array[mask]) / (len(haloflux[mask2]) + len(flux_data_array[mask]))), color=cmap(1),
                  fontsize=18)
    if type ==2:
        ax2.scatter(flux_data_array[mask], speed_data_array[mask], color=cmap(1), s=200, marker='x', alpha=1)
        ax2.scatter(haloflux[mask2], halocme[mask2], color=cmap(5), s=160, marker='x', alpha=1)
        ax2.set_xlim(10 ** (-6.5), 10 ** (-2.9))
        print(len(haloflux[mask2]))
        print(len(flux_data_array[mask]))
        ax2.set_xscale('log')
        ax2.set_yscale('log')
        ax2.set_ylim(10 ** (2.4), 10 ** (3.6))
        ax2.set_yticks([10 ** (2.5), 10 ** (3.0), 10 ** (3.5)])
        ax2.set_yticklabels(['$10^{2.5}$', '$10^{3.0}$', '$10^{3.5}$'])
        ax5.scatter(lonarray[mask], speed_data_array[mask], color=cmap(1), s=200, marker='x', alpha=1)
        ax5.scatter(halolon[mask2], halocme[mask2], color=cmap(5), s=160, marker='x', alpha=1)
        ax5.set_yscale('log')
        ax5.set_xlim(-90, 90)
        ax5.set_ylim(10 ** (2.4), 10 ** (3.6))
        ax5.set_yticks([10 ** (2.5), 10 ** (3.0), 10 ** (3.5)])
        ax5.set_yticklabels(['$10^{2.5}$', '$10^{3.0}$', '$10^{3.5}$'])

        ax11.set_ylim(0, 100)
        ax11.bar('SEP', 100*len(flux_data_array[mask]) / (len(haloflux[mask2]) + len(flux_data_array[mask])),
                 facecolor='none', edgecolor=cmap(1),width=0.5)
        ax11.bar('No-SEP', 100*len(haloflux[mask2]) / (len(haloflux[mask2]) + len(flux_data_array[mask])), facecolor='none',
                 edgecolor=cmap(5),hatch='/',width=0.5)
        ax11.tick_params(axis='x', labelsize=15)
        ax11.text(0.8, 70, '{:.1f}%'.format(
            100 * len(haloflux[mask2]) / (len(haloflux[mask2]) + len(flux_data_array[mask]))), color=cmap(5),
                  fontsize=18)
        ax11.text(-0.2, 38, '{:.1f}%'.format(
            100 * len(flux_data_array[mask]) / (len(haloflux[mask2]) + len(flux_data_array[mask]))), color=cmap(1),
                  fontsize=18)
    if type ==3:
        ax3.scatter(flux_data_array[mask], speed_data_array[mask], color=cmap(1), s=140, marker='^', alpha=1,
                    facecolor='none')
        ax3.scatter(haloflux[mask2], halocme[mask2], color=cmap(5), s=100, marker='^', alpha=1, facecolor='none')
        print(len(haloflux[mask2]))
        print(len(flux_data_array[mask]))
        ax3.set_xscale('log')
        ax3.set_yscale('log')
        ax3.set_ylim(10 ** (2.4), 10 ** (3.6))
        ax3.set_xlim(10 ** (-6.5), 10 ** (-2.9))
        ax3.set_yticks([10 ** (2.5), 10 ** (3.0), 10 ** (3.5)])
        ax3.set_yticklabels(['$10^{2.5}$', '$10^{3.0}$', '$10^{3.5}$'])
        ax6.scatter(lonarray[mask], speed_data_array[mask], color=cmap(1), s=140, marker='^', alpha=1, facecolor='none')
        ax6.scatter(halolon[mask2], halocme[mask2], color=cmap(5), s=100, marker='^', alpha=1, facecolor='none')
        ax6.set_yscale('log')
        ax6.set_xlim(-90, 90)
        ax6.set_ylim(10 ** (2.4), 10 ** (3.6))
        ax6.set_yticks([10 ** (2.5), 10 ** (3.0), 10 ** (3.5)])
        ax6.set_yticklabels(['$10^{2.5}$', '$10^{3.0}$', '$10^{3.5}$'])

        ax12.set_ylim(0,100)
        ax12.bar('SEP', 100*len(flux_data_array[mask]) / (len(haloflux[mask2]) + len(flux_data_array[mask])),
                 facecolor='none', edgecolor=cmap(1),width=0.5)

        ax12.bar('No-SEP', 100*len(haloflux[mask2]) / (len(haloflux[mask2]) + len(flux_data_array[mask])), facecolor='none',
                 edgecolor=cmap(5),hatch='/',width=0.5)
        ax12.text(0.8, 70, '{:.1f}%'.format(
            100 * len(haloflux[mask2]) / (len(haloflux[mask2]) + len(flux_data_array[mask]))), color=cmap(5),
                  fontsize=18)
        ax12.text(-0.2, 38, '{:.1f}%'.format(
            100 * len(flux_data_array[mask]) / (len(haloflux[mask2]) + len(flux_data_array[mask]))), color=cmap(1),
                  fontsize=18)
        ax12.tick_params(axis='x', labelsize=15)
ax1.set_title('Single AR', y=1.1,fontsize=30)
ax1.set_ylabel('$CME\ speed$ [km s$^{-1}$]',fontsize=20)
ax1.set_xlabel('$F_{sxr}$ [W m$^{-2}$]',fontsize=20)
ax1.plot(np.linspace(0,1e30,100),np.linspace(0,1e30,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax1.plot(np.linspace(0,1e4,100)*0+9e-6,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax1.text(10 ** (-4.9), 10 ** (2.42), r'$x = C\ 9.0$', fontsize=13,color=smap(1))
ax1.text(10 ** (-6.4), 10 ** (3.02), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax2.text(10 ** (-4), 10 ** (3.02), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax3.text(10 ** (-3.9), 10 ** (2.85), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax2.text(10 ** (-4.9), 10 ** (2.42), r'$x = C\ 9.0$', fontsize=13,color=smap(1))
ax3.text(10 ** (-4.9), 10 ** (2.42), r'$x = C\ 9.0$', fontsize=13,color=smap(1))
ax4.text(4, 10 ** (2.42), r'$x = 0^{\circ}$', fontsize=13,color=smap(1))
ax4.text(42, 10 ** (2.83), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax5.text(4, 10 ** (2.42), r'$x = 0^{\circ}$', fontsize=13,color=smap(1))
ax5.text(30, 10 ** (2.76), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax6.text(4, 10 ** (2.42), r'$x = 0^{\circ}$', fontsize=13,color=smap(1))
ax6.text(35, 10 ** (2.75), r'$y$ = {:.1f}'.format(900), fontsize=13,color=smap(1))
ax2.plot(np.linspace(0,1e30,100),np.linspace(0,1e30,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax2.plot(np.linspace(0,1e4,100)*0+9e-6,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax3.plot(np.linspace(0,1e30,100),np.linspace(0,1e30,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax3.plot(np.linspace(0,1e4,100)*0+9e-6,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax5.plot(np.linspace(-200,1e30,100),np.linspace(-200,1e30,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax5.plot(np.linspace(0,1e4,100)*0+0,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax4.plot(np.linspace(-200,1e30,100),np.linspace(-200,1e30,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax4.plot(np.linspace(0,1e4,100)*0+0,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax6.plot(np.linspace(-200,1e30,100),np.linspace(-200,1e30,100)*0+900,linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax6.plot(np.linspace(0,1e4,100)*0+0,np.linspace(0,1e4,100),linestyle='--',alpha=1,linewidth=1.8,color=smap(1))
ax4.set_ylabel('$CME\ speed$ [km s$^{-1}$]',fontsize=20)
ax4.set_xlabel('Longitude[Deg]',fontsize=20)
ax5.set_xlabel('Longitude[Deg]',fontsize=20)
ax6.set_xlabel('Longitude[Deg]',fontsize=20)

ax2.set_title('Multiple ARs',y=1.1, fontsize=30)
ax2.set_xlabel('$F_{sxr}$ [W m$^{-2}$]',fontsize=20)
ax3.set_title('Outside of ARs', y=1.1,fontsize=30)
ax3.set_xlabel('$F_{sxr}$ [W m$^{-2}$]',fontsize=20)
ax10.set_ylabel('Count Rate [%]', fontsize=20)

ax1.text(0.01, 1.01, r'$(a)$', transform=ax1.transAxes, color='black', fontsize=25)
ax2.text(0.01, 1.01, r'$(b)$', transform=ax2.transAxes, color='black', fontsize=25)
ax3.text(0.01, 1.01, r'$(c)$', transform=ax3.transAxes, color='black', fontsize=25)
ax4.text(0.01, 1.01, r'$(d)$', transform=ax4.transAxes, color='black', fontsize=25)
ax5.text(0.01, 1.01, r'$(e)$', transform=ax5.transAxes, color='black', fontsize=25)
ax6.text(0.01, 1.01, r'$(f)$', transform=ax6.transAxes, color='black', fontsize=25)

ax10.text(0.01, 1.01, r'$(g)$', transform=ax10.transAxes, color='black', fontsize=25)
ax11.text(0.01, 1.01, r'$(h)$', transform=ax11.transAxes, color='black', fontsize=25)
ax12.text(0.01, 1.01, r'$(i)$', transform=ax12.transAxes, color='black', fontsize=25)

ax1.tick_params(axis='both', labelsize=20)
ax2.tick_params(axis='both', labelsize=20)
ax3.tick_params(axis='both', labelsize=20)
ax4.tick_params(axis='both', labelsize=20)
ax5.tick_params(axis='both', labelsize=20)
ax6.tick_params(axis='both', labelsize=20)

ax10.tick_params(axis='both', labelsize=20)
ax11.tick_params(axis='both', labelsize=20)
ax12.tick_params(axis='both', labelsize=20)


ax1.scatter([],[],marker='o',s=60,alpha=0.7,color=cmap(5),label='Halo (No SEP)',facecolor='none')
ax1.scatter([],[],marker='o',s=60,alpha=1,color=cmap(1),label='Halo (SEP)',facecolor='none')
ax1.legend(fontsize=14)

plt.show()