# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo==0.26.1"]
# ///
import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import json
    from pathlib import Path
    import marimo as mo
    return Path, json, mo


@app.cell
def _(Path, json):
    source = json.loads(Path(__file__).with_name("counts.json").read_text())
    counts = source["counts"]
    names = source["labels"]
    return counts, names


@app.cell
def _(counts, mo):
    cutoff = mo.ui.slider(steps=sorted(map(int, counts)), value=3000, show_value=True, label="세포당 검출 유전자 수 하한")
    mo.vstack([mo.md("## BIOP01 · 세포 선별 기준에 따른 계통별 구성비"), cutoff])
    return (cutoff,)


@app.cell
def _(counts, cutoff):
    selected = counts[str(cutoff.value)]
    original = counts["0"]
    total = sum(selected)
    return original, selected, total


@app.cell
def _(mo, names, original, selected, total):
    fractions = [v * 100 / total for v in selected]
    _rows = []
    for _name, _n, _ref, _pct in zip(names, selected, original, fractions):
        _delta = _pct - 100 * _ref / sum(original)
        _rows.append(f"<tr><th>{_name}</th><td>{_n:,}</td><td><meter min='0' max='100' value='{_pct}'></meter> {_pct:.2f}%</td><td>{_delta:+.2f}%p</td></tr>")
    mo.vstack([mo.md(f"**{sum(original):,}개 중 {total:,}개** · {total/sum(original):.1%} 유지"),
               mo.Html("<table><thead><tr><th>기존 계통</th><th>세포 수</th><th>구성비</th><th>추가 선별 전과 차이</th></tr></thead><tbody>"+''.join(_rows)+"</tbody></table>"),
               mo.md("기존 전처리와 분류를 유지하고 집계만 바꿨습니다. 0은 추가 선별 전입니다. 이 비교로 적정 기준을 정할 수는 없습니다.")])
    return (fractions,)


if __name__ == "__main__":
    app.run()
