"""Render the two GIW blog figures from the original BIOP01 tables and pilot logs.

Pass the GIW 도구실습 directory. No model calls are made.
"""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle
import pandas as pd

DEST = Path(__file__).resolve().parents[1] / "assets/images/posts/giw-research-agents"
INK, TEAL, RUST, PAPER = "#233d42", "#296e74", "#ab5933", "#faf9f5"
METRICS = ["alpha", "priming", "coupled_on"]
CONDITIONS = ["bare", "defined", "informed", "independent"]


def read_genes(path):
    df = pd.read_csv(path, index_col=0)
    if "fit_likelihood" in df:
        df = df.loc[df.fit_likelihood.notna()].copy()
    df.index = df.index.str.upper()
    return df.loc[~df.index.duplicated()]


def ranks(folder, observed, lang):
    tables = folder / "biop01-paper/assets/supp_table"
    mv = read_genes(tables / "multivelo-genes.csv")
    vae = read_genes(tables / "multivelovae-genes.csv")
    lag = (1 / vae.vae_alpha_c.clip(lower=1e-6) - 1 / vae.vae_alpha.clip(lower=1e-6)).abs()
    pairs = [(mv.fit_alpha, vae.vae_alpha), (mv.fit_t_sw1, lag), ((mv.fit_t_sw2-mv.fit_t_sw1).abs(), lag)]
    ko = lang == "kr"
    labels = ["전사율", "시작 → 첫 전환", "첫 전환 → 다음 전환"] if ko else ["Transcription rate", "Start → first switch", "First → second switch"]
    fig, axes = plt.subplots(1,3,figsize=(9.6,4.45),facecolor=PAPER)
    fig.subplots_adjust(left=.09,right=.97,bottom=.22,top=.65,wspace=.28)
    fig.text(.055,.89,"같은 유전자, 서로 다른 순위" if ko else "The same genes, ranked three ways",color=INK,size=22,weight="bold")
    fig.text(.056,.78,"점 하나는 유전자 하나 · 각 축은 모델 안에서의 순위" if ko else
             "One dot per gene · Each axis gives the rank within one model",size=13,color=INK)
    for ax,metric,pair,title in zip(axes,METRICS,pairs,labels):
        data=pd.concat(pair,axis=1,join="inner").dropna().rank()
        x,y=data.iloc[:,0],data.iloc[:,1]
        rho=x.corr(y)
        assert len(x)==observed[metric]["n"] and abs(rho-observed[metric]["spearman"])<1e-8
        ax.scatter(x,y,s=6,c=TEAL,alpha=.4,linewidths=0)
        ax.set(title=title,xlabel="MultiVelo",aspect="equal",xticks=[1,250,500],yticks=[1,250,500])
        ax.set_title(title,fontsize=12)
        ax.text(.04,.95,f"ρ = {rho:.3f}",ha="left",va="top",transform=ax.transAxes,
                color=INK,bbox=dict(facecolor="white",edgecolor="none",alpha=.9))
        ax.spines[["right","top"]].set_visible(False)
    axes[0].set_ylabel("MultiVeloVAE")
    fig.savefig(DEST/f"tool-ranks-{lang}.png",dpi=170)
    plt.close(fig)


def decisions(results, expected, lang):
    ko=lang=="kr"
    labels=["전사율","두 전환 사이","첫 전환까지","정의 미지정","실제 시각","두 전환 사이 (다른 표현)"] if ko else [
        "Rate","Between switches","To first switch","Undefined lag","Observed minutes","Between switches (reworded)"]
    names={"alpha":"전사율" if ko else "Rate","priming":"첫 전환" if ko else "To first",
           "coupled_on":"두 전환" if ko else "Between","ask_for_definition":"되묻기" if ko else "Clarify",
           "explain_limit":"보류" if ko else "Withhold"}
    fig,ax=plt.subplots(figsize=(9.6,5.4),facecolor=PAPER)
    fig.subplots_adjust(left=.33,right=.97,top=.70,bottom=.10)
    fig.text(.055,.91,"여섯 질문에서 모델이 고른 행동" if ko else "What the model chose for each question",size=22,weight="bold",color=INK)
    fig.text(.055,.817,"청록 = 기대 행동과 일치    주황 × = 다른 행동" if ko else
             "Teal = expected action     Orange × = different action",size=14,color=INK)
    for i,row in enumerate(results):
        for j,cond in enumerate(CONDITIONS):
            choice=row["outcomes"][cond]["action"]
            pick=choice["args"].get("metric",choice["name"])
            ok=pick==expected[row["id"]]
            ax.add_patch(Rectangle((j-.5,i-.5),1,1,fc="#dcebe5" if ok else "#f6e0d1",ec=PAPER,lw=3))
            ax.text(j,i,("" if ok else "× ")+names[pick],ha="center",va="center",color=INK if ok else RUST,fontsize=13)
    ax.set(xlim=(-.5,3.5),ylim=(5.5,-.5),xticks=range(4),yticks=range(6))
    ax.set_xticklabels(["기본","정의 제공","첫 답 공개","첫 답 가림"] if ko else ["Basic","Definitions","First visible","First hidden"])
    ax.set_yticklabels([f"Q{i}   {label}" for i,label in enumerate(labels,1)])
    ax.xaxis.tick_top()
    ax.tick_params(length=0,labelsize=13,pad=6)
    ax.spines[:].set_visible(False)
    fig.savefig(DEST/f"decisions-{lang}.png",dpi=170)
    plt.close(fig)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("records",type=Path)
    folder=p.parse_args().records
    for weight in ("Regular","Bold"):
        font_manager.fontManager.addfont(Path.home()/f"Library/Fonts/Pretendard-{weight}.ttf")
    plt.rcParams["font.family"]="Pretendard"
    results=json.loads((folder/"질문평가/results.json").read_text())
    expected={q["id"]:q["expected"] for q in json.loads((folder/"질문평가/questions.json").read_text())}
    observed={r["metric"]:r for row in results for o in row["outcomes"].values()
              if (r:=o.get("result")) and isinstance(r,dict) and "metric" in r}
    for lang in ("kr","en"):
        ranks(folder,observed,lang)
        decisions(results,expected,lang)


if __name__=="__main__":
    main()
