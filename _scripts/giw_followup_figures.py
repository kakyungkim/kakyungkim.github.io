"""Build the GIW companion figures from the aggregate study and exercise records."""
import argparse
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("records", type=Path, help="GIW 도구실습 folder")
parser.add_argument("images", type=Path, help="blog assets/images/posts")
args = parser.parse_args()
for weight in ("Regular", "Bold"):
    font = Path.home() / f"Library/Fonts/Pretendard-{weight}.ttf"
    if font.is_file():
        font_manager.fontManager.addfont(font)
        plt.rcParams["font.family"] = font_manager.FontProperties(fname=font).get_name()

def save(fig, slug, name):
    dest = args.images / slug
    dest.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest / name, dpi=145, facecolor=fig.get_facecolor())
    plt.close(fig)

data = json.loads((args.records / "BIOP02_환자별배정/results.json").read_text())
counts = data["patient_results"]["mean"]["counts"]
keys = ["endocrine", "antiHER2", "chemo"]
matrix = np.array([[counts[k].get(i, 0) for i in keys] for k in keys])
assert matrix.sum() == data["n_patients"]
report = (args.records / "질문평가/결과.md").read_text().splitlines()
def score_row(prefix):
    row, = [line for line in report if line.startswith("| " + prefix)]
    values = re.findall(r"(\d+)/(\d+)", row)
    assert len(values) == 4 and all(n == "6" for _, n in values)
    return [int(v) for v, _ in values]

actions = score_row("기대한 행동과 인자")
answers = score_row("계산 결과 또는 설명")
blue, rust, ink = "#306b78", "#a35437", "#223a40"
for lang in ("kr", "en"):
    ko = lang == "kr"
    labels = ["내분비치료", "항HER2", "화학요법"] if ko else ["Endocrine", "Anti-HER2", "Chemotherapy"]
    fig = plt.figure(figsize=(10.0, 6.2), facecolor="#faf9f6")
    fig.text(.055,.89,"수용체 검사 기준군과 영상 예측 배정 비교" if ko else
             "Reference receptor groups and image-based assignment", size=23, weight="bold", color=ink)
    fig.text(.055,.81, f'CPTAC-BRCA   /   {data["n_patients"]}명   /   환자별 평균 영상 점수' if ko else
             f'CPTAC-BRCA   /   {data["n_patients"]} patients   /   mean image score per patient',size=14,color=blue)
    ax = fig.add_axes([.23,.12,.71,.56])
    ax.imshow(matrix, cmap=LinearSegmentedColormap.from_list("teal",["#f0eee8",blue]),aspect="auto")
    ax.set_xticks(range(3),labels,fontsize=12)
    ax.set_yticks(range(3),labels,fontsize=12)
    ax.set_xlabel("영상 예측에 따른 배정" if ko else "Group from image prediction",fontsize=14)
    ax.set_ylabel("수용체 검사 기준군" if ko else "Reference receptor group",fontsize=14)
    for (row,col), n in np.ndenumerate(matrix):
        ax.text(col,row,str(n),ha="center",va="center",fontsize=23,weight="bold",color="white" if n>40 else ink)
    for spine in ax.spines.values(): spine.set_visible(False)
    save(fig,"giw-pathology-poster",f"routing-{lang}.png")

    fig, ax = plt.subplots(figsize=(10,5.5),facecolor="#faf9f6")
    fig.subplots_adjust(left=.25,right=.92,top=.67,bottom=.14)
    fig.text(.045,.88,"조건별 행동 선택과 설명까지 맞힌 문항 수" if ko else
             "Correct actions and correct explanations by condition",size=25,weight="bold",color=ink)
    fig.text(.045,.79,"GPT-4o-mini  /  한국어 질문 6개  /  조건별 1회 실행" if ko else
             "GPT-4o-mini  /  six questions in Korean  /  one run per condition",size=15,color=blue)
    y = np.arange(4)
    for offset, series, color, label in [
        (-.17, actions, blue, "행동과 인자" if ko else "Action and arguments"),
        (.17, answers, rust, "계산 또는 설명까지" if ko else "Including result or explanation")]:
        ax.barh(y+offset, series, height=.26, color=color, label=label)
        for pos, value in zip(y+offset,series): ax.text(value+.07,pos,str(value),va="center",color=color,fontsize=12)
    ax.set(yticks=y, xlim=(0,6.55), xticks=range(7))
    ax.set_yticklabels(["기본 설명", "정의 제공", "첫 답을 보고 검토", "독립 검토"] if ko else
                       ["Basic description", "Definitions provided", "Review sees first answer", "Independent review"],fontsize=13)
    ax.invert_yaxis()
    ax.spines[["top","right","left"]].set_visible(False)
    ax.set_facecolor("#faf9f6")
    ax.legend(loc="lower left",bbox_to_anchor=(0,1.0),ncol=2,frameon=False,fontsize=12)
    ax.set_xlabel("맞힌 문항 수" if ko else "Questions answered correctly")
    save(fig,"giw-research-agents",f"questions-{lang}.png")
