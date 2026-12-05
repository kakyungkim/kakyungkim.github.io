"""Plot gene ranks for the GIW 2026 talk from the public velocity-reliability-map results."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
import pandas as pd

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('results',type=Path)
parser.add_argument('output',type=Path)
args=parser.parse_args()

def read(name):
    d=pd.read_csv(args.results/name,index_col=0)
    if 'fit_likelihood' in d:
        d=d.loc[d.fit_likelihood.notna()]
    d.index=d.index.str.upper()
    return d.loc[~d.index.duplicated()]

a=read('multivelo_genes.csv')
b=read('multivelovae_genes.csv')
genes=a.index.intersection(b.index)
a,b=a.loc[genes],b.loc[genes]
proxy=(1/b.vae_alpha_c.clip(lower=1e-6)-1/b.vae_alpha.clip(lower=1e-6)).abs()
panels=[(a.fit_alpha,b.vae_alpha),(a.fit_t_sw1,proxy)]
assert len(genes)==538
assert all(x.notna().all() and y.notna().all() for x,y in panels)
rs=[x.corr(y,method='spearman') for x,y in panels]
assert [round(r,3) for r in rs]==[.882,.364]
for lang in ['kr','en']:
    ko=lang=='kr'
    font=Path.home()/'Library/Fonts/Pretendard-Regular.ttf'
    if font.is_file():
        font_manager.fontManager.addfont(font)
        plt.rcParams['font.family']=font_manager.FontProperties(fname=font).get_name()
    fig,axes=plt.subplots(1,2,figsize=(9.4,4.65))
    fig.subplots_adjust(left=.10,right=.98,top=.83,bottom=.18,wspace=.23)
    for ax,(x,y),color,title,r in zip(axes,panels,['#43758A','#B15E3C'],
        ['전사율','전사 전 준비 구간'] if ko else ['Transcription rate','Priming interval'],rs):
        ax.plot([0,538],[0,538],color='#afbbc0',lw=1,ls='--',zorder=0)
        ax.scatter(x.rank(),y.rank(),s=12,color=color,alpha=.53,linewidth=0)
        ax.set(xlim=(-6,545),ylim=(-6,545),xticks=[1,150,300,450,538],yticks=[1,150,300,450,538],aspect='equal')
        ax.set_title(f'{title}   ρ = {r:.3f}',fontsize=14,pad=12)
        ax.set_xlabel('MultiVelo 유전자 순위' if ko else 'Gene rank in MultiVelo')
        ax.spines[['top','right']].set_visible(False)
    axes[0].set_ylabel('MultiVeloVAE 유전자 순위' if ko else 'Gene rank in MultiVeloVAE')
    fig.savefig(args.output/f'gene-ranks-{lang}.png',dpi=170,facecolor='white')
    plt.close(fig)
