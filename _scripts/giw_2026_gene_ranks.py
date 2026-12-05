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


def label(fig, x, y, value, size, color='#1c3537', weight='normal'):
    fig.text(x, y, value, va='center', fontsize=size, color=color, weight=weight)


def study_overview(lang):
    ko = lang == 'kr'
    fig = plt.figure(figsize=(12, 6.3), facecolor='#f8f7f2')
    label(fig, .055, .93, 'AutoBioX    /    GIW 2026', 14, '#526d6c')
    label(fig, .055, .815, '단일세포에서 추정한 전사율과 시간차' if ko else
          'What can RNA velocity tell us about timing?', 33, weight='bold')
    label(fig, .055, .721, '같은 세포의 염색질 접근성과 RNA로 어디까지 알 수 있을까?' if ko else
          'Paired chromatin and RNA measurements in human blood stem and progenitor cells', 16)
    ax = fig.add_axes([.06, .32, .37, .25])
    ax.set(xlim=(0, 1), ylim=(0, 1.12))
    ax.axis('off')
    t = np.linspace(0, 1, 250)
    for onset, height, color in [(0.20, .95, '#318079'), (.55, .64, '#ad573f')]:
        curve = height * (1 - np.exp(-5.4 * np.maximum(t - onset, 0)))
        ax.plot(t, curve, color=color, lw=3.6)
        ax.vlines(onset, -.01, .19, color=color, lw=1, linestyles='dashed')
    ax.annotate('', xy=(.55, .13), xytext=(.20, .13),
                arrowprops=dict(arrowstyle='<->', lw=1.4, color='#334c4d'))
    ax.text(.374, .17, '시간차' if ko else 'lag', ha='center', fontsize=13)
    label(fig, .06, .603, '염색질 접근성' if ko else 'Chromatin accessibility', 15, '#28746d', 'bold')
    label(fig, .06, .273, '전사 활성' if ko else 'Transcriptional activity', 15, '#a74f38', 'bold')
    label(fig, .06, .216, '모델 개념도  /  가로축은 진행 순서' if ko else
          'Schematic  /  horizontal axis shows progression', 12, '#526d6c')
    items = [('모델 비교', '같은 유전자의 순위가 유지되는가?'), ('세포 짝 섞기', 'RNA와 염색질의 짝이 중요한가?'),
             ('다른 조직', '다른 자료에서도 같은 경향인가?'), ('독립 실험', '실측 RNA 합성 속도와 맞는가?')] if ko else [
             ('Across models', 'Do genes keep their ranks?'), ('Shuffle pairs', 'Does cell pairing matter?'),
             ('Across tissues', 'Does the pattern recur?'), ('Independent assay', 'Do estimates track RNA synthesis?')]
    for i, (method, question) in enumerate(items):
        y = .60 - i * .095
        label(fig, .478, y, method, 15 if ko else 13, '#245d60', 'bold')
        label(fig, .67, y, question, 15 if ko else 12.6)
    fig.add_artist(plt.Line2D([.055,.945],[.165,.165], transform=fig.transFigure, color='#a4b5ae',lw=1))
    label(fig, .055, .088, '전사율 순위는 모델 간에 비슷했고, 시간차 순위는 정의와 모델에 따라 달라졌습니다.' if ko else
          'Gene rankings agreed more closely for transcription rate than for the estimated lag.', 17, weight='bold')
    fig.savefig(args.output / f'study-overview-{lang}.png', dpi=140)
    plt.close(fig)


def synthesis_check(lang, results):
    ko = lang == 'kr'
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 5.1), sharex=True)
    fig.subplots_adjust(left=.19, right=.97, bottom=.19, top=.69, wspace=.24)
    label(fig, .045, .925, 'K562 실험에서 측정한 RNA 합성 속도와의 비교' if ko else
          'How closely do estimates track RNA synthesis in K562?', 24, weight='bold')
    label(fig, .045, .82, '점은 순위 상관계수, 선은 95% 신뢰구간' if ko else
          'Dots show Spearman rank correlations and lines show 95% confidence intervals', 15)
    for ax, (variant, source, geo) in zip(axes, [('primary', 'todorovski', 'GSE229305'),
                                                  ('protein_coding_only', 'schwalb', 'GSE75792')]):
        data = results.loc[(results.variant == variant) & (results.source == source) &
                           (results.stratum == 'non_HK')].set_index('method')
        mv = data.loc['multivelo']
        vae = data.loc['multivelovae']
        assert mv.n == vae.n and mv.rho_abund_synth == vae.rho_abund_synth
        for y, row, estimate, lo, hi, color in [
            (2, mv, 'rho_alpha_synth', 'a_lo', 'a_hi', '#327678'),
            (1, vae, 'rho_alpha_synth', 'a_lo', 'a_hi', '#477497'),
            (0, mv, 'rho_abund_synth', 'b_lo', 'b_hi', '#ab563d')]:
            val = row[estimate]
            ax.hlines(y, row[lo], row[hi], color=color, lw=2.3)
            ax.scatter(val, y, s=69, color=color, zorder=3)
            ax.text(val, y+.16, f'{val:.3f}', ha='center', fontsize=12)
        ax.set_title(f'{geo}   /   n = {int(mv.n)}', fontsize=15, loc='left', pad=14)
        ax.set(ylim=(-.55,2.58), xlim=(0,.61), xticks=[0,.2,.4,.6], yticks=[2,1,0])
        ax.grid(axis='x', color='#e0e5e2', lw=.9)
        ax.set_axisbelow(True)
        ax.spines[['left','right','top']].set_visible(False)
        ax.tick_params(axis='y',length=0)
    axes[0].set_yticklabels(['MultiVelo α', 'MultiVeloVAE α', 'RNA 발현량' if ko else 'RNA abundance'], fontsize=13)
    axes[1].tick_params(labelleft=False)
    label(fig, .19, .07, '기본 세포 기능 유지 유전자 제외  /  실험별로 동일한 유전자 비교' if ko else
          'Non-housekeeping genes  /  matched gene sets within each experiment', 13)
    fig.savefig(args.output / f'k562-synthesis-{lang}.png', dpi=145)
    plt.close(fig)


bold_font = Path.home() / 'Library/Fonts/Pretendard-Bold.ttf'
if bold_font.is_file():
    font_manager.fontManager.addfont(bold_font)
validation = pd.read_csv(args.results / 'external_rate_validation_schwalb_grch38_abundance.csv')
for lang in ('kr','en'):
    study_overview(lang)
    synthesis_check(lang, validation)
