"""Render the P-082 blog figures from the published poster and the cost analysis.

Usage: python _scripts/giw_pathology_figures.py PATH_TO_20260710_cost_of_substitution
"""
import argparse
import io
import json
import re
from pathlib import Path

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/images/posts/giw-pathology-poster"
POSTER = ROOT / "assets/decks/giw-pathology-poster/giw2026-p082-poster.pdf"
INK, MUTED, TEAL, RUST = "#193840", "#52686d", "#247678", "#ab5835"
PAPER, LINE = "#faf9f5", "#cbd5d1"


def canvas(heading, subtitle, height):
    fig = plt.figure(figsize=(9, height), facecolor=PAPER)
    fig.text(.055, .91, heading, fontsize=24, weight="bold", color=INK)
    fig.text(.056, .825, subtitle, fontsize=14, color=MUTED)
    return fig


def save(fig, slug, lang):
    fig.savefig(ASSETS / f"{slug}-{lang}.png", dpi=160, facecolor=PAPER)
    plt.close(fig)


def arrow(fig, start, end, width=1.8, color=MUTED):
    fig.add_artist(FancyArrowPatch(start, end, transform=fig.transFigure,
                                  arrowstyle="-|>", mutation_scale=15, lw=width, color=color))


def tissue(doc, ko):
    tr = lambda a, b: a if ko else b
    fig = canvas(tr("조직 슬라이드에서 분자 표지 점수까지", "From tissue slide to molecular score"),
                 tr("포스터 그림 1의 유방암 조직  ·  TCGA-A2-A04W", "Breast tissue from poster Figure 1  ·  TCGA-A2-A04W"), 5.05)
    def show_image(xref, rect):
        image = Image.open(io.BytesIO(doc.extract_image(xref)["image"]))
        ax = fig.add_axes(rect)
        ax.imshow(image)
        ax.axis("off")
    # Original embedded tissue images in the archived P-082 PDF.
    show_image(65, [.055,.32,.29,.36])
    for i, xref in enumerate([66, 67, 68, 69]):
        show_image(xref, [.395+(i%2)*.093,.49-(i//2)*.17,.088,.16])
    arrow(fig, (.322,.49),(.384,.49))
    arrow(fig, (.585,.49),(.652,.49))
    fig.text(.68,.59, "UNI v1", size=22, weight="bold", color=TEAL)
    fig.text(.68,.53,tr("타일별 특징 1,024개","1,024 features per tile"),size=14,color=INK)
    fig.text(.68,.398,"CLAM",size=22,weight="bold",color=TEAL)
    fig.text(.68,.338,tr("타일에 가중치를 주어 결합","Attention pooling"),size=14,color=INK)
    for x, text in [(.055,tr("H&E 조직 영상","H&E whole slide")),
                    (.395,tr("20배 조직 타일","20× tissue tiles")),
                    (.68,tr("분자 표지 예측","Marker prediction"))]:
        fig.text(x,.21,text,size=17,weight="bold",color=INK)
    fig.text(.055,.08,tr("조직 영역에서 256 × 256 픽셀씩 추출  ·  슬라이드당 최대 5,000개",
                          "256 × 256 pixels per tile  ·  Up to 5,000 tissue tiles per slide"),size=14,color=MUTED)
    return fig


def evidence(text, ko):
    endpoints = [
        ("두경부암 HPV","Head & neck HPV",r"Head and neck HPV · AUROC [\d.]+ · (\d+) positives"),
        ("위암 MSI-H","Gastric MSI-H",r"Gastric MSI-H (\d+) ·"),
        ("두경부암 EGFR 증폭","Head & neck EGFR amp.",r"H&N EGFR amp (\d+)"),
        ("폐암 EGFR 활성 변이","Lung EGFR activating",r"Lung EGFR (\d+) ·"),
        ("폐암 KRAS G12C","Lung KRAS G12C",r"KRAS-G12C (\d+)"),
        ("위암 ERBB2 증폭","Gastric ERBB2 amp.",r"Gastric ERBB2 (\d+) ·"),
        ("위암 EBV","Gastric EBV",r"Gastric EBV (\d+)")]
    cutoff = int(re.search(r"eligibility threshold = (\d+)",text).group(1))
    fig = canvas("독립 평가 기관에서 확보한 양성 환자" if ko else "Positive cases at held-out institutions",
                 "예측을 미리 확정한 후보 7개  ·  양성 대조군 제외" if ko else
                 "Seven candidates with predictions locked before evaluation",5.8)
    ax = fig.add_axes([.32,.12,.60,.59],facecolor=PAPER)
    ax.axvline(cutoff,color=RUST,ls="--",lw=1.6)
    ax.text(cutoff,1.045, f"기준 {cutoff}명" if ko else f"Minimum {cutoff}",ha="center",
            transform=ax.get_xaxis_transform(),fontsize=13,color=RUST)
    for i, (kr,en,pattern) in enumerate(endpoints):
        n = int(re.search(pattern,text).group(1))
        shade = TEAL if n>=cutoff else "#8c9e9f"
        ax.hlines(i,0,n,lw=4,color=shade)
        ax.plot(n,i,"o",ms=8,color=shade)
        ax.text(n+.65,i,str(n),va="center",fontsize=14,weight="bold",color=INK,
                bbox=dict(facecolor=PAPER,edgecolor="none",pad=.2))
    ax.set(yticks=range(7),yticklabels=[r[0 if ko else 1] for r in endpoints],
           ylim=(6.55,-.55),xlim=(0,30),xticks=[0,10,20,30])
    ax.spines[:].set_visible(False)
    ax.tick_params(axis="both",length=0,labelsize=14,colors=INK,pad=7)
    return fig


def weighting(receptor, distances, ko):
    tr = lambda a, b: a if ko else b
    routes = receptor["confusion_true_to_pred"]["antiHER2"]
    n = sum(routes.values())
    fig = canvas(tr("같은 배정 오류에도 다른 비용을 준 이유","How the destination changes the cost"),
                 tr("수용체 검사 기준 항HER2군  ·  외부 유방암 자료 CPTAC-BRCA",
                    "Reference anti-HER2 group  ·  External CPTAC-BRCA cohort"),5.25)
    fig.text(.07,.48,str(n),size=45,color=INK,weight="bold")
    fig.text(.07,.38,tr("항HER2군 슬라이드","Anti-HER2 slides"),size=16,color=INK)
    fig.text(.40,.70,tr("영상 점수로 배정한 군","Image-based group"),size=14,color=MUTED)
    fig.text(.79,.70,tr("치료군 간 거리","Arm distance"),size=14,color=MUTED)
    terms = []
    for dest,key,y,color,label in [
            ("endocrine","endocrine__antiHER2",.55,TEAL,tr("내분비치료","Endocrine")),
            ("chemo","antiHER2__chemo",.32,RUST,tr("화학요법","Chemotherapy"))]:
        count = routes[dest]
        d = distances["axis_pair_distance"][key]["therapeutic_distance"]
        arrow(fig,(.25,.49),(.38,y+.02),color=color)
        fig.text(.40,y,f"{label}   {count}",size=19,color=color,weight="bold")
        fig.text(.80,y,f"{d:.3f}",size=20,color=INK)
        terms.append(f"{count} × {d:.3f}")
    cost = receptor["per_axis"]["antiHER2"]["mean_cost"]
    fig.text(.07,.11,tr("평균 대체 비용","Mean cost")+f"     ({' + '.join(terms)}) / {n}  ≈  {cost:.3f}",
             size=18,color=INK,weight="bold")
    return fig


def costs(reports, ko):
    fig = canvas("배정 규칙별 치료군 대체 비용" if ko else "Substitution costs under two routing rules",
                 "점은 슬라이드 평균, 선은 환자 단위 재표집 95% 신뢰구간" if ko else
                 "Slide means with 95% patient-cluster bootstrap intervals",5.65)
    ax = fig.add_axes([.23,.17,.70,.50],facecolor=PAPER)
    labels = ("항HER2","내분비치료","화학요법") if ko else ("Anti-HER2","Endocrine","Chemotherapy")
    for offset,report,color,marker,name in zip([-.16,.16],reports,[TEAL,RUST],["o","s"],
                                              ["수용체" if ko else "Receptor","PAM50"]):
        for i,key in enumerate(("antiHER2","endocrine","chemo")):
            row=report["per_axis"][key]
            v=row["mean_cost"]
            lo,hi=row["mean_cost_ci95_patient"]
            ax.errorbar(v,i+offset,xerr=[[v-lo],[hi-v]],fmt=marker,ms=8,capsize=4,lw=2.2,
                        color=color,label=name if i==0 else None)
            ax.text(hi+.015,i+offset,f"{v:.3f}",va="center",size=13,color=color)
    ax.set(yticks=range(3),yticklabels=labels,ylim=(2.48,-.48),xlim=(-.015,.90),xticks=[0,.2,.4,.6,.8])
    ax.xaxis.grid(color=LINE,lw=.7)
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,labelsize=14,colors=INK)
    ax.legend(loc="lower left",bbox_to_anchor=(0,1.01),ncol=2,fontsize=13,frameon=False)
    ax.set_xlabel("평균 대체 비용" if ko else "Mean substitution cost",fontsize=14,color=INK)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cost_dir",type=Path)
    args = parser.parse_args()
    for weight in ("Regular","Bold"):
        path=Path.home()/f"Library/Fonts/Pretendard-{weight}.ttf"
        if path.is_file():
            font_manager.fontManager.addfont(path)
    plt.rcParams["font.family"] = ["Pretendard","sans-serif"]
    reports=[json.loads((args.cost_dir/name).read_text()) for name in
             ("patient_routing_cost_receptor.json","patient_routing_cost.json")]
    distances=json.loads((args.cost_dir/"therapeutic_distance.json").read_text())
    with fitz.open(POSTER) as doc:
        for lang in ("kr","en"):
            ko=lang=="kr"
            save(tissue(doc,ko),"slide-model",lang)
            save(evidence(doc[0].get_text(),ko),"held-out-candidates",lang)
            save(weighting(reports[0],distances,ko),"cost-example",lang)
            save(costs(reports,ko),"routing-cost",lang)


if __name__ == "__main__":
    main()
