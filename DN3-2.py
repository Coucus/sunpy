import matplotlib.colors
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import astropy.units as u
from astropy.coordinates import SkyCoord
import sunpy.map
import matplotlib.patches as patches
import numpy as np
from sunpy.map import Map
import matplotlib as mpl
from scipy import signal
from waveletFunctions import wavelet, wave_signif
from matplotlib.colors import LinearSegmentedColormap
import scipy.io as spio
cmap = mpl.cm.get_cmap("viridis", 10)
smap = mpl.cm.get_cmap("spring", 10)
amap = mpl.cm.get_cmap("cool", 15)
tmap = mpl.cm.get_cmap("winter", 10)
rmap = mpl.cm.get_cmap("Reds", 10)
rmap1 = mpl.cm.get_cmap("RdPu", 10)
bmap = mpl.cm.get_cmap("Blues", 10)
arcsecs = u.def_unit('arcsecs', u.arcsec)
# 启用自定义单位
u.add_enabled_units([arcsecs])
Iris1330 = spio.readsav('/Users/duan/Desktop/数据/sligfig4_sup/maps_1330.sav')
Iris13302 = spio.readsav('/Users/duan/Desktop/数据/sligfig4_sup/maps_13302.sav')

inten1=spio.readsav('/Users/duan/Desktop/数据/sligfig4_sup/inten_n21.sav')
inten2=spio.readsav('/Users/duan/Desktop/数据/sligfig4_sup/inten_n22.sav')
inten3=spio.readsav('/Users/duan/Desktop/数据//sligfig4_sup/inten_n23.sav')
inten4=spio.readsav('/Users/duan/Desktop/数据/sligfig4_sup/inten_n31.sav')
inten5=spio.readsav('/Users/duan/Desktop/数据/sligfig4_sup/inten_n32.sav')
inten6=spio.readsav('/Users/duan/Desktop/数据/sligfig4_sup/inten_n33.sav')
data4 =  spio.readsav('/Users/duan/Desktop/数据/liting_figure/fig3/ribbion1.sav')
fig = plt.figure(figsize=(21, 25),dpi=200)
ax1 = fig.add_axes([0.14, 0.78, 0.3, 0.2])
ax2 = fig.add_axes([0.14, 0.60, 0.3, 0.2])
ax3 = fig.add_axes([0.14, 0.42, 0.3, 0.2])
ax4 = fig.add_axes([0.50, 0.78, 0.3, 0.2])
ax5 = fig.add_axes([0.50, 0.60, 0.3, 0.2])
ax6 = fig.add_axes([0.50, 0.42, 0.3, 0.2])
ax7 =  fig.add_axes([0.14, 0.2, 0.3, 0.2])
ax8 = fig.add_axes([0.50, 0.2, 0.3, 0.2])
'''ax10 =  fig.add_axes([0.083, 0.29, 0.09, 0.07])
ax10.set_facecolor('none')
ax10.tick_params(axis='both', colors='white')  # 设置 X 轴和 Y 轴的刻度颜色为白色'''

# 设置刻度标签的颜色（可选）
'''ax10.xaxis.label.set_color('white')  # 设置 X 轴标签颜色
ax10.yaxis.label.set_color('white')  # 设置 Y 轴标签颜色
for spine in ax10.spines.values():
    spine.set_color('white')
ax10.plot(data1['sum'][1:5]/np.max(data1['sum'][1:5]),color='white',linewidth=3,alpha=0.9)
ax10.plot(data2['sum'][1:5]/np.max(data2['sum'][1:5]),color=amap(3),linewidth=3,alpha=0.9)
ax10.set_xticks([0,3])
ax10.set_ylabel('Intensity')
ax10.set_xticklabels(['09:47:09','09:47:11',])'''
ax1.imshow(np.log10(Iris13302['map_1330'][1]),vmin=0,vmax=3,cmap='euvi195')
ax2.imshow(np.log10(Iris13302['map_1330'][2]),vmin=0,vmax=3,cmap='euvi195')
ax3.imshow(np.log10(Iris13302['map_1330'][3]),vmin=0,vmax=3,cmap='euvi195')
ax4.imshow(np.log10(Iris1330['map_1330'][10]),vmin=0,vmax=3,cmap='euvi195')
#ax4.plot(data3['xx'],data3['yy'],color=amap(3),linewidth=5,alpha=1,linestyle='--')
ax5.imshow(np.log10(Iris1330['map_1330'][11]),vmin=0,vmax=3,cmap='euvi195')
ax6.imshow(np.log10(Iris1330['map_1330'][12]),vmin=0,vmax=3,cmap='euvi195')
'''ax7.imshow(np.log10(data4['slice'][:,450:630]),vmin=0,vmax=3,cmap='euvi195')
ax7.plot(np.linspace(60,120),24+0*np.linspace(60,180),color=bmap(6),linewidth=5,alpha=1,linestyle='--')
ax7.plot(np.linspace(60,120),12+0*np.linspace(60,180),color=bmap(3),linewidth=5,alpha=1,linestyle='--')
ax7.plot(np.linspace(94.5,95.5),np.linspace(12,24),color='white',linestyle='--',alpha=1,linewidth=3)
ax7.plot(np.linspace(77.5,78.5),np.linspace(12,24),color='white',linewidth=3,alpha=1,linestyle='--')
ax7.plot(np.linspace(69,71),np.linspace(12,24),color='white',linewidth=3,alpha=1,linestyle='--')
ax7.plot(np.linspace(82.5,83.5),np.linspace(12,24),color='white',linewidth=3,alpha=1,linestyle='--')
ax7.plot(77.5,12,color=rmap(5),marker='o',alpha=1,markersize=22,markerfacecolor='none',markeredgewidth=4)
ax7.plot(78.5,24,color=rmap(5),marker='o',alpha=1,markersize=22,markerfacecolor='none',markeredgewidth=4)
ax7.plot(69,12,color=rmap(5),marker='s',alpha=1,markersize=22,markerfacecolor='none',markeredgewidth=4)
ax7.plot(71,24,color=rmap(5),marker='s',alpha=1,markersize=22,markerfacecolor='none',markeredgewidth=4)
ax7.text(0.01 ,0.4, r'$1600-3300\ km\ s^{-1}$',transform=ax7.transAxes,color='white',fontsize=16)
ax7.set_aspect(3.3)
ax7.set_ylabel('Slice A-B (Mm)',fontsize=20)
ax7.set_xticks([34,103,172])
ax7.set_xticklabels(['09:47:00','09:48:00','09:49:00'],fontsize=20)
ax7.set_yticks([0,15/0.72])
ax7.set_yticklabels(['0','5',],fontsize=20)
ax7.set_xlabel('Time (UT since 2024/08/25 09:46:31)',fontsize=25)
ax8.set_xlabel('Time (UT since 2024/08/25 09:47:22)',fontsize=25)
ax8.plot(data4['slice'][24,510:570]/np.max(data4['slice'][24,510:570]),color=bmap(6),linewidth=2,alpha=1,marker='o',
         markersize=10,label='L1')
ax8.plot(data4['slice'][12,510:570]/np.max(data4['slice'][12,510:570]),color=bmap(3),linewidth=2,alpha=1,marker='^',
         markersize=10,label='L2')
ax8.legend(fontsize=18)
ax8.plot(9,data4['slice'][12,519]/np.max(data4['slice'][12,510:570]),color=rmap(5),markeredgewidth=4,alpha=1,marker='s',markerfacecolor='none',markersize=22)
ax8.plot(11,data4['slice'][24,521]/np.max(data4['slice'][24,510:570]),color=rmap(5),markeredgewidth=4,alpha=1,marker='s',markerfacecolor='none',markersize=22)
ax8.plot(17,data4['slice'][12,527]/np.max(data4['slice'][12,510:570]),color=rmap(5),markeredgewidth=4,alpha=1,marker='o',markerfacecolor='none',markersize=22)
ax8.plot(18,data4['slice'][24,528]/np.max(data4['slice'][24,510:570]),color=rmap(5),markeredgewidth=4,alpha=1,marker='o',markerfacecolor='none',markersize=22)
ax8.tick_params(axis='y', labelsize=20)
ax8.set_ylabel('Normalized Intensity',fontsize=20)
ax8.grid(True,alpha=0.5)
ax8.set_xticks([0,34])
ax8.set_xticklabels(['09:47:22','09:47:52'],fontsize=20)'''
rect1 = patches.Rectangle((25.33, 9.33), 4.67, 7, linewidth=3, edgecolor=(146/255,117/255,155/255), facecolor='none')
rect2 = patches.Rectangle((33, 10.33), 4.67, 7, linewidth=3, edgecolor=amap(3), facecolor='none')
rect3 = patches.Rectangle((41, 13), 4.67, 7, linewidth=3, edgecolor=(242/255,183/255,73/255), facecolor='none')
ax3.add_patch(rect1)
ax3.add_patch(rect2)
ax3.add_patch(rect3)
rect4 = patches.Rectangle((21.67, 10), 4.67, 7, linewidth=3, edgecolor=(146/255,117/255,155/255), facecolor='none')
rect5 = patches.Rectangle((26.67, 11), 4.67, 7, linewidth=3, edgecolor=amap(3), facecolor='none')
rect6 = patches.Rectangle((30.67, 11), 4.67, 7, linewidth=3, edgecolor=(242/255,183/255,73/255), facecolor='none')
ax6.add_patch(rect4)
ax6.add_patch(rect5)
ax6.add_patch(rect6)

ax1.annotate('', xy=(28, 15), xytext=(28,16),
            arrowprops=dict(facecolor=(146/255,117/255,155/255), edgecolor=(146/255,117/255,155/255),
                             linewidth=3,alpha=1))
ax2.annotate('', xy=(35, 15), xytext=(35, 16),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                             linewidth=3,alpha=1))
ax1.plot([28, 28], [24, 17], linestyle='-', color=(146/255,117/255,155/255), linewidth=4,alpha=1)
ax1.text(0.5 ,0.85, r'$K11$',transform=ax1.transAxes,color=(146/255,117/255,155/255),fontsize=20)
ax2.text(0.6 ,0.85, r'$K12$',transform=ax2.transAxes,color=amap(3),fontsize=20)
ax3.text(0.76 ,0.9, r'$K13$',transform=ax3.transAxes,color=(242/255,183/255,73/255),fontsize=20)

ax4.text(0.39 ,0.8, r'$K14$',transform=ax4.transAxes,color=(146/255,117/255,155/255),fontsize=20)
ax5.text(0.5 ,0.82, r'$K15$',transform=ax5.transAxes,color=amap(3),fontsize=20)
ax6.text(0.58 ,0.85, r'$K16$',transform=ax6.transAxes,color=(242/255,183/255,73/255),fontsize=20)
#ax7.text(0.7 ,0.6, r'$L1$',transform=ax7.transAxes,color=bmap(6),fontsize=30)
#ax7.text(0.25 ,0.3, r'$L2$',transform=ax7.transAxes,color=bmap(3),fontsize=30)

ax2.plot([35, 35], [24, 17], linestyle='-', color=amap(3), linewidth=4,alpha=1)
ax3.plot([43, 43], [27, 20], linestyle='-', color=(242/255,183/255,73/255), linewidth=4,alpha=1)
ax3.plot([28, 28], [24, 16], linestyle='--', color=(146/255,117/255,155/255), linewidth=4,alpha=0.5)
ax3.plot([35, 35], [24, 17], linestyle='--', color=amap(3), linewidth=4,alpha=0.5)
ax3.annotate('', xy=(28, 17), xytext=(28, 18),
            arrowprops=dict(facecolor=(146/255,117/255,155/255), edgecolor=(146/255,117/255,155/255),
                             linewidth=3,alpha=0.5))
ax3.annotate('', xy=(35, 18), xytext=(35, 19),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                            linewidth=3,alpha=0.5))
ax3.annotate('', xy=(43, 20), xytext=(43, 21),
            arrowprops=dict(facecolor=(242/255,183/255,73/255), edgecolor=(242/255,183/255,73/255),
                             linewidth=3,alpha=1))
ax4.plot([23, 23], [23, 15], linestyle='-', color=(146/255,117/255,155/255), linewidth=4,alpha=1)
ax5.plot([29, 29], [24, 17], linestyle='-', color=amap(3), linewidth=4,alpha=1)
ax6.plot([33, 33], [25, 19], linestyle='-', color=(242/255,183/255,73/255), linewidth=4,alpha=1)
ax6.plot([23, 23], [25, 18], linestyle='--', color=(146/255,117/255,155/255), linewidth=4,alpha=0.5)
ax6.plot([29, 29], [26, 20], linestyle='--', color=amap(3), linewidth=4,alpha=0.5 )
ax4.annotate('', xy=(23, 15), xytext=(23, 16),
            arrowprops=dict(facecolor=(146/255,117/255,155/255), edgecolor=(146/255,117/255,155/255),
                             linewidth=3,alpha=1))
ax5.annotate('', xy=(29, 17), xytext=(29, 18),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                            linewidth=3,alpha=1))
ax6.annotate('', xy=(33, 18), xytext=(33, 19),
            arrowprops=dict(facecolor=(242/255,183/255,73/255), edgecolor=(242/255,183/255,73/255),
                             linewidth=3,alpha=1))
ax6.annotate('', xy=(23, 17), xytext=(23, 18),
            arrowprops=dict(facecolor=(146/255,117/255,155/255), edgecolor=(146/255,117/255,155/255),
                             linewidth=3,alpha=0.5))
ax6.annotate('', xy=(29, 18), xytext=(29, 19),
            arrowprops=dict(facecolor=amap(3), edgecolor=amap(3),
                            linewidth=3,alpha=0.5))


ax1.invert_yaxis()
ax2.invert_yaxis()
ax3.invert_yaxis()
ax4.invert_yaxis()
ax5.invert_yaxis()
ax6.invert_yaxis()
ax7.invert_yaxis()
ax1.set_ylabel('Solar Y',fontsize=25)
ax2.set_ylabel('Solar Y',fontsize=25)
ax3.set_ylabel('Solar Y',fontsize=25)
ax3.set_xlabel('Solar X',fontsize=25)
ax6.set_xlabel('Solar X',fontsize=25)
ax1.set_xticks([0,15,30,45])
ax1.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax1.set_yticks([5,20])
ax1.set_yticklabels(['-170"','-165"'],fontsize=20)
ax2.set_xticks([0,15,30,45])
ax2.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax2.set_yticks([5,20])
ax2.set_yticklabels(['-170"','-165"'],fontsize=20)
ax3.set_xticks([0,15,30,45])
ax3.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax3.set_yticks([5,20])
ax3.set_yticklabels(['-170"','-165"'],fontsize=20)
ax4.set_xticks([0,15,30,45])
ax4.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax4.set_yticks([5,20])
ax4.set_yticklabels([' ',' '],fontsize=20)
ax5.set_xticks([0,15,30,45])
ax5.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax5.set_yticks([5,20])
ax5.set_yticklabels([' ',' '],fontsize=20)
ax6.set_xticks([0,15,30,45])
ax6.set_xticklabels(['285"','290"','295"','300"'],fontsize=20)
ax6.set_yticks([5,20])
ax6.set_yticklabels([' ',' '],fontsize=20)

ax1.text(0.05 ,0.9, r'$09:48:06.737$ UT',transform=ax1.transAxes,color='white',fontsize=18)
ax2.text(0.05 ,0.9, r'$09:48:07.604$ UT',transform=ax2.transAxes,color='white',fontsize=18)
ax3.text(0.05 ,0.9, r'$09:48:08.433$ UT',transform=ax3.transAxes,color='white',fontsize=18)
ax4.text(0.05 ,0.9, r'$09:48:12.726$ UT',transform=ax4.transAxes,color='white',fontsize=20)
ax5.text(0.05 ,0.9, r'$09:48:13.596$ UT',transform=ax5.transAxes,color='white',fontsize=20)
ax6.text(0.05 ,0.9, r'$09:48:14.456$ UT',transform=ax6.transAxes,color='white',fontsize=20)

ax1.text(0.0 ,1.04, r'$A1$',transform=ax1.transAxes,color='black',fontsize=30)
ax2.text(0.0 ,1.04, r'$A2$',transform=ax2.transAxes,color='black',fontsize=30)
ax3.text(0.0 ,1.04, r'$A3$',transform=ax3.transAxes,color='black',fontsize=30)
ax4.text(0.0 ,1.04, r'$B1$',transform=ax4.transAxes,color='black',fontsize=30)
ax5.text(0.0 ,1.04, r'$B2$',transform=ax5.transAxes,color='black',fontsize=30)
ax6.text(0.0 ,1.04, r'$B3$',transform=ax6.transAxes,color='black',fontsize=30)
ax7.text(0.0 ,1.04, r'$A4$',transform=ax7.transAxes,color='black',fontsize=30)
ax8.text(0.0 ,1.04, r'$B4$',transform=ax8.transAxes,color='black',fontsize=30)


ax7.plot(inten1['sum'][1:9]/np.max(inten1['sum'][1:9]),marker='o',color=(146/255,117/255,155/255),markersize=10,linewidth=2,label='K3')
ax7.plot(inten2['sum'][1:9]/np.max(inten2['sum'][1:9]),marker='s',color=amap(3),markersize=10,linewidth=2,label='K4')
ax7.plot(inten3['sum'][1:9]/np.max(inten3['sum'][1:9]),marker='^',color=(242/255,183/255,73/255),markersize=10,linewidth=2,label='K5')
ax7.invert_yaxis()
ax7.set_ylabel('Normalized Intensity',fontsize=25)
ax7.tick_params(labelsize=20)
ax7.set_xticks([0,3,6])
ax7.grid(True,alpha=0.4)
ax7.set_xlabel('Time(since 09:48:04UT)',fontsize=25)
ax7.set_xticklabels(['09:48:04','09:48:06','09:48:09'],fontsize=20)
ax7.text(0.3 ,0.7, r'$K11$',transform=ax7.transAxes,color=(146/255,117/255,155/255),fontsize=30)
ax7.text(0.56 ,0.7, r'$K12$',transform=ax7.transAxes,color=amap(3),fontsize=30)
ax7.text(0.15 ,0.85, r'$K13$',transform=ax7.transAxes,color=(242/255,183/255,73/255),fontsize=30)
ax7.text(0.4 ,0.15, r'$V_{K11\to K12}=1100\pm280\ km\ s^{-1}$',transform=ax7.transAxes,color='black',fontsize=18)
ax7.text(0.37 ,0.05, r'$V_{K12\to K13}=2300\pm550\ km\ s^{-1}$',transform=ax7.transAxes,color='black',fontsize=18)
ax8.plot(inten4['sum'][1:8]/np.max(inten4['sum'][1:8]),marker='o',color=(146/255,117/255,155/255),markersize=10,linewidth=2,label='K6')
ax8.plot(inten5['sum'][1:8]/np.max(inten5['sum'][1:8]),marker='s',color=amap(3),markersize=10,linewidth=2,label='K7')
ax8.plot(inten6['sum'][1:8]/np.max(inten6['sum'][1:8]),marker='^',color=(242/255,183/255,73/255),markersize=10,linewidth=2,label='K8')

ax8.set_ylabel(' ',fontsize=25)
ax8.tick_params(labelsize=20)
ax8.set_xticks([0,3,6])

ax8.grid(True,alpha=0.4)
ax8.set_xlabel('Time(since 09:48:11 UT)',fontsize=25)
ax8.set_xticklabels(['09:48:11','09:48:14','09:48:16'],fontsize=20)
ax8.text(0.25 ,0.8, r'$K14$',transform=ax8.transAxes,color=(146/255,117/255,155/255),fontsize=30)
ax8.text(0.49 ,0.8, r'$K15$',transform=ax8.transAxes,color=amap(3),fontsize=30)
ax8.text(0.66 ,0.7, r'$K16$',transform=ax8.transAxes,color=(242/255,183/255,73/255),fontsize=30)
ax8.text(0.42 ,0.12, r'$V_{K14\to K15}=460\pm180\ km\ s^{-1}$',transform=ax8.transAxes,color='black',fontsize=18)
ax8.text(0.4 ,0.02, r'$V_{K15\to K16}=1100\pm550\ km\ s^{-1}$',transform=ax8.transAxes,color='black',fontsize=18)
ax1.tick_params(axis='both', which='major', length=5,width=2)
ax2.tick_params(axis='both', which='major', length=5,width=2)
ax3.tick_params(axis='both', which='major', length=5,width=2)
ax4.tick_params(axis='both', which='major', length=5,width=2)
ax5.tick_params(axis='both', which='major', length=5,width=2)
ax6.tick_params(axis='both', which='major', length=5,width=2)
ax7.tick_params(axis='both', which='major', length=5,width=2)
ax8.tick_params(axis='both', which='major', length=5,width=2)
ax2.arrow(31, 9, 8, 1, head_width=1, head_length=1, fc='white', ec='white',width=0.4,alpha=0.8,)
ax5.arrow(26, 9, 8, 1, head_width=1, head_length=1, fc='white', ec='white',width=0.4,alpha=0.8,)
plt.show()