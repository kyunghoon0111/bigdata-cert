# -*- coding: utf-8 -*-
"""
gen_t3.py  --  T3 통계검정 올인원 노트북 생성기
생성 파일: notebooks/T3-통계검정.ipynb

실행: python scripts/gen_t3.py
"""

import json, os, pathlib

# ── helpers ──────────────────────────────────────────────────────
def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": [text]}

def code(text):
    return {"cell_type": "code", "execution_count": None,
            "metadata": {}, "outputs": [], "source": [text]}

def notebook(cells):
    return {
        "nbformat": 4, "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {"display_name": "Python 3",
                           "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.9.0"}},
        "cells": cells}

def save(path, nb):
    pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)

DATA = "../data/synthetic"

# ── 정답 토글 ────────────────────────────────────────────────────
def answer_md(body):
    """<details> 접기 형태의 정답 마크다운 셀"""
    return md(
        "<details><summary><b>정답 보기</b></summary>\n\n"
        + body +
        "\n\n</details>"
    )

def answer_code(src):
    """정답 코드 셀 -- 위에 마크다운 토글 안내 + 코드"""
    return [
        md("<details><summary><b>정답 코드 보기</b></summary>\n\n```python\n"
           + src +
           "\n```\n\n</details>"),
        code(src)
    ]

# ================================================================
#  셀 생성
# ================================================================
def build_cells():
    cells = []

    # ────────────────────────────────────────────────────────────
    # TITLE & INTRO
    # ────────────────────────────────────────────────────────────
    cells.append(md(
        "# 빅데이터분석기사 실기 - 유형 3 통계검정 완전정복\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 배점 | 2문제 x 15점 = **30점** |\n"
        "| 권장 시간 | **25분** |\n"
        "| 핵심 라이브러리 | `scipy.stats`, `statsmodels` |\n"
        "| 출제 키워드 | 가설검정, 검정통계량, p-value, 귀무/대립가설, 유의수준 |\n\n"
        "---\n\n"
        "이 노트북 하나로 유형 3에 출제되는 **모든 검정**을 학습 -> 예제 -> 연습 -> 정답 확인까지 완료합니다.\n\n"
        "모든 코드 셀은 **독립 실행 가능**(self-contained)합니다. 어디서든 바로 실행하세요."
    ))

    # ────────────────────────────────────────────────────────────
    # 검정 선택 플로우차트
    # ────────────────────────────────────────────────────────────
    cells.append(md(
        "## 검정 선택 플로우차트 (시험장에서 가장 먼저 떠올려야 할 것!)\n\n"
        "```\n"
        "데이터 유형 판단\n"
        "|-- 수치형 vs 수치형 --> 상관분석 (Pearson / Spearman)\n"
        "|-- 수치형 (예측) --> 회귀분석 (OLS / Logit)\n"
        "|-- 범주형 vs 범주형 --> 카이제곱 검정\n"
        "+-- 범주형 vs 수치형 (그룹 비교)\n"
        "    |-- 2그룹\n"
        "    |   |-- 독립 --> 독립표본 t-검정 (or Mann-Whitney U)\n"
        "    |   +-- 대응(전후) --> 대응표본 t-검정 (or Wilcoxon)\n"
        "    +-- 3그룹+ --> ANOVA (or Kruskal-Wallis)\n"
        "```\n\n"
        "### 정규성 / 등분산 판단\n\n"
        "```\n"
        "정규성 검정 (Shapiro-Wilk)\n"
        "|-- p >= 0.05 --> 정규분포 가정 충족 --> 모수 검정 사용\n"
        "+-- p < 0.05 --> 정규분포 가정 불충족 --> 비모수 검정 사용\n"
        "\n"
        "등분산 검정 (Levene)\n"
        "|-- p >= 0.05 --> 등분산 가정 충족 --> equal_var=True\n"
        "+-- p < 0.05 --> 이분산 --> equal_var=False (Welch t-검정)\n"
        "```\n\n"
        "| 상황 | 모수 검정 | 비모수 대안 |\n"
        "|------|-----------|-------------|\n"
        "| 독립 2그룹 | 독립표본 t-검정 | Mann-Whitney U |\n"
        "| 대응(전후) | 대응표본 t-검정 | Wilcoxon 부호순위 |\n"
        "| 3그룹 이상 | 일원분산분석(ANOVA) | Kruskal-Wallis |\n"
    ))

    # ────────────────────────────────────────────────────────────
    # PART A: 사전 검정
    # ────────────────────────────────────────────────────────────
    cells.append(md("---\n# PART A: 사전 검정 (Pre-tests)"))

    # ── A-1: 정규성 검정 ──
    cells.append(md(
        "## 1. 정규성 검정 (Shapiro-Wilk)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 귀무가설 H0 | 데이터가 정규분포를 따른다 |\n"
        "| 대립가설 H1 | 데이터가 정규분포를 따르지 않는다 |\n"
        "| 판정 | p >= 0.05 이면 H0 채택 (정규 가정 충족) |\n"
        "| 함수 | `scipy.stats.shapiro(data)` |\n\n"
        "> **주의**: p > 0.05 = 정규, p < 0.05 = 비정규. 방향 헷갈리지 말 것!"
    ))

    cells.append(md("### 예제: 정규성 검정"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_normality_nonparam_v1.csv")\n'
        "print(df.head())\n"
        "print(f'shape: {df.shape}')\n"
        "print(f'groups: {df[\"group\"].unique()}')\n\n"
        "# 그룹별 정규성 검정\n"
        "for g in df['group'].unique():\n"
        "    data = df[df['group'] == g]['value']\n"
        "    stat, p = stats.shapiro(data)\n"
        "    result = '정규' if p >= 0.05 else '비정규'\n"
        "    print(f'Group {g}: stat={stat:.4f}, p={p:.4f} -> {result}')"
    ))

    cells.append(md("### 연습 A-1: 독립표본 데이터의 정규성을 검정하시오\n\n"
                     "`t3_ttest_independent_v1.csv`의 각 group별 score에 대해 Shapiro-Wilk 검정을 수행하고,\n"
                     "정규성 여부를 판단하시오."))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_independent_v1.csv")\n'
        "print(df.head())\n\n"
        "for g in df['group'].unique():\n"
        "    data = df[df['group'] == g]['score']\n"
        "    stat, p = stats.shapiro(data)\n"
        "    result = '정규' if p >= 0.05 else '비정규'\n"
        "    print(f'Group {g}: stat={stat:.4f}, p-value={p:.4f} -> {result}')"
    )

    # ── A-2: 등분산 검정 ──
    cells.append(md(
        "## 2. 등분산 검정 (Levene)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 귀무가설 H0 | 두 그룹의 분산이 같다 |\n"
        "| 대립가설 H1 | 두 그룹의 분산이 다르다 |\n"
        "| 판정 | p >= 0.05 이면 H0 채택 (등분산) |\n"
        "| 함수 | `scipy.stats.levene(a, b)` |\n\n"
        "> 등분산 여부에 따라 t-검정의 `equal_var` 파라미터 결정"
    ))

    cells.append(md("### 예제: 등분산 검정"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_independent_v1.csv")\n\n'
        "a = df[df['group'] == 'A']['score']\n"
        "b = df[df['group'] == 'B']['score']\n\n"
        "stat, p = stats.levene(a, b)\n"
        "print(f'Levene 검정: stat={stat:.4f}, p={p:.4f}')\n"
        "if p >= 0.05:\n"
        "    print('-> 등분산 가정 충족 (equal_var=True)')\n"
        "else:\n"
        "    print('-> 이분산 (equal_var=False, Welch t-검정 사용)')"
    ))

    cells.append(md("### 연습 A-2: ANOVA 데이터의 등분산 검정\n\n"
                     "`t3_anova_v1.csv`의 세 그룹(A, B, C)에 대해 Levene 등분산 검정을 수행하시오."))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_anova_v1.csv")\n\n'
        "a = df[df['group'] == 'A']['value']\n"
        "b = df[df['group'] == 'B']['value']\n"
        "c = df[df['group'] == 'C']['value']\n\n"
        "stat, p = stats.levene(a, b, c)\n"
        "print(f'Levene 검정: stat={stat:.4f}, p={p:.4f}')\n"
        "if p >= 0.05:\n"
        "    print('-> 등분산 가정 충족')\n"
        "else:\n"
        "    print('-> 이분산')"
    )

    # ────────────────────────────────────────────────────────────
    # PART B: 모수 검정
    # ────────────────────────────────────────────────────────────
    cells.append(md("---\n# PART B: 모수 검정 (Parametric Tests)"))

    # ── B-3: 독립표본 t-검정 ──
    cells.append(md(
        "## 3. 독립표본 t-검정 (Independent Two-sample t-test)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 귀무가설 H0 | 두 그룹의 평균이 같다 |\n"
        "| 대립가설 H1 | 두 그룹의 평균이 다르다 |\n"
        "| 전제 조건 | 정규성, 등분산(or Welch) |\n"
        "| 함수 | `scipy.stats.ttest_ind(a, b, equal_var=True/False)` |\n"
        "| 판정 | p < 0.05 이면 H0 기각 -> 평균 차이 유의 |\n\n"
        "> **시험 팁**: 등분산 검정 결과에 따라 `equal_var` 설정!"
    ))

    cells.append(md("### 예제: 독립표본 t-검정 (정규성 + 등분산 + t-검정 전체 과정)"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_independent_v1.csv")\n'
        "print(df.head())\n\n"
        "a = df[df['group'] == 'A']['score']\n"
        "b = df[df['group'] == 'B']['score']\n\n"
        "# 1단계: 정규성 검정\n"
        "print('=== 정규성 검정 (Shapiro-Wilk) ===')\n"
        "stat_a, p_a = stats.shapiro(a)\n"
        "stat_b, p_b = stats.shapiro(b)\n"
        "print(f'Group A: p={p_a:.4f} -> {\"정규\" if p_a >= 0.05 else \"비정규\"}')\n"
        "print(f'Group B: p={p_b:.4f} -> {\"정규\" if p_b >= 0.05 else \"비정규\"}')\n\n"
        "# 2단계: 등분산 검정\n"
        "print('\\n=== 등분산 검정 (Levene) ===')\n"
        "stat_l, p_l = stats.levene(a, b)\n"
        "print(f'p={p_l:.4f} -> {\"등분산\" if p_l >= 0.05 else \"이분산\"}')\n"
        "equal_var = p_l >= 0.05\n\n"
        "# 3단계: t-검정\n"
        "print('\\n=== 독립표본 t-검정 ===')\n"
        "t_stat, p_val = stats.ttest_ind(a, b, equal_var=equal_var)\n"
        "print(f't-통계량: {t_stat:.4f}')\n"
        "print(f'p-value: {p_val:.4f}')\n"
        "if p_val < 0.05:\n"
        "    print('-> H0 기각: 두 그룹의 평균에 유의한 차이가 있다')\n"
        "else:\n"
        "    print('-> H0 채택: 두 그룹의 평균에 유의한 차이가 없다')"
    ))

    cells.append(md(
        "### 연습 B-1: 독립표본 t-검정\n\n"
        "`t3_ttest_independent_v1.csv` 파일을 이용하여 다음을 수행하시오.\n\n"
        "1. 각 그룹의 평균, 표준편차를 구하시오\n"
        "2. 정규성 검정 수행\n"
        "3. 등분산 검정 수행\n"
        "4. 적절한 t-검정 수행 후 유의수준 0.05에서 결론 도출"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_independent_v1.csv")\n\n'
        "# 1. 기술통계\n"
        "print(df.groupby('group')['score'].agg(['mean', 'std', 'count']))\n\n"
        "a = df[df['group'] == 'A']['score']\n"
        "b = df[df['group'] == 'B']['score']\n\n"
        "# 2. 정규성\n"
        "for name, data in [('A', a), ('B', b)]:\n"
        "    stat, p = stats.shapiro(data)\n"
        "    print(f'Shapiro Group {name}: p={p:.4f} -> {\"정규\" if p>=0.05 else \"비정규\"}')\n\n"
        "# 3. 등분산\n"
        "stat, p_lev = stats.levene(a, b)\n"
        "eq_var = p_lev >= 0.05\n"
        "print(f'Levene: p={p_lev:.4f} -> equal_var={eq_var}')\n\n"
        "# 4. t-검정\n"
        "t_stat, p_val = stats.ttest_ind(a, b, equal_var=eq_var)\n"
        "print(f't={t_stat:.4f}, p={p_val:.4f}')\n"
        "print('결론:', 'H0 기각 (유의한 차이 있음)' if p_val < 0.05 else 'H0 채택 (유의한 차이 없음)')"
    )

    # ── B-4: 대응표본 t-검정 ──
    cells.append(md(
        "## 4. 대응표본 t-검정 (Paired t-test)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 귀무가설 H0 | 전후 차이의 평균이 0이다 |\n"
        "| 대립가설 H1 | 전후 차이의 평균이 0이 아니다 |\n"
        "| 사용 상황 | 같은 대상의 전후 비교 |\n"
        "| 함수 | `scipy.stats.ttest_rel(before, after)` |\n"
        "| 전제 | 차이값(after - before)의 정규성 |\n\n"
        "> **주의**: `ttest_ind`가 아닌 `ttest_rel` 사용! 혼동 금지!"
    ))

    cells.append(md("### 예제: 대응표본 t-검정"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_paired_v1.csv")\n'
        "print(df.head())\n"
        "print(f'shape: {df.shape}')\n\n"
        "before = df['before']\n"
        "after = df['after']\n\n"
        "# 차이값의 정규성 검정\n"
        "diff = after - before\n"
        "stat, p = stats.shapiro(diff)\n"
        "print(f'차이값 정규성: p={p:.4f} -> {\"정규\" if p >= 0.05 else \"비정규\"}')\n\n"
        "# 대응표본 t-검정\n"
        "t_stat, p_val = stats.ttest_rel(before, after)\n"
        "print(f'\\nt-통계량: {t_stat:.4f}')\n"
        "print(f'p-value: {p_val:.4f}')\n"
        "if p_val < 0.05:\n"
        "    print('-> H0 기각: 전후 차이가 통계적으로 유의하다')\n"
        "    print(f'   before 평균: {before.mean():.2f}, after 평균: {after.mean():.2f}')\n"
        "else:\n"
        "    print('-> H0 채택: 전후 차이가 유의하지 않다')"
    ))

    cells.append(md(
        "### 연습 B-2: 대응표본 t-검정\n\n"
        "`t3_ttest_paired_v1.csv` 파일에 대해:\n\n"
        "1. before와 after의 평균을 각각 구하시오\n"
        "2. 차이값(after - before)의 정규성 검정 수행\n"
        "3. 대응표본 t-검정을 수행하고 유의수준 0.05에서 결론"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_paired_v1.csv")\n\n'
        "before = df['before']\n"
        "after = df['after']\n"
        "print(f'before 평균: {before.mean():.4f}')\n"
        "print(f'after 평균: {after.mean():.4f}')\n"
        "print(f'차이 평균: {(after - before).mean():.4f}')\n\n"
        "# 정규성\n"
        "diff = after - before\n"
        "stat, p = stats.shapiro(diff)\n"
        "print(f'\\n차이값 정규성: p={p:.4f} -> {\"정규\" if p >= 0.05 else \"비정규\"}')\n\n"
        "# 대응표본 t-검정\n"
        "t_stat, p_val = stats.ttest_rel(before, after)\n"
        "print(f'\\nt={t_stat:.4f}, p={p_val:.4f}')\n"
        "print('결론:', 'H0 기각 (전후 유의한 차이)' if p_val < 0.05 else 'H0 채택 (전후 유의한 차이 없음)')"
    )

    # ── B-5: ANOVA ──
    cells.append(md(
        "## 5. 일원분산분석 (One-way ANOVA)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 귀무가설 H0 | 모든 그룹의 평균이 같다 |\n"
        "| 대립가설 H1 | 적어도 하나의 그룹 평균이 다르다 |\n"
        "| 전제 조건 | 정규성, 등분산 |\n"
        "| 함수 | `scipy.stats.f_oneway(a, b, c)` |\n"
        "| 사후검정 | `pairwise_tukeyhsd(endog, groups)` |\n\n"
        "> ANOVA로 유의하면 **어느 그룹** 간 차이인지 사후검정 필요!"
    ))

    cells.append(md("### 예제: 일원분산분석 + 사후검정"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n"
        "from statsmodels.stats.multicomp import pairwise_tukeyhsd\n\n"
        f'df = pd.read_csv("{DATA}/t3_anova_v1.csv")\n'
        "print(df.head())\n"
        "print(df.groupby('group')['value'].agg(['mean', 'std', 'count']))\n\n"
        "a = df[df['group'] == 'A']['value']\n"
        "b = df[df['group'] == 'B']['value']\n"
        "c = df[df['group'] == 'C']['value']\n\n"
        "# 정규성\n"
        "for name, data in [('A', a), ('B', b), ('C', c)]:\n"
        "    stat, p = stats.shapiro(data)\n"
        "    print(f'Shapiro {name}: p={p:.4f}')\n\n"
        "# 등분산\n"
        "stat, p = stats.levene(a, b, c)\n"
        "print(f'Levene: p={p:.4f}')\n\n"
        "# ANOVA\n"
        "f_stat, p_val = stats.f_oneway(a, b, c)\n"
        "print(f'\\nF-통계량: {f_stat:.4f}')\n"
        "print(f'p-value: {p_val:.4f}')\n"
        "if p_val < 0.05:\n"
        "    print('-> H0 기각: 그룹 간 평균에 유의한 차이가 있다')\n"
        "    print('\\n=== 사후검정 (Tukey HSD) ===')\n"
        "    tukey = pairwise_tukeyhsd(df['value'], df['group'], alpha=0.05)\n"
        "    print(tukey)\n"
        "else:\n"
        "    print('-> H0 채택: 그룹 간 평균에 유의한 차이가 없다')"
    ))

    cells.append(md(
        "### 연습 B-3: ANOVA + 사후검정\n\n"
        "`t3_anova_v1.csv`를 사용하여:\n\n"
        "1. 그룹별 기술통계 확인\n"
        "2. 각 그룹의 정규성 검정\n"
        "3. 등분산 검정\n"
        "4. 일원분산분석(ANOVA) 수행\n"
        "5. 유의하면 Tukey HSD 사후검정으로 어느 그룹 간 차이인지 확인"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n"
        "from statsmodels.stats.multicomp import pairwise_tukeyhsd\n\n"
        f'df = pd.read_csv("{DATA}/t3_anova_v1.csv")\n\n'
        "# 1. 기술통계\n"
        "print(df.groupby('group')['value'].agg(['mean', 'std', 'count']))\n\n"
        "a = df[df['group'] == 'A']['value']\n"
        "b = df[df['group'] == 'B']['value']\n"
        "c = df[df['group'] == 'C']['value']\n\n"
        "# 2. 정규성\n"
        "for name, data in [('A', a), ('B', b), ('C', c)]:\n"
        "    _, p = stats.shapiro(data)\n"
        "    print(f'Shapiro {name}: p={p:.4f} -> {\"정규\" if p>=0.05 else \"비정규\"}')\n\n"
        "# 3. 등분산\n"
        "_, p_lev = stats.levene(a, b, c)\n"
        "print(f'Levene: p={p_lev:.4f} -> {\"등분산\" if p_lev>=0.05 else \"이분산\"}')\n\n"
        "# 4. ANOVA\n"
        "f_stat, p_val = stats.f_oneway(a, b, c)\n"
        "print(f'\\nANOVA: F={f_stat:.4f}, p={p_val:.4f}')\n\n"
        "# 5. 사후검정\n"
        "if p_val < 0.05:\n"
        "    print('-> H0 기각')\n"
        "    tukey = pairwise_tukeyhsd(df['value'], df['group'], alpha=0.05)\n"
        "    print(tukey)\n"
        "else:\n"
        "    print('-> H0 채택')"
    )

    # ── B-6: 카이제곱 검정 ──
    cells.append(md(
        "## 6. 카이제곱 독립성 검정 (Chi-square Test)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 귀무가설 H0 | 두 범주형 변수는 독립이다 (관련 없다) |\n"
        "| 대립가설 H1 | 두 범주형 변수는 독립이 아니다 (관련 있다) |\n"
        "| 함수 | `scipy.stats.chi2_contingency(교차표)` |\n"
        "| 교차표 | `pd.crosstab(df['col1'], df['col2'])` |\n\n"
        "> **함정**: `chi2_contingency`에 **교차표(crosstab)**를 넣어야 합니다. DataFrame 원본 X!"
    ))

    cells.append(md("### 예제: 카이제곱 검정"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_chi_square_v1.csv")\n'
        "print(df.head())\n"
        "print(f'shape: {df.shape}')\n\n"
        "# 교차표 생성\n"
        "ct = pd.crosstab(df['gender'], df['preference'])\n"
        "print('\\n=== 교차표 ===')\n"
        "print(ct)\n\n"
        "# 카이제곱 검정\n"
        "chi2, p, dof, expected = stats.chi2_contingency(ct)\n"
        "print(f'\\n카이제곱 통계량: {chi2:.4f}')\n"
        "print(f'p-value: {p:.4f}')\n"
        "print(f'자유도: {dof}')\n"
        "print(f'\\n기대빈도:')\n"
        "print(pd.DataFrame(expected, index=ct.index, columns=ct.columns).round(2))\n\n"
        "if p < 0.05:\n"
        "    print('\\n-> H0 기각: 두 변수는 독립이 아니다 (연관성 있음)')\n"
        "else:\n"
        "    print('\\n-> H0 채택: 두 변수는 독립이다 (연관성 없음)')"
    ))

    cells.append(md(
        "### 연습 B-4: 카이제곱 검정\n\n"
        "`t3_chi_square_v1.csv`를 사용하여:\n\n"
        "1. gender와 preference의 교차표를 만드시오\n"
        "2. 카이제곱 독립성 검정을 수행하시오\n"
        "3. 검정통계량, p-value, 자유도를 출력하시오\n"
        "4. 유의수준 0.05에서 결론"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_chi_square_v1.csv")\n\n'
        "# 1. 교차표\n"
        "ct = pd.crosstab(df['gender'], df['preference'])\n"
        "print('교차표:')\n"
        "print(ct)\n\n"
        "# 2. 카이제곱 검정\n"
        "chi2, p, dof, expected = stats.chi2_contingency(ct)\n\n"
        "# 3. 결과 출력\n"
        "print(f'\\n카이제곱 통계량: {chi2:.4f}')\n"
        "print(f'p-value: {p:.4f}')\n"
        "print(f'자유도: {dof}')\n\n"
        "# 4. 결론\n"
        "print('결론:', 'H0 기각 (연관성 있음)' if p < 0.05 else 'H0 채택 (독립)')"
    )

    # ────────────────────────────────────────────────────────────
    # PART C: 비모수 검정
    # ────────────────────────────────────────────────────────────
    cells.append(md("---\n# PART C: 비모수 검정 (Non-parametric Tests)\n\n"
                     "정규성 가정이 충족되지 않을 때 사용하는 검정들입니다."))

    # ── C-7: Mann-Whitney U ──
    cells.append(md(
        "## 7. Mann-Whitney U 검정 (독립 2그룹 비모수)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 귀무가설 H0 | 두 그룹의 분포가 같다 |\n"
        "| 대립가설 H1 | 두 그룹의 분포가 다르다 |\n"
        "| 사용 상황 | 독립 2그룹, 정규성 불만족 |\n"
        "| 함수 | `scipy.stats.mannwhitneyu(a, b, alternative='two-sided')` |\n\n"
        "> **주의**: `alternative='two-sided'`를 **반드시** 명시! 기본값이 'two-sided'가 아닐 수 있음."
    ))

    cells.append(md("### 예제: Mann-Whitney U 검정"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_normality_nonparam_v1.csv")\n'
        "print(df.head())\n\n"
        "a = df[df['group'] == 'A']['value']\n"
        "b = df[df['group'] == 'B']['value']\n\n"
        "# 정규성 확인 (비정규일 때 Mann-Whitney 사용)\n"
        "for name, data in [('A', a), ('B', b)]:\n"
        "    stat, p = stats.shapiro(data)\n"
        "    print(f'Shapiro {name}: p={p:.4f} -> {\"정규\" if p>=0.05 else \"비정규\"}')\n\n"
        "# Mann-Whitney U 검정\n"
        "u_stat, p_val = stats.mannwhitneyu(a, b, alternative='two-sided')\n"
        "print(f'\\nU-통계량: {u_stat:.4f}')\n"
        "print(f'p-value: {p_val:.4f}')\n"
        "if p_val < 0.05:\n"
        "    print('-> H0 기각: 두 그룹의 분포에 유의한 차이가 있다')\n"
        "else:\n"
        "    print('-> H0 채택: 두 그룹의 분포에 유의한 차이가 없다')"
    ))

    cells.append(md(
        "### 연습 C-1: Mann-Whitney U\n\n"
        "`t3_normality_nonparam_v1.csv`를 사용하여:\n\n"
        "1. 각 그룹의 정규성을 검정하시오\n"
        "2. 비정규인 경우 Mann-Whitney U 검정을 수행하시오\n"
        "3. 유의수준 0.05에서 결론"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_normality_nonparam_v1.csv")\n\n'
        "a = df[df['group'] == 'A']['value']\n"
        "b = df[df['group'] == 'B']['value']\n\n"
        "# 1. 정규성\n"
        "for name, data in [('A', a), ('B', b)]:\n"
        "    _, p = stats.shapiro(data)\n"
        "    print(f'Shapiro {name}: p={p:.4f} -> {\"정규\" if p>=0.05 else \"비정규\"}')\n\n"
        "# 2. Mann-Whitney U\n"
        "u_stat, p_val = stats.mannwhitneyu(a, b, alternative='two-sided')\n"
        "print(f'\\nU={u_stat:.4f}, p={p_val:.4f}')\n\n"
        "# 3. 결론\n"
        "print('결론:', 'H0 기각 (분포 차이 유의)' if p_val < 0.05 else 'H0 채택 (분포 차이 없음)')"
    )

    # ── C-8: Wilcoxon ──
    cells.append(md(
        "## 8. Wilcoxon 부호순위 검정 (대응 비모수)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 귀무가설 H0 | 전후 차이의 중앙값이 0이다 |\n"
        "| 대립가설 H1 | 전후 차이의 중앙값이 0이 아니다 |\n"
        "| 사용 상황 | 대응(전후), 차이값 비정규 |\n"
        "| 함수 | `scipy.stats.wilcoxon(before, after)` |\n"
    ))

    cells.append(md("### 예제: Wilcoxon 부호순위 검정"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_paired_v1.csv")\n\n'
        "before = df['before']\n"
        "after = df['after']\n\n"
        "# 차이값 정규성 확인\n"
        "diff = after - before\n"
        "stat, p = stats.shapiro(diff)\n"
        "print(f'차이값 정규성: p={p:.4f}')\n\n"
        "# Wilcoxon (비모수 대안)\n"
        "w_stat, p_val = stats.wilcoxon(before, after)\n"
        "print(f'\\nWilcoxon 통계량: {w_stat:.4f}')\n"
        "print(f'p-value: {p_val:.4f}')\n"
        "if p_val < 0.05:\n"
        "    print('-> H0 기각: 전후 차이가 유의하다')\n"
        "else:\n"
        "    print('-> H0 채택: 전후 차이가 유의하지 않다')"
    ))

    cells.append(md(
        "### 연습 C-2: Wilcoxon 부호순위 검정\n\n"
        "`t3_ttest_paired_v1.csv`를 사용하여:\n\n"
        "1. 차이값(after - before)의 정규성 검정\n"
        "2. Wilcoxon 부호순위 검정 수행\n"
        "3. 대응표본 t-검정 결과와 비교해보시오"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_paired_v1.csv")\n\n'
        "before = df['before']\n"
        "after = df['after']\n"
        "diff = after - before\n\n"
        "# 1. 정규성\n"
        "_, p_norm = stats.shapiro(diff)\n"
        "print(f'차이값 정규성: p={p_norm:.4f} -> {\"정규\" if p_norm>=0.05 else \"비정규\"}')\n\n"
        "# 2. Wilcoxon\n"
        "w_stat, p_wil = stats.wilcoxon(before, after)\n"
        "print(f'Wilcoxon: W={w_stat:.4f}, p={p_wil:.4f}')\n"
        "print('결론:', 'H0 기각' if p_wil < 0.05 else 'H0 채택')\n\n"
        "# 3. 비교: 대응표본 t-검정\n"
        "t_stat, p_t = stats.ttest_rel(before, after)\n"
        "print(f'\\n참고) 대응t: t={t_stat:.4f}, p={p_t:.4f}')\n"
        "print('두 검정의 결론이 같은지 확인하세요.')"
    )

    # ── C-9: Kruskal-Wallis ──
    cells.append(md(
        "## 9. Kruskal-Wallis 검정 (3그룹+ 비모수)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 귀무가설 H0 | 모든 그룹의 분포가 같다 |\n"
        "| 대립가설 H1 | 적어도 하나의 그룹 분포가 다르다 |\n"
        "| 사용 상황 | 3그룹 이상, 정규성 불만족 |\n"
        "| 함수 | `scipy.stats.kruskal(a, b, c)` |\n"
    ))

    cells.append(md("### 예제: Kruskal-Wallis 검정"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_anova_v1.csv")\n\n'
        "a = df[df['group'] == 'A']['value']\n"
        "b = df[df['group'] == 'B']['value']\n"
        "c = df[df['group'] == 'C']['value']\n\n"
        "# Kruskal-Wallis (ANOVA의 비모수 대안)\n"
        "h_stat, p_val = stats.kruskal(a, b, c)\n"
        "print(f'H-통계량: {h_stat:.4f}')\n"
        "print(f'p-value: {p_val:.4f}')\n"
        "if p_val < 0.05:\n"
        "    print('-> H0 기각: 그룹 간 분포에 유의한 차이가 있다')\n"
        "else:\n"
        "    print('-> H0 채택: 그룹 간 분포에 유의한 차이가 없다')"
    ))

    cells.append(md(
        "### 연습 C-3: Kruskal-Wallis\n\n"
        "`t3_anova_v1.csv`를 사용하여:\n\n"
        "1. 각 그룹의 정규성 검정\n"
        "2. Kruskal-Wallis 검정 수행\n"
        "3. ANOVA 결과와 비교"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_anova_v1.csv")\n\n'
        "a = df[df['group'] == 'A']['value']\n"
        "b = df[df['group'] == 'B']['value']\n"
        "c = df[df['group'] == 'C']['value']\n\n"
        "# 1. 정규성\n"
        "for name, data in [('A', a), ('B', b), ('C', c)]:\n"
        "    _, p = stats.shapiro(data)\n"
        "    print(f'Shapiro {name}: p={p:.4f}')\n\n"
        "# 2. Kruskal-Wallis\n"
        "h_stat, p_kw = stats.kruskal(a, b, c)\n"
        "print(f'\\nKruskal-Wallis: H={h_stat:.4f}, p={p_kw:.4f}')\n"
        "print('결론:', 'H0 기각' if p_kw < 0.05 else 'H0 채택')\n\n"
        "# 3. 비교: ANOVA\n"
        "f_stat, p_anova = stats.f_oneway(a, b, c)\n"
        "print(f'\\n참고) ANOVA: F={f_stat:.4f}, p={p_anova:.4f}')"
    )

    # ────────────────────────────────────────────────────────────
    # PART D: 상관분석 & 회귀분석
    # ────────────────────────────────────────────────────────────
    cells.append(md("---\n# PART D: 상관분석 & 회귀분석"))

    # ── D-10: 상관분석 ──
    cells.append(md(
        "## 10. 피어슨 / 스피어만 상관분석\n\n"
        "| 항목 | 피어슨 (Pearson) | 스피어만 (Spearman) |\n"
        "|------|-----------------|--------------------|\n"
        "| 가정 | 정규성, 선형 관계 | 없음 (순위 기반) |\n"
        "| 함수 | `stats.pearsonr(x, y)` | `stats.spearmanr(x, y)` |\n"
        "| 반환 | (상관계수, p-value) | (상관계수, p-value) |\n\n"
        "### 상관계수 해석\n"
        "| |r| 범위 | 해석 |\n"
        "|-----------|------|\n"
        "| 0.7 이상 | 강한 상관 |\n"
        "| 0.4 ~ 0.7 | 중간 상관 |\n"
        "| 0.4 미만 | 약한 상관 |\n"
    ))

    cells.append(md("### 예제: 상관분석"))
    cells.append(code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_correlation_v1.csv")\n'
        "print(df.head())\n"
        "print(df.describe())\n\n"
        "# 피어슨 상관계수\n"
        "print('\\n=== 피어슨 상관분석 ===')\n"
        "r, p = stats.pearsonr(df['study_hours'], df['exam_score'])\n"
        "print(f'study_hours vs exam_score: r={r:.4f}, p={p:.4f}')\n\n"
        "r2, p2 = stats.pearsonr(df['sleep_hours'], df['exam_score'])\n"
        "print(f'sleep_hours vs exam_score: r={r2:.4f}, p={p2:.4f}')\n\n"
        "# 스피어만 상관계수\n"
        "print('=== 스피어만 상관분석 ===')\n"
        "rho, p3 = stats.spearmanr(df['study_hours'], df['exam_score'])\n"
        "print(f'study_hours vs exam_score: rho={rho:.4f}, p={p3:.4f}')\n\n"
        "# 해석\n"
        "def interpret_r(r_val):\n"
        "    ar = abs(r_val)\n"
        "    if ar >= 0.7: return '강한 상관'\n"
        "    elif ar >= 0.4: return '중간 상관'\n"
        "    else: return '약한 상관'\n\n"
        "print(f'\\nstudy_hours-exam_score 상관 강도: {interpret_r(r)}')\n"
        "print(f'sleep_hours-exam_score 상관 강도: {interpret_r(r2)}')"
    ))

    cells.append(md(
        "### 연습 D-1: 상관분석\n\n"
        "`t3_correlation_v1.csv`를 사용하여:\n\n"
        "1. study_hours, sleep_hours, exam_score 간 피어슨 상관계수를 모두 구하시오\n"
        "2. 유의수준 0.05에서 유의한 상관관계를 찾으시오\n"
        "3. 가장 강한 상관관계를 가진 변수 쌍은?"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_correlation_v1.csv")\n\n'
        "# 모든 쌍 상관분석\n"
        "pairs = [\n"
        "    ('study_hours', 'exam_score'),\n"
        "    ('sleep_hours', 'exam_score'),\n"
        "    ('study_hours', 'sleep_hours')\n"
        "]\n\n"
        "print('=== 피어슨 상관분석 ===')\n"
        "for x, y in pairs:\n"
        "    r, p = stats.pearsonr(df[x], df[y])\n"
        "    sig = '유의' if p < 0.05 else '비유의'\n"
        "    strength = '강한' if abs(r)>=0.7 else ('중간' if abs(r)>=0.4 else '약한')\n"
        "    print(f'{x} vs {y}: r={r:.4f}, p={p:.4f} -> {sig}, {strength} 상관')"
    )

    # ── D-11: OLS 회귀 ──
    cells.append(md(
        "## 11. OLS 다중회귀분석\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 함수 | `sm.OLS(y, sm.add_constant(X)).fit()` |\n"
        "| 상수항 | **`sm.add_constant()` 필수!** 빠뜨리면 계수가 완전히 틀림 |\n"
        "| 유의성 | `P>|t|` < 0.05 이면 해당 변수 유의 |\n"
        "| 모형 적합도 | `R-squared`, `Adj. R-squared` |\n"
        "| 모형 유의성 | F-statistic의 p-value |\n"
        "| 신뢰구간 | `model.conf_int()` |\n\n"
        "### summary() 핵심 항목\n"
        "- **coef**: 회귀계수 (X가 1 증가할 때 Y의 변화량)\n"
        "- **P>|t|**: 각 변수의 유의확률\n"
        "- **R-squared**: 설명력 (0~1, 높을수록 좋음)\n"
        "- **Adj. R-squared**: 변수 수 보정된 설명력\n"
        "- **F-statistic**: 모형 전체 유의성\n\n"
        "> **최대 함정**: `add_constant`를 빼먹으면 절편 없는 모형 -> 계수 완전히 달라짐!"
    ))

    cells.append(md("### 예제: OLS 다중회귀분석"))
    cells.append(code(
        "import pandas as pd\n"
        "import statsmodels.api as sm\n\n"
        f'df = pd.read_csv("{DATA}/t3_ols_regression_v1.csv")\n'
        "print(df.head())\n"
        "print(df.describe())\n\n"
        "# 독립변수 & 종속변수\n"
        "X = df[['x1', 'x2', 'x3']]\n"
        "y = df['y']\n\n"
        "# 상수항 추가 (필수!)\n"
        "X_const = sm.add_constant(X)\n\n"
        "# OLS 모형 적합\n"
        "model = sm.OLS(y, X_const).fit()\n"
        "print(model.summary())\n\n"
        "# 핵심 결과 정리\n"
        "print('\\n=== 핵심 결과 ===')\n"
        "print(f'R-squared: {model.rsquared:.4f}')\n"
        "print(f'Adj. R-squared: {model.rsquared_adj:.4f}')\n"
        "print(f'F-statistic p-value: {model.f_pvalue:.4f}')\n\n"
        "print('\\n=== 각 변수의 회귀계수 & 유의확률 ===')\n"
        "for name, coef, pval in zip(model.params.index, model.params, model.pvalues):\n"
        "    sig = '유의' if pval < 0.05 else '비유의'\n"
        "    print(f'{name}: coef={coef:.4f}, p={pval:.4f} -> {sig}')\n\n"
        "# 신뢰구간\n"
        "print('\\n=== 95% 신뢰구간 ===')\n"
        "print(model.conf_int())"
    ))

    cells.append(md(
        "### 연습 D-2: OLS 다중회귀분석\n\n"
        "`t3_ols_regression_v1.csv`를 사용하여:\n\n"
        "1. x1, x2, x3를 독립변수, y를 종속변수로 OLS 회귀분석 수행\n"
        "2. 유의수준 0.05에서 유의한 변수를 찾으시오\n"
        "3. 회귀식을 작성하시오 (y = b0 + b1*x1 + ...)\n"
        "4. R-squared와 Adj. R-squared를 보고하시오\n"
        "5. 각 계수의 95% 신뢰구간을 구하시오"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "import statsmodels.api as sm\n\n"
        f'df = pd.read_csv("{DATA}/t3_ols_regression_v1.csv")\n\n'
        "X = df[['x1', 'x2', 'x3']]\n"
        "y = df['y']\n"
        "X_const = sm.add_constant(X)\n\n"
        "model = sm.OLS(y, X_const).fit()\n"
        "print(model.summary())\n\n"
        "# 유의한 변수\n"
        "print('\\n유의한 변수 (p < 0.05):')\n"
        "for name, pval in zip(model.params.index, model.pvalues):\n"
        "    if pval < 0.05:\n"
        "        print(f'  {name}: p={pval:.4f}')\n\n"
        "# 회귀식\n"
        "params = model.params\n"
        "print(f'\\n회귀식: y = {params[\"const\"]:.4f}', end='')\n"
        "for v in ['x1', 'x2', 'x3']:\n"
        "    sign = '+' if params[v] >= 0 else ''\n"
        "    print(f' {sign}{params[v]:.4f}*{v}', end='')\n"
        "print()\n\n"
        "print(f'\\nR-squared: {model.rsquared:.4f}')\n"
        "print(f'Adj. R-squared: {model.rsquared_adj:.4f}')\n\n"
        "# 신뢰구간\n"
        "print('\\n95% 신뢰구간:')\n"
        "print(model.conf_int())"
    )

    # ── D-12: 로지스틱 회귀 ──
    cells.append(md(
        "## 12. 로지스틱 회귀분석 (Logistic Regression)\n\n"
        "| 항목 | 내용 |\n"
        "|------|------|\n"
        "| 함수 | `sm.Logit(y, sm.add_constant(X)).fit()` |\n"
        "| 종속변수 | 이진(0/1) |\n"
        "| 유의성 | `P>|z|` < 0.05 이면 해당 변수 유의 |\n"
        "| 오즈비 | `np.exp(coef)` |\n"
        "| 오즈비 해석 | >1: 증가 효과, <1: 감소 효과 |\n"
        "| 오즈비 신뢰구간 | `np.exp(model.conf_int())` |\n"
        "| 모형 적합도 | `model.prsquared` (McFadden Pseudo R2) |\n\n"
        "### 오즈비 해석 예시\n"
        "- age의 오즈비 = 1.05 -> age가 1 증가하면 구매 확률이 약 5% 증가\n"
        "- income의 오즈비 = 0.90 -> income이 1 증가하면 구매 확률이 약 10% 감소\n\n"
        "> **함정**: 회귀계수 자체가 아닌 `exp(coef)`가 오즈비! 잊지 마세요."
    ))

    cells.append(md("### 예제: 로지스틱 회귀분석"))
    cells.append(code(
        "import pandas as pd\n"
        "import numpy as np\n"
        "import statsmodels.api as sm\n\n"
        f'df = pd.read_csv("{DATA}/t3_logistic_v1.csv")\n'
        "print(df.head())\n"
        "print(f'\\npurchased 분포:\\n{df[\"purchased\"].value_counts()}')\n\n"
        "# 독립변수 & 종속변수\n"
        "X = df[['age', 'income', 'gender']]\n"
        "y = df['purchased']\n\n"
        "# 상수항 추가\n"
        "X_const = sm.add_constant(X)\n\n"
        "# 로지스틱 회귀\n"
        "model = sm.Logit(y, X_const).fit()\n"
        "print(model.summary())\n\n"
        "# 오즈비\n"
        "print('\\n=== 오즈비 (Odds Ratio) ===')\n"
        "odds_ratio = np.exp(model.params)\n"
        "for name, or_val, pval in zip(model.params.index, odds_ratio, model.pvalues):\n"
        "    sig = '유의' if pval < 0.05 else '비유의'\n"
        "    print(f'{name}: OR={or_val:.4f}, p={pval:.4f} -> {sig}')\n\n"
        "# 오즈비 신뢰구간\n"
        "print('\\n=== 오즈비 95% 신뢰구간 ===')\n"
        "ci = model.conf_int()\n"
        "ci_or = np.exp(ci)\n"
        "ci_or.columns = ['OR_lower', 'OR_upper']\n"
        "print(ci_or)\n\n"
        "# Pseudo R2\n"
        "print(f'\\nMcFadden Pseudo R2: {model.prsquared:.4f}')"
    ))

    cells.append(md(
        "### 연습 D-3: 로지스틱 회귀\n\n"
        "`t3_logistic_v1.csv`를 사용하여:\n\n"
        "1. age, income, gender를 독립변수, purchased를 종속변수로 로지스틱 회귀 수행\n"
        "2. 유의수준 0.05에서 유의한 변수를 찾으시오\n"
        "3. 각 변수의 오즈비를 구하고 해석하시오\n"
        "4. 오즈비의 95% 신뢰구간을 구하시오\n"
        "5. McFadden Pseudo R2를 보고하시오"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "import numpy as np\n"
        "import statsmodels.api as sm\n\n"
        f'df = pd.read_csv("{DATA}/t3_logistic_v1.csv")\n\n'
        "X = df[['age', 'income', 'gender']]\n"
        "y = df['purchased']\n"
        "X_const = sm.add_constant(X)\n\n"
        "model = sm.Logit(y, X_const).fit()\n"
        "print(model.summary())\n\n"
        "# 유의한 변수\n"
        "print('\\n유의한 변수:')\n"
        "for name, pval in zip(model.params.index, model.pvalues):\n"
        "    if pval < 0.05:\n"
        "        print(f'  {name}: p={pval:.4f}')\n\n"
        "# 오즈비\n"
        "print('\\n오즈비:')\n"
        "odds = np.exp(model.params)\n"
        "for name, or_val in zip(model.params.index, odds):\n"
        "    if name == 'const': continue\n"
        "    direction = '증가' if or_val > 1 else '감소'\n"
        "    print(f'  {name}: OR={or_val:.4f} -> 1단위 증가 시 확률 {direction}')\n\n"
        "# 오즈비 신뢰구간\n"
        "print('\\n오즈비 95% 신뢰구간:')\n"
        "ci_or = np.exp(model.conf_int())\n"
        "ci_or.columns = ['OR_lower', 'OR_upper']\n"
        "print(ci_or)\n\n"
        "print(f'\\nMcFadden Pseudo R2: {model.prsquared:.4f}')"
    )

    # ────────────────────────────────────────────────────────────
    # PART E: 통합 실전 연습
    # ────────────────────────────────────────────────────────────
    cells.append(md("---\n# PART E: 통합 실전 연습\n\n"
                     "실제 시험처럼 문제를 읽고, 적절한 검정을 선택 -> 수행 -> 결론까지 완성하세요."))

    # Q1: 독립 2그룹
    cells.append(md(
        "## Q1. 독립 2그룹 비교\n\n"
        "`t3_ttest_independent_v1.csv` 파일에는 A, B 두 그룹의 score가 기록되어 있다.\n\n"
        "**문제**: 두 그룹의 score 평균에 유의한 차이가 있는지 검정하시오.\n"
        "(유의수준 0.05, 정규성/등분산 검정 포함)\n\n"
        "1. 적절한 검정 방법을 선택하시오\n"
        "2. 검정통계량과 p-value를 구하시오\n"
        "3. 귀무가설 기각 여부와 결론을 서술하시오"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_independent_v1.csv")\n\n'
        "a = df[df['group'] == 'A']['score']\n"
        "b = df[df['group'] == 'B']['score']\n\n"
        "# 1. 정규성 검정\n"
        "_, p_a = stats.shapiro(a)\n"
        "_, p_b = stats.shapiro(b)\n"
        "print(f'정규성 - A: p={p_a:.4f}, B: p={p_b:.4f}')\n"
        "normal = (p_a >= 0.05) and (p_b >= 0.05)\n\n"
        "if normal:\n"
        "    # 등분산 검정\n"
        "    _, p_lev = stats.levene(a, b)\n"
        "    eq_var = p_lev >= 0.05\n"
        "    print(f'등분산: p={p_lev:.4f} -> equal_var={eq_var}')\n"
        "    # 독립표본 t-검정\n"
        "    t_stat, p_val = stats.ttest_ind(a, b, equal_var=eq_var)\n"
        "    print(f'\\nt-검정: t={t_stat:.4f}, p={p_val:.4f}')\n"
        "else:\n"
        "    # Mann-Whitney U\n"
        "    u_stat, p_val = stats.mannwhitneyu(a, b, alternative='two-sided')\n"
        "    print(f'\\nMann-Whitney U: U={u_stat:.4f}, p={p_val:.4f}')\n\n"
        "print('\\n결론:', 'H0 기각 (유의한 차이 있음)' if p_val < 0.05 else 'H0 채택 (유의한 차이 없음)')"
    )

    # Q2: 전후 비교
    cells.append(md(
        "## Q2. 전후 비교\n\n"
        "`t3_ttest_paired_v1.csv` 파일에는 50명의 before, after 점수가 기록되어 있다.\n\n"
        "**문제**: 처리 전후로 점수에 유의한 변화가 있는지 검정하시오.\n"
        "(유의수준 0.05, 차이값 정규성 검정 결과에 따라 적절한 검정 선택)\n\n"
        "1. 차이값의 정규성을 검정하시오\n"
        "2. 정규이면 대응표본 t-검정, 비정규이면 Wilcoxon 수행\n"
        "3. 결론 서술"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_ttest_paired_v1.csv")\n\n'
        "before = df['before']\n"
        "after = df['after']\n"
        "diff = after - before\n\n"
        "# 1. 차이값 정규성\n"
        "_, p_norm = stats.shapiro(diff)\n"
        "print(f'차이값 정규성: p={p_norm:.4f}')\n\n"
        "# 2. 검정 선택\n"
        "if p_norm >= 0.05:\n"
        "    print('-> 정규: 대응표본 t-검정 수행')\n"
        "    t_stat, p_val = stats.ttest_rel(before, after)\n"
        "    print(f't={t_stat:.4f}, p={p_val:.4f}')\n"
        "else:\n"
        "    print('-> 비정규: Wilcoxon 부호순위 검정 수행')\n"
        "    w_stat, p_val = stats.wilcoxon(before, after)\n"
        "    print(f'W={w_stat:.4f}, p={p_val:.4f}')\n\n"
        "# 3. 결론\n"
        "print(f'\\nbefore 평균: {before.mean():.2f}, after 평균: {after.mean():.2f}')\n"
        "print('결론:', 'H0 기각 (전후 유의한 차이)' if p_val < 0.05 else 'H0 채택 (전후 차이 없음)')"
    )

    # Q3: 3그룹 비교
    cells.append(md(
        "## Q3. 3그룹 비교\n\n"
        "`t3_anova_v1.csv` 파일에는 A, B, C 세 그룹의 value가 기록되어 있다.\n\n"
        "**문제**: 세 그룹의 평균에 유의한 차이가 있는지 검정하시오.\n"
        "(정규성 검정 결과에 따라 ANOVA 또는 Kruskal-Wallis 선택)\n\n"
        "1. 각 그룹의 정규성 검정\n"
        "2. 적절한 검정 수행\n"
        "3. 유의하면 사후검정 수행\n"
        "4. 결론"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n"
        "from statsmodels.stats.multicomp import pairwise_tukeyhsd\n\n"
        f'df = pd.read_csv("{DATA}/t3_anova_v1.csv")\n\n'
        "groups = {}\n"
        "all_normal = True\n"
        "for g in ['A', 'B', 'C']:\n"
        "    groups[g] = df[df['group'] == g]['value']\n"
        "    _, p = stats.shapiro(groups[g])\n"
        "    is_normal = p >= 0.05\n"
        "    all_normal = all_normal and is_normal\n"
        "    print(f'Shapiro {g}: p={p:.4f} -> {\"정규\" if is_normal else \"비정규\"}')\n\n"
        "if all_normal:\n"
        "    # 등분산 확인\n"
        "    _, p_lev = stats.levene(*groups.values())\n"
        "    print(f'Levene: p={p_lev:.4f}')\n"
        "    # ANOVA\n"
        "    f_stat, p_val = stats.f_oneway(*groups.values())\n"
        "    print(f'\\nANOVA: F={f_stat:.4f}, p={p_val:.4f}')\n"
        "else:\n"
        "    h_stat, p_val = stats.kruskal(*groups.values())\n"
        "    print(f'\\nKruskal-Wallis: H={h_stat:.4f}, p={p_val:.4f}')\n\n"
        "if p_val < 0.05:\n"
        "    print('-> H0 기각: 그룹 간 유의한 차이')\n"
        "    if all_normal:\n"
        "        tukey = pairwise_tukeyhsd(df['value'], df['group'], alpha=0.05)\n"
        "        print('\\n사후검정 (Tukey HSD):')\n"
        "        print(tukey)\n"
        "else:\n"
        "    print('-> H0 채택: 그룹 간 유의한 차이 없음')"
    )

    # Q4: 카이제곱
    cells.append(md(
        "## Q4. 카이제곱 검정\n\n"
        "`t3_chi_square_v1.csv` 파일에는 gender와 preference 변수가 기록되어 있다.\n\n"
        "**문제**: gender와 preference 사이에 유의한 연관성이 있는지 검정하시오.\n"
        "(유의수준 0.05)\n\n"
        "1. 교차표를 만드시오\n"
        "2. 카이제곱 검정을 수행하시오\n"
        "3. 검정통계량, 자유도, p-value를 보고하시오\n"
        "4. 결론"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "from scipy import stats\n\n"
        f'df = pd.read_csv("{DATA}/t3_chi_square_v1.csv")\n\n'
        "# 1. 교차표\n"
        "ct = pd.crosstab(df['gender'], df['preference'])\n"
        "print('교차표:')\n"
        "print(ct)\n\n"
        "# 2. 카이제곱 검정\n"
        "chi2, p, dof, expected = stats.chi2_contingency(ct)\n\n"
        "# 3. 결과\n"
        "print(f'\\n카이제곱 통계량: {chi2:.4f}')\n"
        "print(f'자유도: {dof}')\n"
        "print(f'p-value: {p:.4f}')\n\n"
        "# 4. 결론\n"
        "print('\\n결론:', 'H0 기각 (연관성 있음)' if p < 0.05 else 'H0 채택 (독립, 연관성 없음)')"
    )

    # Q5: OLS 회귀
    cells.append(md(
        "## Q5. OLS 다중회귀분석\n\n"
        "`t3_ols_regression_v1.csv` 파일에는 x1, x2, x3, y 변수가 기록되어 있다.\n\n"
        "**문제**:\n"
        "1. x1, x2, x3를 독립변수, y를 종속변수로 OLS 회귀분석을 수행하시오\n"
        "2. 유의수준 0.05에서 유의한 변수를 찾으시오\n"
        "3. 회귀식을 작성하시오\n"
        "4. R-squared를 보고하시오\n"
        "5. x1의 회귀계수에 대한 95% 신뢰구간을 구하시오"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "import statsmodels.api as sm\n\n"
        f'df = pd.read_csv("{DATA}/t3_ols_regression_v1.csv")\n\n'
        "X = df[['x1', 'x2', 'x3']]\n"
        "y = df['y']\n"
        "X_const = sm.add_constant(X)\n\n"
        "model = sm.OLS(y, X_const).fit()\n"
        "print(model.summary())\n\n"
        "# 2. 유의한 변수\n"
        "print('\\n유의한 변수 (p < 0.05):')\n"
        "for name in model.params.index:\n"
        "    if model.pvalues[name] < 0.05:\n"
        "        print(f'  {name}: coef={model.params[name]:.4f}, p={model.pvalues[name]:.4f}')\n\n"
        "# 3. 회귀식\n"
        "p = model.params\n"
        "print(f'\\n회귀식: y = {p[\"const\"]:.4f} + ({p[\"x1\"]:.4f})*x1 + ({p[\"x2\"]:.4f})*x2 + ({p[\"x3\"]:.4f})*x3')\n\n"
        "# 4. R-squared\n"
        "print(f'\\nR-squared: {model.rsquared:.4f}')\n\n"
        "# 5. x1 신뢰구간\n"
        "ci = model.conf_int()\n"
        "print(f'x1의 95% 신뢰구간: [{ci.loc[\"x1\", 0]:.4f}, {ci.loc[\"x1\", 1]:.4f}]')"
    )

    # Q6: 로지스틱 회귀
    cells.append(md(
        "## Q6. 로지스틱 회귀분석\n\n"
        "`t3_logistic_v1.csv` 파일에는 age, income, gender, purchased 변수가 기록되어 있다.\n\n"
        "**문제**:\n"
        "1. age, income, gender를 독립변수, purchased를 종속변수로 로지스틱 회귀분석 수행\n"
        "2. 유의수준 0.05에서 유의한 변수를 찾으시오\n"
        "3. 각 유의한 변수의 오즈비를 구하고 해석하시오\n"
        "4. age의 오즈비 95% 신뢰구간을 구하시오"
    ))
    cells.append(code("# 여기에 코드를 작성하세요\n"))
    cells += answer_code(
        "import pandas as pd\n"
        "import numpy as np\n"
        "import statsmodels.api as sm\n\n"
        f'df = pd.read_csv("{DATA}/t3_logistic_v1.csv")\n\n'
        "X = df[['age', 'income', 'gender']]\n"
        "y = df['purchased']\n"
        "X_const = sm.add_constant(X)\n\n"
        "model = sm.Logit(y, X_const).fit()\n"
        "print(model.summary())\n\n"
        "# 2. 유의한 변수\n"
        "print('\\n유의한 변수 (p < 0.05):')\n"
        "for name in model.params.index:\n"
        "    if name == 'const': continue\n"
        "    if model.pvalues[name] < 0.05:\n"
        "        print(f'  {name}: p={model.pvalues[name]:.4f}')\n\n"
        "# 3. 오즈비\n"
        "print('\\n오즈비 해석:')\n"
        "for name in ['age', 'income', 'gender']:\n"
        "    if model.pvalues[name] < 0.05:\n"
        "        or_val = np.exp(model.params[name])\n"
        "        direction = '증가' if or_val > 1 else '감소'\n"
        "        print(f'  {name}: OR={or_val:.4f} -> 1단위 증가시 purchased 확률 {direction}')\n\n"
        "# 4. age 오즈비 신뢰구간\n"
        "ci = model.conf_int()\n"
        "ci_age = np.exp(ci.loc['age'])\n"
        "print(f'\\nage 오즈비 95% 신뢰구간: [{ci_age[0]:.4f}, {ci_age[1]:.4f}]')"
    )

    # ────────────────────────────────────────────────────────────
    # PART F: 함정 정리
    # ────────────────────────────────────────────────────────────
    cells.append(md("---\n# PART F: 함정 정리 (Trap Card)\n\n"
                     "시험에서 자주 실수하는 포인트를 정리합니다."))

    cells.append(md(
        "## 함정 1: add_constant 빠뜨림\n\n"
        "```python\n"
        "# 잘못된 코드 (절편 없는 모형!)\n"
        "model = sm.OLS(y, X).fit()          # X\n"
        "model = sm.Logit(y, X).fit()        # X\n\n"
        "# 올바른 코드\n"
        "model = sm.OLS(y, sm.add_constant(X)).fit()    # O\n"
        "model = sm.Logit(y, sm.add_constant(X)).fit()  # O\n"
        "```\n"
        "> `add_constant`를 빠뜨리면 회귀계수가 **완전히 달라집니다**."
    ))

    cells.append(md(
        "## 함정 2: statsmodels vs sklearn 혼동\n\n"
        "유형 3은 **statsmodels**를 사용합니다. sklearn이 아닙니다!\n\n"
        "```python\n"
        "# T3에서 사용하는 것 (statsmodels)\n"
        "import statsmodels.api as sm\n"
        "model = sm.OLS(y, sm.add_constant(X)).fit()\n"
        "model = sm.Logit(y, sm.add_constant(X)).fit()\n\n"
        "# T2에서 사용하는 것 (sklearn) - T3에서 쓰면 안됨!\n"
        "from sklearn.linear_model import LogisticRegression\n"
        "```"
    ))

    cells.append(md(
        "## 함정 3: 오즈비 = exp(coef) 잊음\n\n"
        "```python\n"
        "# 잘못: 회귀계수를 그대로 오즈비로 해석\n"
        "print(model.params)  # 이것은 로그 오즈비!\n\n"
        "# 올바른: exp() 적용\n"
        "import numpy as np\n"
        "odds_ratio = np.exp(model.params)\n"
        "```"
    ))

    cells.append(md(
        "## 함정 4: Shapiro p-value 방향 헷갈림\n\n"
        "```\n"
        "Shapiro-Wilk 검정:\n"
        "  H0: 정규분포를 따른다\n"
        "  \n"
        "  p >= 0.05 -> H0 채택 -> 정규 (O)\n"
        "  p < 0.05  -> H0 기각 -> 비정규 (X)\n"
        "  \n"
        "  '큰 p = 정규' 로 기억하세요!\n"
        "```"
    ))

    cells.append(md(
        "## 함정 5: ttest_ind vs ttest_rel 혼동\n\n"
        "| 상황 | 함수 |\n"
        "|------|------|\n"
        "| 독립된 두 그룹 (A반 vs B반) | `stats.ttest_ind(a, b)` |\n"
        "| 같은 대상의 전후 비교 | `stats.ttest_rel(before, after)` |\n\n"
        "> **ind** = independent (독립), **rel** = related (관련/대응)"
    ))

    cells.append(md(
        "## 함정 6: crosstab 안 하고 chi2_contingency에 DataFrame 넣음\n\n"
        "```python\n"
        "# 잘못\n"
        "chi2, p, dof, expected = stats.chi2_contingency(df)  # X! 원본 DataFrame\n\n"
        "# 올바른\n"
        "ct = pd.crosstab(df['col1'], df['col2'])  # 먼저 교차표!\n"
        "chi2, p, dof, expected = stats.chi2_contingency(ct)  # O\n"
        "```"
    ))

    cells.append(md(
        "## 함정 7: mannwhitneyu의 alternative 파라미터\n\n"
        "```python\n"
        "# 양측검정 시 반드시 명시\n"
        "u_stat, p_val = stats.mannwhitneyu(a, b, alternative='two-sided')\n"
        "```\n"
        "> scipy 버전에 따라 기본값이 다를 수 있으므로 **항상 명시**하는 것이 안전합니다."
    ))

    # ── 최종 요약표 ──
    cells.append(md(
        "---\n## 최종 요약: 검정별 코드 한 줄 정리\n\n"
        "| 검정 | 코드 |\n"
        "|------|------|\n"
        "| 정규성 | `stats.shapiro(data)` |\n"
        "| 등분산 | `stats.levene(a, b)` |\n"
        "| 독립 t | `stats.ttest_ind(a, b, equal_var=True/False)` |\n"
        "| 대응 t | `stats.ttest_rel(before, after)` |\n"
        "| ANOVA | `stats.f_oneway(a, b, c)` |\n"
        "| Tukey HSD | `pairwise_tukeyhsd(endog, groups, alpha=0.05)` |\n"
        "| 카이제곱 | `stats.chi2_contingency(pd.crosstab(...))` |\n"
        "| Mann-Whitney | `stats.mannwhitneyu(a, b, alternative='two-sided')` |\n"
        "| Wilcoxon | `stats.wilcoxon(before, after)` |\n"
        "| Kruskal-Wallis | `stats.kruskal(a, b, c)` |\n"
        "| Pearson | `stats.pearsonr(x, y)` |\n"
        "| Spearman | `stats.spearmanr(x, y)` |\n"
        "| OLS | `sm.OLS(y, sm.add_constant(X)).fit()` |\n"
        "| Logit | `sm.Logit(y, sm.add_constant(X)).fit()` |\n"
        "| 오즈비 | `np.exp(model.params)` |\n"
        "| 오즈비 CI | `np.exp(model.conf_int())` |\n"
    ))

    cells.append(md(
        "---\n\n"
        "수고하셨습니다! 이 노트북의 모든 예제와 연습 문제를 직접 풀어보시면\n"
        "유형 3 통계검정 30점을 확보할 수 있습니다.\n\n"
        "**핵심 전략**: 플로우차트 암기 -> 정규성 확인 -> 적절한 검정 선택 -> 코드 작성 -> 결론 도출"
    ))

    return cells


# ================================================================
#  메인 실행
# ================================================================
if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    out_path = os.path.join(project_dir, "notebooks", "T3-통계검정.ipynb")

    cells = build_cells()
    nb = notebook(cells)
    save(out_path, nb)

    print(f"Generated: {out_path}")
    print(f"  Total cells: {len(cells)}")

    # 셀 유형 카운트
    md_count = sum(1 for c in cells if c['cell_type'] == 'markdown')
    code_count = sum(1 for c in cells if c['cell_type'] == 'code')
    print(f"  Markdown cells: {md_count}")
    print(f"  Code cells: {code_count}")
