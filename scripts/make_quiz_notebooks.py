# -*- coding: utf-8 -*-
"""빅데이터분석기사 실기 - 유형별 추가 문제 + 정답 해설 노트북 생성기"""

import json
import os

OUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'notebooks')


def md(lines):
    if isinstance(lines, str):
        lines = [lines]
    return {"cell_type": "markdown", "metadata": {}, "source": lines}


def code(lines, outputs=None):
    if isinstance(lines, str):
        lines = [lines]
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": outputs or [],
        "source": lines,
    }


def notebook(cells):
    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.9.0"},
        },
        "cells": cells,
    }


def save(name, nb):
    path = os.path.join(OUT_DIR, name)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)
    print(f"저장됨: {path}")


# ────────────────────────────────────────────────────────────
#  T1 QUIZ (문제만)
# ────────────────────────────────────────────────────────────
t1_quiz_cells = [
    md("# 빅데이터분석기사 실기 - 유형 1 추가 연습 문제\n\n"
       "> **지시사항:** 각 문제의 `# YOUR CODE HERE` 부분에 코드를 작성하세요.  \n"
       "> 정답 및 해설은 **T1-QUIZ-ANSWER.ipynb** 에서 확인하세요.\n\n"
       "| 번호 | 난이도 | 핵심 패턴 |\n"
       "|------|--------|----------|\n"
       "| Q01 | ⭐ | 결측치 처리 + groupby |\n"
       "| Q02 | ⭐ | 조건 필터링 + 집계 |\n"
       "| Q03 | ⭐ | 분위수(quantile) |\n"
       "| Q04 | ⭐⭐ | 표준화(z-score) |\n"
       "| Q05 | ⭐⭐ | 정규화(min-max) |\n"
       "| Q06 | ⭐⭐ | groupby + 정렬 + Top-N |\n"
       "| Q07 | ⭐⭐ | 날짜 처리 + groupby |\n"
       "| Q08 | ⭐⭐ | 이상치 제거(IQR) + 집계 |\n"
       "| Q09 | ⭐⭐ | 파생변수 생성 + 필터링 |\n"
       "| Q10 | ⭐⭐ | 비율 계산 + 정렬 |\n"
       "| Q11 | ⭐⭐ | 누적합(cumsum) |\n"
       "| Q12 | ⭐⭐⭐ | 피벗 테이블 |\n"
       "| Q13 | ⭐⭐⭐ | 데이터 병합(merge) + 집계 |\n"
       "| Q14 | ⭐⭐⭐ | 문자열 처리 + 파생변수 |\n"
       "| Q15 | ⭐⭐⭐ | 복합 (이상치 + groupby + 정렬) |\n"),

    md("---\n## Q01 ⭐ 결측치 처리 + 지역별 평균 구매금액\n\n"
       "**데이터:** `data/synthetic/t1_missing_groupby_easy.csv`\n\n"
       "**문제:**\n"
       "1. `purchase_amt` 컬럼의 결측치가 있는 행을 **제거**하라.\n"
       "2. `region` 별 `purchase_amt` **평균**을 구하라.\n"
       "3. 평균이 **가장 높은 지역명**을 출력하라."),
    code("import pandas as pd\nimport numpy as np\n\ndf = pd.read_csv('../data/synthetic/t1_missing_groupby_easy.csv')\nprint(df.shape)\ndf.head()"),
    code("# YOUR CODE HERE\n"),

    md("---\n## Q02 ⭐ 조건 필터링 + 집계\n\n"
       "**데이터:** `data/synthetic/t1_missing_groupby_easy.csv`\n\n"
       "**문제:**\n"
       "1. `gender`가 `'F'`이고 `age`가 **40세 이상**인 고객만 필터링하라.\n"
       "2. 필터링된 고객 중 `grade`별 고객 수를 구하라.\n"
       "3. 결과를 **고객 수 내림차순**으로 정렬하여 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_missing_groupby_easy.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q03 ⭐ 분위수(quantile) 계산\n\n"
       "**데이터:** `data/synthetic/t1_quantile_standard_easy.csv`\n\n"
       "**문제:**\n"
       "1. `math_score`의 **1사분위수(Q1)**, **중앙값(Q2)**, **3사분위수(Q3)**를 구하라.\n"
       "2. `math_score`가 **Q3 이상**인 학생의 수를 구하라.\n"
       "3. 해당 학생들의 `english_score` **평균**을 소수점 둘째 자리까지 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q04 ⭐⭐ 표준화(z-score)\n\n"
       "**데이터:** `data/synthetic/t1_quantile_standard_easy.csv`\n\n"
       "**문제:**\n"
       "1. `math_score`를 **z-score 표준화** 하라 (공식: `(x - mean) / std`).\n"
       "2. 표준화된 값이 **2.0 이상**인 학생의 `student_id`를 출력하라.\n"
       "3. 해당 학생들의 원래 `math_score` 값도 함께 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q05 ⭐⭐ 정규화(min-max)\n\n"
       "**데이터:** `data/synthetic/t1_quantile_standard_easy.csv`\n\n"
       "**문제:**\n"
       "1. `science_score`를 **min-max 정규화** 하라 (공식: `(x - min) / (max - min)`).\n"
       "2. 정규화된 `science_score`의 **평균값**을 소수점 넷째 자리까지 출력하라.\n"
       "3. `class`별 정규화된 science_score 평균을 구하고, 가장 낮은 class를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q06 ⭐⭐ groupby + 집계 + Top-N\n\n"
       "**데이터:** `data/synthetic/t1_groupby_sort_mid.csv`\n\n"
       "**문제:**\n"
       "1. `product_category`별 `total_price` **합계**와 `quantity` **평균**을 구하라.\n"
       "2. `total_price` 합계 기준 **상위 3개** 카테고리를 출력하라.\n"
       "3. 해당 3개 카테고리의 **평균 단가(unit_price)** 도 함께 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_groupby_sort_mid.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q07 ⭐⭐ 날짜 처리 + groupby\n\n"
       "**데이터:** `data/synthetic/t1_groupby_sort_mid.csv`\n\n"
       "**문제:**\n"
       "1. `order_date` 컬럼을 **datetime** 형식으로 변환하라.\n"
       "2. 주문 **월(month)** 을 추출하여 새 컬럼 `order_month`를 만들어라.\n"
       "3. 월별 주문 건수와 총 매출(`total_price` 합계)을 구하고, **매출 내림차순**으로 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_groupby_sort_mid.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q08 ⭐⭐ IQR 이상치 제거 + 부서별 집계\n\n"
       "**데이터:** `data/synthetic/t1_outlier_filter_mid.csv`\n\n"
       "**문제:**\n"
       "1. `salary` 컬럼에 대해 **IQR 방법**으로 이상치를 제거하라.\n"
       "   - 이상치 기준: `Q1 - 1.5*IQR` 미만 또는 `Q3 + 1.5*IQR` 초과\n"
       "2. 이상치 제거 전/후 행 수를 출력하라.\n"
       "3. 이상치 제거 후 `department`별 **평균 급여**를 내림차순으로 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q09 ⭐⭐ 파생변수 생성 + 조건 필터링\n\n"
       "**데이터:** `data/synthetic/t1_outlier_filter_mid.csv`\n\n"
       "**문제:**\n"
       "1. `salary`와 `years_exp`를 이용해 **연봉 대비 경력 비율** 컬럼 `salary_per_year`를 만들어라.\n"
       "   - 공식: `salary / years_exp` (단, years_exp가 0인 경우 NaN 처리)\n"
       "2. `performance_score`가 **3.5 이상**이고 `salary_per_year`가 **전체 중앙값 이상**인 직원을 필터링하라.\n"
       "3. 해당 직원들의 `department`별 인원 수를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q10 ⭐⭐ 비율 계산 + 정렬\n\n"
       "**데이터:** `data/synthetic/t1_ratio_cumsum_mid.csv`\n\n"
       "**문제:**\n"
       "1. 각 행의 **반품률**을 계산하라: `return_rate = returns / sales * 100`\n"
       "2. `category`별 **평균 반품률**을 구하라.\n"
       "3. 평균 반품률이 **가장 높은 카테고리**와 그 값을 소수점 둘째 자리로 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_ratio_cumsum_mid.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q11 ⭐⭐ 누적합(cumsum)\n\n"
       "**데이터:** `data/synthetic/t1_ratio_cumsum_mid.csv`\n\n"
       "**문제:**\n"
       "1. `date` 컬럼을 datetime으로 변환하고 날짜 오름차순으로 정렬하라.\n"
       "2. `category`별로 `sales`의 **누적합** 컬럼 `cum_sales`를 만들어라.\n"
       "3. 각 category에서 누적 매출이 **처음으로 1000을 초과**하는 날짜를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_ratio_cumsum_mid.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q12 ⭐⭐⭐ 피벗 테이블\n\n"
       "**데이터:** `data/synthetic/t1_pivot_merge_hard.csv`\n\n"
       "**문제:**\n"
       "1. `product`를 행(index), `order_date`에서 **월(month)** 을 추출해 열(columns)로 하는\n"
       "   피벗 테이블을 만들어라. 값은 `amount` **합계**.\n"
       "2. 피벗 테이블에서 **전체 합계가 가장 큰 제품명**을 출력하라.\n"
       "3. 해당 제품의 **월별 매출 추이**를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_pivot_merge_hard.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q13 ⭐⭐⭐ 데이터 병합(merge) + 집계\n\n"
       "**데이터:** \n"
       "- `data/synthetic/t1_pivot_merge_hard.csv` (주문 데이터)\n"
       "- `data/synthetic/t1_pivot_merge_sub.csv` (고객 마스터)\n\n"
       "**문제:**\n"
       "1. 두 데이터를 `customer_id` 기준으로 **left join** 하라.\n"
       "2. `membership_grade`별 **총 구매금액**과 **평균 구매금액**을 구하라.\n"
       "3. **Gold** 등급 고객의 총 구매금액을 출력하라."),
    code("df_order = pd.read_csv('../data/synthetic/t1_pivot_merge_hard.csv')\ndf_cust = pd.read_csv('../data/synthetic/t1_pivot_merge_sub.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q14 ⭐⭐⭐ 문자열 처리 + 파생변수\n\n"
       "**데이터:** `data/synthetic/t1_missing_groupby_easy.csv`\n\n"
       "**문제:**\n"
       "1. `customer_id`에서 **숫자 부분만** 추출하여 정수형 컬럼 `cust_num`을 만들어라.\n"
       "   (예: 'C0042' → 42)\n"
       "2. `purchase_amt`를 기준으로 구매 등급 컬럼 `buy_grade`를 만들어라:\n"
       "   - 100,000 미만: `'Low'`\n"
       "   - 100,000 이상 150,000 미만: `'Mid'`\n"
       "   - 150,000 이상: `'High'`\n"
       "3. `buy_grade`별 고객 수를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_missing_groupby_easy.csv')\n\n# YOUR CODE HERE\n"),

    md("---\n## Q15 ⭐⭐⭐ 복합 문제 (이상치 제거 + groupby + 정렬)\n\n"
       "**데이터:** `data/synthetic/t1_outlier_filter_mid.csv`\n\n"
       "**문제:**\n"
       "1. `salary`와 `performance_score` **두 컬럼 모두** IQR 이상치를 제거하라.\n"
       "   (두 조건 모두 만족하는 행만 남김)\n"
       "2. 이상치 제거 후 `department`별로:\n"
       "   - 평균 급여 (`salary` mean)\n"
       "   - 평균 성과점수 (`performance_score` mean)\n"
       "   - 직원 수 (count)\n"
       "3. 평균 성과점수 **내림차순**으로 정렬하여 출력하라.\n"
       "4. **성과점수가 가장 높은 부서**의 평균 급여를 소수점 없이 정수로 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n\n# YOUR CODE HERE\n"),
]

save('T1-QUIZ.ipynb', notebook(t1_quiz_cells))


# ────────────────────────────────────────────────────────────
#  T1 QUIZ ANSWER
# ────────────────────────────────────────────────────────────
t1_ans_cells = [
    md("# 빅데이터분석기사 실기 - 유형 1 정답 및 해설\n\n"
       "> 각 문제의 완전한 풀이 코드와 핵심 포인트를 제공합니다."),

    md("---\n## Q01 ⭐ 정답 - 결측치 처리 + 지역별 평균 구매금액\n\n"
       "**핵심 포인트:**\n"
       "- `dropna(subset=['purchase_amt'])` 로 특정 컬럼 결측치만 제거\n"
       "- `groupby().mean()` 후 `idxmax()` 로 최댓값 인덱스(지역명) 추출"),
    code("import pandas as pd\nimport numpy as np\n\n"
         "df = pd.read_csv('../data/synthetic/t1_missing_groupby_easy.csv')\n"
         "print('원본 행수:', len(df))\n\n"
         "# 1. 결측치 제거\n"
         "df_clean = df.dropna(subset=['purchase_amt'])\n"
         "print('결측치 제거 후 행수:', len(df_clean))\n\n"
         "# 2. 지역별 평균 구매금액\n"
         "region_mean = df_clean.groupby('region')['purchase_amt'].mean()\n"
         "print('\\n지역별 평균 구매금액:')\n"
         "print(region_mean.round(0))\n\n"
         "# 3. 평균이 가장 높은 지역\n"
         "top_region = region_mean.idxmax()\n"
         "print(f'\\n정답: {top_region}')"),

    md("---\n## Q02 ⭐ 정답 - 조건 필터링 + 집계\n\n"
       "**핵심 포인트:**\n"
       "- 복합 조건은 `&` 사용, 각 조건을 `()` 로 묶기\n"
       "- `value_counts()` 또는 `groupby().size()` 로 빈도 계산"),
    code("df = pd.read_csv('../data/synthetic/t1_missing_groupby_easy.csv')\n\n"
         "# 1. 조건 필터링\n"
         "filtered = df[(df['gender'] == 'F') & (df['age'] >= 40)]\n"
         "print(f'필터링 후 행수: {len(filtered)}')\n\n"
         "# 2. grade별 고객 수\n"
         "grade_count = filtered.groupby('grade').size().reset_index(name='count')\n\n"
         "# 3. 내림차순 정렬\n"
         "result = grade_count.sort_values('count', ascending=False)\n"
         "print(result)"),

    md("---\n## Q03 ⭐ 정답 - 분위수(quantile) 계산\n\n"
       "**핵심 포인트:**\n"
       "- `quantile(0.25)`, `quantile(0.5)`, `quantile(0.75)` 사용\n"
       "- 조건 필터 후 다른 컬럼의 통계 계산"),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n\n"
         "# 1. 분위수 계산\n"
         "Q1 = df['math_score'].quantile(0.25)\n"
         "Q2 = df['math_score'].quantile(0.50)\n"
         "Q3 = df['math_score'].quantile(0.75)\n"
         "print(f'Q1(25%): {Q1}')\n"
         "print(f'Q2(50%): {Q2}')\n"
         "print(f'Q3(75%): {Q3}')\n\n"
         "# 2. Q3 이상인 학생 수\n"
         "top_students = df[df['math_score'] >= Q3]\n"
         "print(f'\\nQ3 이상 학생 수: {len(top_students)}')\n\n"
         "# 3. 해당 학생들의 영어 성적 평균\n"
         "eng_mean = top_students['english_score'].mean()\n"
         "print(f'영어 성적 평균: {round(eng_mean, 2)}')"),

    md("---\n## Q04 ⭐⭐ 정답 - 표준화(z-score)\n\n"
       "**핵심 포인트:**\n"
       "- z-score = `(x - mean) / std` → sklearn 쓰지 말고 직접 계산!\n"
       "- `std()` 기본값은 ddof=1 (표본 표준편차)"),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n\n"
         "# 1. z-score 표준화\n"
         "mean_math = df['math_score'].mean()\n"
         "std_math = df['math_score'].std()\n"
         "df['math_z'] = (df['math_score'] - mean_math) / std_math\n\n"
         "# 2. z-score 2.0 이상인 학생\n"
         "high_z = df[df['math_z'] >= 2.0][['student_id', 'math_score', 'math_z']]\n"
         "print('z-score >= 2.0 학생:')\n"
         "print(high_z)"),

    md("---\n## Q05 ⭐⭐ 정답 - 정규화(min-max)\n\n"
       "**핵심 포인트:**\n"
       "- min-max = `(x - min) / (max - min)` → 직접 계산!\n"
       "- 정규화 후 평균은 이론적으로 0~1 사이"),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n\n"
         "# 1. min-max 정규화\n"
         "min_sci = df['science_score'].min()\n"
         "max_sci = df['science_score'].max()\n"
         "df['science_norm'] = (df['science_score'] - min_sci) / (max_sci - min_sci)\n\n"
         "# 2. 정규화된 평균\n"
         "norm_mean = df['science_norm'].mean()\n"
         "print(f'정규화 후 평균: {round(norm_mean, 4)}')\n\n"
         "# 3. class별 정규화 평균, 최솟값 class\n"
         "class_mean = df.groupby('class')['science_norm'].mean()\n"
         "print('\\nclass별 정규화 평균:')\n"
         "print(class_mean.round(4))\n"
         "print(f'\\n가장 낮은 class: {class_mean.idxmin()}')"),

    md("---\n## Q06 ⭐⭐ 정답 - groupby + 집계 + Top-N\n\n"
       "**핵심 포인트:**\n"
       "- `agg()` 에 딕셔너리로 여러 집계 함수 동시 적용\n"
       "- `nlargest()` 또는 `sort_values().head()` 로 Top-N 추출"),
    code("df = pd.read_csv('../data/synthetic/t1_groupby_sort_mid.csv')\n\n"
         "# 1. 카테고리별 집계\n"
         "cat_agg = df.groupby('product_category').agg(\n"
         "    total_sales=('total_price', 'sum'),\n"
         "    avg_quantity=('quantity', 'mean'),\n"
         "    avg_unit_price=('unit_price', 'mean')\n"
         ").reset_index()\n\n"
         "# 2. 총 매출 상위 3개\n"
         "top3 = cat_agg.sort_values('total_sales', ascending=False).head(3)\n"
         "print('총 매출 상위 3개 카테고리:')\n"
         "print(top3.round(0))"),

    md("---\n## Q07 ⭐⭐ 정답 - 날짜 처리 + groupby\n\n"
       "**핵심 포인트:**\n"
       "- `pd.to_datetime()` 으로 변환 후 `.dt.month` 로 월 추출\n"
       "- 월별 집계 후 정렬"),
    code("df = pd.read_csv('../data/synthetic/t1_groupby_sort_mid.csv')\n\n"
         "# 1. datetime 변환\n"
         "df['order_date'] = pd.to_datetime(df['order_date'])\n\n"
         "# 2. 월 추출\n"
         "df['order_month'] = df['order_date'].dt.month\n\n"
         "# 3. 월별 주문 건수 + 총 매출\n"
         "monthly = df.groupby('order_month').agg(\n"
         "    order_count=('order_id', 'count'),\n"
         "    total_sales=('total_price', 'sum')\n"
         ").reset_index()\n\n"
         "result = monthly.sort_values('total_sales', ascending=False)\n"
         "print(result)"),

    md("---\n## Q08 ⭐⭐ 정답 - IQR 이상치 제거 + 부서별 집계\n\n"
       "**핵심 포인트:**\n"
       "- IQR = Q3 - Q1\n"
       "- 이상치 기준: `Q1 - 1.5*IQR` ~ `Q3 + 1.5*IQR` **사이**만 유지\n"
       "- 조건식: `df[(df['col'] >= lower) & (df['col'] <= upper)]`"),
    code("df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n"
         "print(f'원본 행수: {len(df)}')\n\n"
         "# 1. IQR 계산\n"
         "Q1 = df['salary'].quantile(0.25)\n"
         "Q3 = df['salary'].quantile(0.75)\n"
         "IQR = Q3 - Q1\n"
         "lower = Q1 - 1.5 * IQR\n"
         "upper = Q3 + 1.5 * IQR\n"
         "print(f'IQR 범위: {lower:.0f} ~ {upper:.0f}')\n\n"
         "# 이상치 제거\n"
         "df_clean = df[(df['salary'] >= lower) & (df['salary'] <= upper)]\n"
         "print(f'이상치 제거 후 행수: {len(df_clean)}')\n"
         "print(f'제거된 이상치 수: {len(df) - len(df_clean)}')\n\n"
         "# 3. 부서별 평균 급여\n"
         "dept_salary = df_clean.groupby('department')['salary'].mean().sort_values(ascending=False)\n"
         "print('\\n부서별 평균 급여:')\n"
         "print(dept_salary.round(0))"),

    md("---\n## Q09 ⭐⭐ 정답 - 파생변수 생성 + 조건 필터링\n\n"
       "**핵심 포인트:**\n"
       "- 0으로 나누기 방지: `replace(0, np.nan)` 또는 `where()` 사용\n"
       "- 복합 조건 필터링시 각 조건 `()` 로 묶기"),
    code("df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n\n"
         "# 1. 연봉 대비 경력 비율 (0 경력 → NaN)\n"
         "df['salary_per_year'] = df['salary'] / df['years_exp'].replace(0, np.nan)\n\n"
         "# 2. 필터링 조건\n"
         "median_spy = df['salary_per_year'].median()\n"
         "print(f'salary_per_year 중앙값: {median_spy:.0f}')\n\n"
         "filtered = df[\n"
         "    (df['performance_score'] >= 3.5) &\n"
         "    (df['salary_per_year'] >= median_spy)\n"
         "]\n"
         "print(f'필터링 후 인원: {len(filtered)}')\n\n"
         "# 3. 부서별 인원 수\n"
         "dept_count = filtered.groupby('department').size().reset_index(name='count')\n"
         "print(dept_count)"),

    md("---\n## Q10 ⭐⭐ 정답 - 비율 계산 + 정렬\n\n"
       "**핵심 포인트:**\n"
       "- 비율 컬럼 먼저 만들고 groupby 집계\n"
       "- `idxmax()` 로 최댓값 카테고리 추출"),
    code("df = pd.read_csv('../data/synthetic/t1_ratio_cumsum_mid.csv')\n\n"
         "# 1. 반품률 계산\n"
         "df['return_rate'] = df['returns'] / df['sales'] * 100\n\n"
         "# 2. 카테고리별 평균 반품률\n"
         "cat_return = df.groupby('category')['return_rate'].mean()\n"
         "print('카테고리별 평균 반품률:')\n"
         "print(cat_return.round(2))\n\n"
         "# 3. 가장 높은 카테고리\n"
         "top_cat = cat_return.idxmax()\n"
         "top_val = cat_return.max()\n"
         "print(f'\\n정답: {top_cat} ({round(top_val, 2)}%)')"),

    md("---\n## Q11 ⭐⭐ 정답 - 누적합(cumsum)\n\n"
       "**핵심 포인트:**\n"
       "- `sort_values()` 로 날짜 정렬 먼저!\n"
       "- `groupby()['col'].cumsum()` 으로 그룹별 누적합\n"
       "- `>=` 조건 후 `groupby().first()` 로 첫 번째 날짜 추출"),
    code("df = pd.read_csv('../data/synthetic/t1_ratio_cumsum_mid.csv')\n\n"
         "# 1. datetime 변환 + 정렬\n"
         "df['date'] = pd.to_datetime(df['date'])\n"
         "df = df.sort_values('date').reset_index(drop=True)\n\n"
         "# 2. 카테고리별 누적합\n"
         "df['cum_sales'] = df.groupby('category')['sales'].cumsum()\n\n"
         "# 3. 처음으로 1000 초과하는 날짜\n"
         "over_1000 = df[df['cum_sales'] > 1000]\n"
         "first_over = over_1000.groupby('category')['date'].first()\n"
         "print('누적 매출이 처음 1000 초과 날짜:')\n"
         "print(first_over)"),

    md("---\n## Q12 ⭐⭐⭐ 정답 - 피벗 테이블\n\n"
       "**핵심 포인트:**\n"
       "- `pd.pivot_table(df, values=, index=, columns=, aggfunc=)` 형태\n"
       "- `sum(axis=1)` 으로 행 합계 계산 후 `idxmax()`"),
    code("df = pd.read_csv('../data/synthetic/t1_pivot_merge_hard.csv')\n\n"
         "# 1. 월 추출\n"
         "df['order_date'] = pd.to_datetime(df['order_date'])\n"
         "df['month'] = df['order_date'].dt.month\n\n"
         "# 피벗 테이블 생성\n"
         "pivot = pd.pivot_table(\n"
         "    df,\n"
         "    values='amount',\n"
         "    index='product',\n"
         "    columns='month',\n"
         "    aggfunc='sum',\n"
         "    fill_value=0\n"
         ")\n"
         "print('피벗 테이블 (일부):')\n"
         "print(pivot.head())\n\n"
         "# 2. 전체 합계 가장 큰 제품\n"
         "pivot['total'] = pivot.sum(axis=1)\n"
         "top_product = pivot['total'].idxmax()\n"
         "print(f'\\n총 매출 1위 제품: {top_product}')\n\n"
         "# 3. 해당 제품 월별 추이\n"
         "print('\\n월별 매출 추이:')\n"
         "print(pivot.loc[top_product].drop('total'))"),

    md("---\n## Q13 ⭐⭐⭐ 정답 - 데이터 병합(merge) + 집계\n\n"
       "**핵심 포인트:**\n"
       "- `pd.merge(left, right, on=키, how='left')` 형태\n"
       "- 병합 후 결측치 확인 (매칭 안 된 행 주의)\n"
       "- 특정 그룹 값 추출: `loc[그룹명]` 또는 `query()`"),
    code("df_order = pd.read_csv('../data/synthetic/t1_pivot_merge_hard.csv')\n"
         "df_cust = pd.read_csv('../data/synthetic/t1_pivot_merge_sub.csv')\n\n"
         "# 1. left join\n"
         "merged = pd.merge(df_order, df_cust, on='customer_id', how='left')\n"
         "print(f'병합 후 행수: {len(merged)}')\n"
         "print(f'membership_grade 결측: {merged[\"membership_grade\"].isna().sum()}')\n\n"
         "# 2. 등급별 집계\n"
         "grade_agg = merged.groupby('membership_grade')['amount'].agg(\n"
         "    total_amount='sum',\n"
         "    avg_amount='mean'\n"
         ").reset_index()\n"
         "print('\\n등급별 구매 집계:')\n"
         "print(grade_agg.round(0))\n\n"
         "# 3. Gold 등급 총 구매금액\n"
         "gold_total = grade_agg.loc[grade_agg['membership_grade']=='Gold', 'total_amount'].values[0]\n"
         "print(f'\\nGold 등급 총 구매금액: {int(gold_total):,}')"),

    md("---\n## Q14 ⭐⭐⭐ 정답 - 문자열 처리 + 파생변수\n\n"
       "**핵심 포인트:**\n"
       "- `str.extract(r'(\\d+)')` 로 숫자 부분 추출, `.astype(int)` 변환\n"
       "- `pd.cut()` 또는 `np.where()` / `np.select()` 로 구간 분류"),
    code("df = pd.read_csv('../data/synthetic/t1_missing_groupby_easy.csv')\n\n"
         "# 1. customer_id에서 숫자 추출\n"
         "df['cust_num'] = df['customer_id'].str.extract(r'(\\d+)').astype(int)\n"
         "print(df[['customer_id', 'cust_num']].head())\n\n"
         "# 2. 구매 등급 생성 (pd.cut 이용)\n"
         "conditions = [\n"
         "    df['purchase_amt'] < 100000,\n"
         "    (df['purchase_amt'] >= 100000) & (df['purchase_amt'] < 150000),\n"
         "    df['purchase_amt'] >= 150000\n"
         "]\n"
         "choices = ['Low', 'Mid', 'High']\n"
         "df['buy_grade'] = np.select(conditions, choices, default='Unknown')\n\n"
         "# 3. buy_grade별 고객 수\n"
         "print('\\nbuy_grade별 고객 수:')\n"
         "print(df['buy_grade'].value_counts())"),

    md("---\n## Q15 ⭐⭐⭐ 정답 - 복합 문제\n\n"
       "**핵심 포인트:**\n"
       "- 두 컬럼 모두 IQR 필터 적용 시 조건을 `&` 로 결합\n"
       "- `agg()` 에 여러 함수 동시 적용\n"
       "- 결과에서 특정 행 값 추출: `.iloc[0]` 또는 `.values[0]`"),
    code("df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n\n"
         "# 1. salary IQR 필터\n"
         "def iqr_filter(series):\n"
         "    Q1, Q3 = series.quantile(0.25), series.quantile(0.75)\n"
         "    IQR = Q3 - Q1\n"
         "    return (series >= Q1 - 1.5*IQR) & (series <= Q3 + 1.5*IQR)\n\n"
         "mask = iqr_filter(df['salary']) & iqr_filter(df['performance_score'])\n"
         "df_clean = df[mask]\n"
         "print(f'이상치 제거 전: {len(df)}, 후: {len(df_clean)}')\n\n"
         "# 2. 부서별 집계\n"
         "result = df_clean.groupby('department').agg(\n"
         "    avg_salary=('salary', 'mean'),\n"
         "    avg_perf=('performance_score', 'mean'),\n"
         "    count=('employee_id', 'count')\n"
         ").reset_index()\n\n"
         "# 3. 성과점수 내림차순 정렬\n"
         "result = result.sort_values('avg_perf', ascending=False)\n"
         "print(result.round(2))\n\n"
         "# 4. 1위 부서 평균 급여\n"
         "top_dept_salary = result.iloc[0]['avg_salary']\n"
         "print(f'\\n성과 1위 부서 평균 급여: {int(top_dept_salary)}')"),
]

save('T1-QUIZ-ANSWER.ipynb', notebook(t1_ans_cells))


# ────────────────────────────────────────────────────────────
#  T2 QUIZ (문제만)
# ────────────────────────────────────────────────────────────
t2_quiz_cells = [
    md("# 빅데이터분석기사 실기 - 유형 2 추가 연습 문제\n\n"
       "> **지시사항:** 각 문제의 `# YOUR CODE HERE` 부분에 코드를 작성하세요.  \n"
       "> 정답 및 해설은 **T2-QUIZ-ANSWER.ipynb** 에서 확인하세요.\n\n"
       "| 번호 | 유형 | 난이도 | 특징 |\n"
       "|------|------|--------|------|\n"
       "| Q01 | 분류 | ⭐⭐ | 기본 SOP + 다중 모델 비교 |\n"
       "| Q02 | 회귀 | ⭐⭐ | 기본 SOP + 다중 모델 비교 |\n"
       "| Q03 | 분류 | ⭐⭐⭐ | Dirty 데이터 전처리 + 앙상블 |\n"
       "| Q04 | 회귀 | ⭐⭐⭐ | Dirty 데이터 전처리 + 튜닝 |\n"),

    md("---\n## Q01 ⭐⭐ 분류 - 기본 SOP\n\n"
       "**데이터:** `data/builtin/breast_cancer_raw.csv`\n\n"
       "**문제:** 유방암 데이터를 이용하여 악성/양성 분류 모델을 구축하라.\n\n"
       "**요구사항:**\n"
       "1. 데이터 로드 및 기본 정보 확인 (shape, dtypes, 결측치)\n"
       "2. 특성(X)과 타겟(y) 분리 후 7:3으로 학습/테스트 분할 (`stratify=y`, `random_state=42`)\n"
       "3. 학습 데이터 결측치: 중앙값으로 대체\n"
       "4. **RandomForestClassifier** (`n_estimators=100, random_state=42`) 으로 학습\n"
       "5. 테스트 예측 확률(`predict_proba`) 저장 → `result_cls_q01.csv`\n"
       "6. ROC AUC 점수 출력"),
    code("import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\n\n# YOUR CODE HERE\n"),

    md("---\n## Q02 ⭐⭐ 회귀 - 기본 SOP\n\n"
       "**데이터:** `data/builtin/diabetes_raw.csv`\n\n"
       "**문제:** 당뇨병 데이터를 이용하여 혈당 수치 예측 모델을 구축하라.\n\n"
       "**요구사항:**\n"
       "1. 데이터 로드 및 기본 정보 확인\n"
       "2. 특성(X)과 타겟(y, `target` 컬럼) 분리 후 8:2로 학습/테스트 분할 (`random_state=42`)\n"
       "3. 결측치: 학습 데이터 중앙값으로 대체\n"
       "4. **RandomForestRegressor** (`n_estimators=100, random_state=42`) 으로 학습\n"
       "5. 테스트 예측값 저장 → `result_reg_q02.csv`\n"
       "6. RMSE 출력"),
    code("import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestRegressor\nfrom sklearn.metrics import mean_squared_error\n\n# YOUR CODE HERE\n"),

    md("---\n## Q03 ⭐⭐⭐ 분류 - Dirty 데이터 + 다중 모델\n\n"
       "**데이터:** `data/synthetic/t2_breast_cancer_dirty_v1.csv`\n\n"
       "**문제:** 오염된 유방암 데이터로 분류 모델을 구축하라.\n\n"
       "**요구사항:**\n"
       "1. 데이터 로드 → ID 컬럼(`sample_id`) 및 비수치 컬럼(`radius_group`, `measurement_date`) 제거\n"
       "2. 타겟(`target`) 분리, 나머지 수치형 데이터 사용\n"
       "3. 결측치: 각 컬럼의 **중앙값**으로 대체\n"
       "4. 7:3 분할 (`stratify=y`, `random_state=42`)\n"
       "5. 다음 **3개 모델** 학습 및 ROC AUC 비교:\n"
       "   - `RandomForestClassifier(n_estimators=100, random_state=42)`\n"
       "   - `GradientBoostingClassifier(n_estimators=100, random_state=42)`\n"
       "   - `LogisticRegression(max_iter=1000, random_state=42)` (스케일링 필요)\n"
       "6. 가장 높은 AUC를 보인 모델의 예측 결과 저장 → `result_cls_q03.csv`"),
    code("import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.metrics import roc_auc_score\n\n# YOUR CODE HERE\n"),

    md("---\n## Q04 ⭐⭐⭐ 회귀 - Dirty 데이터 + 전처리\n\n"
       "**데이터:** `data/synthetic/t2_diabetes_dirty_v1.csv`\n\n"
       "**문제:** 오염된 당뇨병 데이터로 회귀 모델을 구축하라.\n\n"
       "**요구사항:**\n"
       "1. 데이터 로드 → ID 컬럼(`patient_id`), 범주형(`bmi_group`, `visit_date`) 제거\n"
       "2. 남은 컬럼 중 **수치형 변환 불가 컬럼 처리**: `pd.to_numeric(errors='coerce')`로 변환\n"
       "3. 타겟(`target`) 분리\n"
       "4. 결측치: 각 컬럼 **중앙값**으로 대체\n"
       "5. 8:2 분할 (`random_state=42`)\n"
       "6. 다음 **2개 모델** 학습 및 RMSE 비교:\n"
       "   - `RandomForestRegressor(n_estimators=100, random_state=42)`\n"
       "   - `GradientBoostingRegressor(n_estimators=100, random_state=42)`\n"
       "7. RMSE가 낮은 모델의 예측값 저장 → `result_reg_q04.csv`\n"
       "8. 두 모델의 RMSE 비교 출력"),
    code("import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor\nfrom sklearn.metrics import mean_squared_error\n\n# YOUR CODE HERE\n"),
]

save('T2-QUIZ.ipynb', notebook(t2_quiz_cells))


# ────────────────────────────────────────────────────────────
#  T2 QUIZ ANSWER
# ────────────────────────────────────────────────────────────
t2_ans_cells = [
    md("# 빅데이터분석기사 실기 - 유형 2 정답 및 해설"),

    md("---\n## Q01 ⭐⭐ 정답 - 분류 기본 SOP\n\n"
       "**핵심 포인트:**\n"
       "- `stratify=y` 로 클래스 비율 유지\n"
       "- 결측치는 **학습 데이터의 중앙값**으로 테스트 데이터도 대체\n"
       "- 분류 제출은 `predict_proba()[:,1]` (양성 클래스 확률)"),
    code("import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\n\n"
         "# 1. 데이터 로드\n"
         "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n"
         "print(f'Shape: {df.shape}')\n"
         "print(f'결측치: {df.isnull().sum().sum()}')\n\n"
         "# 2. X, y 분리 및 분할\n"
         "X = df.drop('target', axis=1)\n"
         "y = df['target']\n"
         "X_train, X_test, y_train, y_test = train_test_split(\n"
         "    X, y, test_size=0.3, random_state=42, stratify=y\n"
         ")\n"
         "print(f'Train: {X_train.shape}, Test: {X_test.shape}')\n\n"
         "# 3. 결측치 처리 (학습 중앙값 기준)\n"
         "train_median = X_train.median()\n"
         "X_train = X_train.fillna(train_median)\n"
         "X_test = X_test.fillna(train_median)\n\n"
         "# 4. 모델 학습\n"
         "model = RandomForestClassifier(n_estimators=100, random_state=42)\n"
         "model.fit(X_train, y_train)\n\n"
         "# 5. 예측 및 저장\n"
         "pred_proba = model.predict_proba(X_test)[:, 1]\n"
         "result = pd.DataFrame({'pred': pred_proba})\n"
         "result.to_csv('../notebooks/result_cls_q01.csv', index=False)\n"
         "print('저장 완료: result_cls_q01.csv')\n\n"
         "# 6. ROC AUC\n"
         "auc = roc_auc_score(y_test, pred_proba)\n"
         "print(f'ROC AUC: {auc:.4f}')"),

    md("---\n## Q02 ⭐⭐ 정답 - 회귀 기본 SOP\n\n"
       "**핵심 포인트:**\n"
       "- 회귀는 `stratify` 없음\n"
       "- 제출은 `predict()` (확률 아님)\n"
       "- RMSE = `mean_squared_error(..., squared=False)` 또는 `np.sqrt(mse)`"),
    code("import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestRegressor\nfrom sklearn.metrics import mean_squared_error\n\n"
         "# 1. 데이터 로드\n"
         "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n"
         "print(f'Shape: {df.shape}')\n\n"
         "# 2. X, y 분리\n"
         "X = df.drop('target', axis=1)\n"
         "y = df['target']\n"
         "X_train, X_test, y_train, y_test = train_test_split(\n"
         "    X, y, test_size=0.2, random_state=42\n"
         ")\n\n"
         "# 3. 결측치 처리\n"
         "train_median = X_train.median()\n"
         "X_train = X_train.fillna(train_median)\n"
         "X_test = X_test.fillna(train_median)\n\n"
         "# 4. 모델 학습\n"
         "model = RandomForestRegressor(n_estimators=100, random_state=42)\n"
         "model.fit(X_train, y_train)\n\n"
         "# 5. 예측 및 저장\n"
         "pred = model.predict(X_test)\n"
         "result = pd.DataFrame({'pred': pred})\n"
         "result.to_csv('../notebooks/result_reg_q02.csv', index=False)\n\n"
         "# 6. RMSE\n"
         "rmse = np.sqrt(mean_squared_error(y_test, pred))\n"
         "print(f'RMSE: {rmse:.4f}')"),

    md("---\n## Q03 ⭐⭐⭐ 정답 - Dirty 데이터 분류\n\n"
       "**핵심 포인트:**\n"
       "- ID·날짜·그룹 컬럼 먼저 제거\n"
       "- `pd.to_numeric(errors='coerce')` 로 비수치 강제 변환\n"
       "- LogisticRegression 은 **StandardScaler 적용 필수**\n"
       "- 모델별 AUC 비교 후 최고 모델 선택"),
    code("import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.metrics import roc_auc_score\n\n"
         "# 1. 데이터 로드 및 불필요 컬럼 제거\n"
         "df = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n"
         "drop_cols = ['sample_id', 'radius_group', 'measurement_date']\n"
         "df = df.drop(columns=drop_cols)\n\n"
         "# 수치형 강제 변환\n"
         "for col in df.columns:\n"
         "    if col != 'target':\n"
         "        df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
         "# 2. X, y 분리\n"
         "X = df.drop('target', axis=1)\n"
         "y = df['target']\n\n"
         "# 3. 결측치 처리 (임시 - 분할 후 재처리)\n"
         "X_train, X_test, y_train, y_test = train_test_split(\n"
         "    X, y, test_size=0.3, random_state=42, stratify=y\n"
         ")\n"
         "train_median = X_train.median()\n"
         "X_train = X_train.fillna(train_median)\n"
         "X_test = X_test.fillna(train_median)\n\n"
         "# 4. 스케일링 (LogisticRegression용)\n"
         "scaler = StandardScaler()\n"
         "X_train_sc = scaler.fit_transform(X_train)\n"
         "X_test_sc = scaler.transform(X_test)\n\n"
         "# 5. 모델 학습 및 AUC 비교\n"
         "models = {\n"
         "    'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42),\n"
         "    'GradientBoosting': GradientBoostingClassifier(n_estimators=100, random_state=42),\n"
         "    'LogisticRegression': LogisticRegression(max_iter=1000, random_state=42),\n"
         "}\n"
         "results = {}\n"
         "for name, m in models.items():\n"
         "    Xtr = X_train_sc if name == 'LogisticRegression' else X_train\n"
         "    Xte = X_test_sc if name == 'LogisticRegression' else X_test\n"
         "    m.fit(Xtr, y_train)\n"
         "    proba = m.predict_proba(Xte)[:, 1]\n"
         "    auc = roc_auc_score(y_test, proba)\n"
         "    results[name] = (auc, proba, Xte)\n"
         "    print(f'{name}: AUC = {auc:.4f}')\n\n"
         "# 6. 최고 모델 선택 및 저장\n"
         "best_name = max(results, key=lambda k: results[k][0])\n"
         "best_proba = results[best_name][1]\n"
         "print(f'\\n최고 모델: {best_name}')\n"
         "pd.DataFrame({'pred': best_proba}).to_csv('../notebooks/result_cls_q03.csv', index=False)\n"
         "print('저장 완료: result_cls_q03.csv')"),

    md("---\n## Q04 ⭐⭐⭐ 정답 - Dirty 데이터 회귀\n\n"
       "**핵심 포인트:**\n"
       "- `pd.to_numeric(errors='coerce')` 로 문자열 섞인 수치형 처리\n"
       "- 범주형/날짜 컬럼 제거 후 수치형만 사용\n"
       "- 모델별 RMSE 비교, 낮은 쪽 선택"),
    code("import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor\nfrom sklearn.metrics import mean_squared_error\n\n"
         "# 1. 데이터 로드\n"
         "df = pd.read_csv('../data/synthetic/t2_diabetes_dirty_v1.csv')\n"
         "print(f'원본 shape: {df.shape}')\n"
         "print(df.dtypes)\n\n"
         "# 불필요 컬럼 제거\n"
         "drop_cols = ['patient_id', 'bmi_group', 'visit_date']\n"
         "df = df.drop(columns=drop_cols)\n\n"
         "# 2. 수치형 강제 변환\n"
         "for col in df.columns:\n"
         "    if col != 'target':\n"
         "        df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
         "# 3. X, y 분리\n"
         "X = df.drop('target', axis=1)\n"
         "y = df['target']\n\n"
         "# 4. 분할 및 결측치 처리\n"
         "X_train, X_test, y_train, y_test = train_test_split(\n"
         "    X, y, test_size=0.2, random_state=42\n"
         ")\n"
         "train_median = X_train.median()\n"
         "X_train = X_train.fillna(train_median)\n"
         "X_test = X_test.fillna(train_median)\n\n"
         "# 5-6. 모델 학습 및 RMSE 비교\n"
         "models = {\n"
         "    'RandomForest': RandomForestRegressor(n_estimators=100, random_state=42),\n"
         "    'GradientBoosting': GradientBoostingRegressor(n_estimators=100, random_state=42),\n"
         "}\n"
         "rmse_results = {}\n"
         "for name, m in models.items():\n"
         "    m.fit(X_train, y_train)\n"
         "    pred = m.predict(X_test)\n"
         "    rmse = np.sqrt(mean_squared_error(y_test, pred))\n"
         "    rmse_results[name] = (rmse, pred)\n"
         "    print(f'{name}: RMSE = {rmse:.4f}')\n\n"
         "# 7. RMSE 낮은 모델 선택 및 저장\n"
         "best = min(rmse_results, key=lambda k: rmse_results[k][0])\n"
         "best_pred = rmse_results[best][1]\n"
         "print(f'\\n최고 모델 (RMSE 최소): {best}')\n"
         "pd.DataFrame({'pred': best_pred}).to_csv('../notebooks/result_reg_q04.csv', index=False)\n"
         "print('저장 완료: result_reg_q04.csv')"),
]

save('T2-QUIZ-ANSWER.ipynb', notebook(t2_ans_cells))


# ────────────────────────────────────────────────────────────
#  T3 QUIZ (문제만)
# ────────────────────────────────────────────────────────────
t3_quiz_cells = [
    md("# 빅데이터분석기사 실기 - 유형 3 추가 연습 문제\n\n"
       "> **지시사항:** 각 문제의 `# YOUR CODE HERE` 부분에 코드를 작성하세요.  \n"
       "> 정답 및 해설은 **T3-QUIZ-ANSWER.ipynb** 에서 확인하세요.\n\n"
       "**검정 선택 요약표:**\n\n"
       "| 상황 | 검정 |\n"
       "|------|------|\n"
       "| 독립 2그룹, 수치형 | 독립표본 t-검정 (or Mann-Whitney U) |\n"
       "| 대응 2그룹 (전후) | 대응표본 t-검정 (or Wilcoxon) |\n"
       "| 3그룹 이상, 수치형 | 일원분산분석 ANOVA (or Kruskal-Wallis) |\n"
       "| 범주형 vs 범주형 | 카이제곱 검정 |\n"
       "| 두 변수 선형관계 | 피어슨/스피어만 상관분석 |\n"
       "| 수치 예측 (다중) | OLS 회귀분석 |\n"
       "| 이진 분류 | 로지스틱 회귀 |\n"
       "| 정규성 확인 | Shapiro-Wilk 검정 |\n"),

    md("---\n## Q01 ⭐ 독립표본 t-검정\n\n"
       "**데이터:** `data/synthetic/t3_ttest_independent_v1.csv`\n\n"
       "**문제:** A반과 B반 학생의 시험 점수에 유의미한 차이가 있는지 검정하라.\n\n"
       "**요구사항:**\n"
       "1. A, B 그룹 데이터를 각각 분리하라.\n"
       "2. **귀무가설(H0):** A반과 B반의 평균 점수는 같다.\n"
       "3. 독립표본 t-검정 수행 (유의수준 α = 0.05)\n"
       "4. t-통계량, p-value, 검정 결과(기각/채택)를 출력하라.\n"
       "5. 두 그룹의 평균 점수를 각각 출력하라."),
    code("import pandas as pd\nimport numpy as np\nfrom scipy import stats\n\ndf = pd.read_csv('../data/synthetic/t3_ttest_independent_v1.csv')\nprint(df.head())\nprint(df['group'].value_counts())\n\n# YOUR CODE HERE\n"),

    md("---\n## Q02 ⭐ 대응표본 t-검정\n\n"
       "**데이터:** `data/synthetic/t3_ttest_paired_v1.csv`\n\n"
       "**문제:** 교육 프로그램 전/후 점수 차이가 유의미한지 검정하라.\n\n"
       "**요구사항:**\n"
       "1. **귀무가설(H0):** 교육 전후 점수 차이의 평균은 0이다.\n"
       "2. 대응표본 t-검정 수행 (α = 0.05)\n"
       "3. t-통계량, p-value, 검정 결과를 출력하라.\n"
       "4. 교육 전후 평균 점수와 **평균 향상 점수**를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t3_ttest_paired_v1.csv')\nprint(df.head())\n\n# YOUR CODE HERE\n"),

    md("---\n## Q03 ⭐ 카이제곱 검정\n\n"
       "**데이터:** `data/synthetic/t3_chi_square_v1.csv`\n\n"
       "**문제:** 성별(gender)과 선호도(preference) 사이에 연관성이 있는지 검정하라.\n\n"
       "**요구사항:**\n"
       "1. 교차표(contingency table)를 생성하라.\n"
       "2. **귀무가설(H0):** 성별과 선호도는 독립적이다.\n"
       "3. 카이제곱 검정 수행 (α = 0.05)\n"
       "4. 카이제곱 통계량, p-value, 자유도, 검정 결과를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t3_chi_square_v1.csv')\nprint(df.head())\nprint(df.value_counts())\n\n# YOUR CODE HERE\n"),

    md("---\n## Q04 ⭐ 일원분산분석 (ANOVA)\n\n"
       "**데이터:** `data/synthetic/t3_anova_v1.csv`\n\n"
       "**문제:** 세 그룹(A, B, C)의 평균 값이 유의미하게 다른지 검정하라.\n\n"
       "**요구사항:**\n"
       "1. 각 그룹 데이터를 분리하라.\n"
       "2. **귀무가설(H0):** 세 그룹의 모평균은 모두 같다.\n"
       "3. 일원분산분석(One-way ANOVA) 수행 (α = 0.05)\n"
       "4. F-통계량, p-value, 검정 결과를 출력하라.\n"
       "5. 각 그룹의 평균과 표준편차를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t3_anova_v1.csv')\nprint(df.head())\nprint(df['group'].value_counts())\n\n# YOUR CODE HERE\n"),

    md("---\n## Q05 ⭐⭐ 상관분석\n\n"
       "**데이터:** `data/synthetic/t3_correlation_v1.csv`\n\n"
       "**문제:** 공부 시간, 수면 시간, 시험 점수 간의 상관관계를 분석하라.\n\n"
       "**요구사항:**\n"
       "1. `study_hours`와 `exam_score` 간 **피어슨 상관분석** 수행\n"
       "   - H0: 두 변수 사이에 상관관계가 없다 (ρ = 0)\n"
       "2. `sleep_hours`와 `exam_score` 간 피어슨 상관분석 수행\n"
       "3. 각각의 상관계수, p-value, 검정 결과를 출력하라.\n"
       "4. 상관계수 해석: |r| > 0.7 강한, 0.4~0.7 중간, < 0.4 약한 상관관계"),
    code("df = pd.read_csv('../data/synthetic/t3_correlation_v1.csv')\nprint(df.describe())\n\n# YOUR CODE HERE\n"),

    md("---\n## Q06 ⭐⭐ OLS 다중 회귀분석\n\n"
       "**데이터:** `data/synthetic/t3_ols_regression_v1.csv`\n\n"
       "**문제:** x1, x2, x3가 y에 미치는 영향을 OLS 회귀분석으로 분석하라.\n\n"
       "**요구사항:**\n"
       "1. `statsmodels.api`를 사용하여 OLS 회귀분석을 수행하라.\n"
       "   - **주의:** `sm.add_constant(X)` 로 상수항 추가 필수!\n"
       "2. 회귀 결과에서 다음을 출력하라:\n"
       "   - 각 변수의 회귀계수(coef)와 p-value\n"
       "   - R-squared\n"
       "3. **유의수준 0.05에서 유의한 변수**를 출력하라."),
    code("import pandas as pd\nimport statsmodels.api as sm\n\ndf = pd.read_csv('../data/synthetic/t3_ols_regression_v1.csv')\nprint(df.head())\nprint(df.describe())\n\n# YOUR CODE HERE\n"),

    md("---\n## Q07 ⭐⭐ 로지스틱 회귀분석\n\n"
       "**데이터:** `data/synthetic/t3_logistic_v1.csv`\n\n"
       "**문제:** age, income, gender가 구매 여부(purchased)에 미치는 영향을 분석하라.\n\n"
       "**요구사항:**\n"
       "1. `statsmodels.api`의 `Logit`으로 로지스틱 회귀분석을 수행하라.\n"
       "2. 각 변수의 **회귀계수(coef)**, **p-value**, **오즈비(odds ratio = exp(coef))** 를 출력하라.\n"
       "3. 유의수준 0.05에서 유의한 변수를 출력하라.\n"
       "4. `age` 1 증가 시 구매 확률에 미치는 영향을 오즈비로 해석하라."),
    code("import pandas as pd\nimport numpy as np\nimport statsmodels.api as sm\n\ndf = pd.read_csv('../data/synthetic/t3_logistic_v1.csv')\nprint(df.head())\nprint(df['purchased'].value_counts())\n\n# YOUR CODE HERE\n"),

    md("---\n## Q08 ⭐⭐ 정규성 검정 + 비모수 검정\n\n"
       "**데이터:** `data/synthetic/t3_normality_nonparam_v1.csv`\n\n"
       "**문제:** 두 그룹의 분포를 확인하고 적절한 검정을 수행하라.\n\n"
       "**요구사항:**\n"
       "1. 각 그룹(A, B)에 대해 **Shapiro-Wilk 정규성 검정**을 수행하라.\n"
       "2. 정규성 검정 결과에 따라 적절한 검정 방법을 선택하라:\n"
       "   - 정규: 독립표본 t-검정\n"
       "   - 비정규: Mann-Whitney U 검정\n"
       "3. 선택한 검정의 통계량, p-value, 결론을 출력하라."),
    code("from scipy import stats\nimport pandas as pd\n\ndf = pd.read_csv('../data/synthetic/t3_normality_nonparam_v1.csv')\nprint(df.head())\nprint(df['group'].value_counts())\n\n# YOUR CODE HERE\n"),
]

save('T3-QUIZ.ipynb', notebook(t3_quiz_cells))


# ────────────────────────────────────────────────────────────
#  T3 QUIZ ANSWER
# ────────────────────────────────────────────────────────────
t3_ans_cells = [
    md("# 빅데이터분석기사 실기 - 유형 3 정답 및 해설\n\n"
       "> **핵심 원칙:** p-value < 0.05 → 귀무가설 **기각** (통계적으로 유의미한 차이/관계 존재)\n\n"
       "> p-value ≥ 0.05 → 귀무가설 **채택** (통계적으로 유의미한 차이/관계 없음)"),

    md("---\n## Q01 ⭐ 정답 - 독립표본 t-검정\n\n"
       "**핵심 포인트:**\n"
       "- `ttest_ind(group_a, group_b)` 사용\n"
       "- p < 0.05 → H0 기각 → 두 그룹 평균에 유의한 차이 있음"),
    code("import pandas as pd\nfrom scipy import stats\n\n"
         "df = pd.read_csv('../data/synthetic/t3_ttest_independent_v1.csv')\n\n"
         "# 1. 그룹 분리\n"
         "group_a = df[df['group'] == 'A']['score']\n"
         "group_b = df[df['group'] == 'B']['score']\n\n"
         "# 2. 독립표본 t-검정\n"
         "t_stat, p_val = stats.ttest_ind(group_a, group_b)\n\n"
         "print(f't-통계량: {t_stat:.4f}')\n"
         "print(f'p-value: {p_val:.4f}')\n"
         "print()\n"
         "alpha = 0.05\n"
         "if p_val < alpha:\n"
         "    print('결론: 귀무가설 기각 → A반과 B반 평균 점수에 유의한 차이가 있다.')\n"
         "else:\n"
         "    print('결론: 귀무가설 채택 → A반과 B반 평균 점수에 유의한 차이가 없다.')\n\n"
         "# 5. 그룹별 평균\n"
         "print(f'\\nA반 평균: {group_a.mean():.2f}')\n"
         "print(f'B반 평균: {group_b.mean():.2f}')"),

    md("---\n## Q02 ⭐ 정답 - 대응표본 t-검정\n\n"
       "**핵심 포인트:**\n"
       "- `ttest_rel(before, after)` 사용 (같은 대상의 전후 비교)\n"
       "- `after - before` 평균으로 향상도 계산"),
    code("import pandas as pd\nfrom scipy import stats\n\n"
         "df = pd.read_csv('../data/synthetic/t3_ttest_paired_v1.csv')\n\n"
         "# 대응표본 t-검정\n"
         "t_stat, p_val = stats.ttest_rel(df['before'], df['after'])\n\n"
         "print(f't-통계량: {t_stat:.4f}')\n"
         "print(f'p-value: {p_val:.4f}')\n"
         "print()\n"
         "if p_val < 0.05:\n"
         "    print('결론: 귀무가설 기각 → 교육 전후 점수에 유의한 차이가 있다.')\n"
         "else:\n"
         "    print('결론: 귀무가설 채택 → 교육 전후 점수에 유의한 차이가 없다.')\n\n"
         "# 향상 점수\n"
         "print(f'\\n교육 전 평균: {df[\"before\"].mean():.2f}')\n"
         "print(f'교육 후 평균: {df[\"after\"].mean():.2f}')\n"
         "print(f'평균 향상 점수: {(df[\"after\"] - df[\"before\"]).mean():.2f}')"),

    md("---\n## Q03 ⭐ 정답 - 카이제곱 검정\n\n"
       "**핵심 포인트:**\n"
       "- `pd.crosstab()` 으로 교차표 생성\n"
       "- `chi2_contingency(crosstab)` → (chi2, p, dof, expected) 반환"),
    code("import pandas as pd\nfrom scipy.stats import chi2_contingency\n\n"
         "df = pd.read_csv('../data/synthetic/t3_chi_square_v1.csv')\n\n"
         "# 1. 교차표 생성\n"
         "crosstab = pd.crosstab(df['gender'], df['preference'])\n"
         "print('교차표:')\n"
         "print(crosstab)\n\n"
         "# 2. 카이제곱 검정\n"
         "chi2, p_val, dof, expected = chi2_contingency(crosstab)\n\n"
         "print(f'\\n카이제곱 통계량: {chi2:.4f}')\n"
         "print(f'p-value: {p_val:.4f}')\n"
         "print(f'자유도: {dof}')\n"
         "print()\n"
         "if p_val < 0.05:\n"
         "    print('결론: 귀무가설 기각 → 성별과 선호도 사이에 유의한 연관성이 있다.')\n"
         "else:\n"
         "    print('결론: 귀무가설 채택 → 성별과 선호도는 독립적이다.')"),

    md("---\n## Q04 ⭐ 정답 - 일원분산분석 (ANOVA)\n\n"
       "**핵심 포인트:**\n"
       "- `f_oneway(group_a, group_b, group_c)` - 그룹 수에 관계없이 동일 함수\n"
       "- ANOVA 결과 유의하면 → 어느 그룹이 다른지는 사후검정 필요 (시험에서 보통 ANOVA까지만)"),
    code("import pandas as pd\nfrom scipy.stats import f_oneway\n\n"
         "df = pd.read_csv('../data/synthetic/t3_anova_v1.csv')\n\n"
         "# 1. 그룹 분리\n"
         "group_a = df[df['group'] == 'A']['value']\n"
         "group_b = df[df['group'] == 'B']['value']\n"
         "group_c = df[df['group'] == 'C']['value']\n\n"
         "# 2. ANOVA\n"
         "f_stat, p_val = f_oneway(group_a, group_b, group_c)\n\n"
         "print(f'F-통계량: {f_stat:.4f}')\n"
         "print(f'p-value: {p_val:.4f}')\n"
         "print()\n"
         "if p_val < 0.05:\n"
         "    print('결론: 귀무가설 기각 → 세 그룹 간 평균에 유의한 차이가 있다.')\n"
         "else:\n"
         "    print('결론: 귀무가설 채택 → 세 그룹 간 평균에 유의한 차이가 없다.')\n\n"
         "# 5. 그룹별 통계\n"
         "print('\\n그룹별 통계:')\n"
         "print(df.groupby('group')['value'].agg(['mean', 'std']).round(2))"),

    md("---\n## Q05 ⭐⭐ 정답 - 상관분석\n\n"
       "**핵심 포인트:**\n"
       "- `pearsonr(x, y)` → (r, p-value)\n"
       "- |r| 해석: > 0.7 강한, 0.4~0.7 중간, < 0.4 약한 상관관계"),
    code("import pandas as pd\nfrom scipy.stats import pearsonr\n\n"
         "df = pd.read_csv('../data/synthetic/t3_correlation_v1.csv')\n\n"
         "# 1. study_hours vs exam_score\n"
         "r1, p1 = pearsonr(df['study_hours'], df['exam_score'])\n"
         "print('=== 공부시간 vs 시험점수 ===')\n"
         "print(f'상관계수 r: {r1:.4f}')\n"
         "print(f'p-value: {p1:.4f}')\n"
         "strength1 = '강한' if abs(r1) > 0.7 else ('중간' if abs(r1) > 0.4 else '약한')\n"
         "direction1 = '양의' if r1 > 0 else '음의'\n"
         "if p1 < 0.05:\n"
         "    print(f'결론: 유의미한 {direction1} {strength1} 상관관계 (H0 기각)')\n"
         "else:\n"
         "    print('결론: 유의미한 상관관계 없음 (H0 채택)')\n\n"
         "# 2. sleep_hours vs exam_score\n"
         "r2, p2 = pearsonr(df['sleep_hours'], df['exam_score'])\n"
         "print('\\n=== 수면시간 vs 시험점수 ===')\n"
         "print(f'상관계수 r: {r2:.4f}')\n"
         "print(f'p-value: {p2:.4f}')\n"
         "strength2 = '강한' if abs(r2) > 0.7 else ('중간' if abs(r2) > 0.4 else '약한')\n"
         "direction2 = '양의' if r2 > 0 else '음의'\n"
         "if p2 < 0.05:\n"
         "    print(f'결론: 유의미한 {direction2} {strength2} 상관관계 (H0 기각)')\n"
         "else:\n"
         "    print('결론: 유의미한 상관관계 없음 (H0 채택)')"),

    md("---\n## Q06 ⭐⭐ 정답 - OLS 다중 회귀분석\n\n"
       "**핵심 포인트:**\n"
       "- **반드시** `sm.add_constant(X)` 로 상수항(절편) 추가\n"
       "- `summary()` 결과에서 `coef`, `P>|t|`, `R-squared` 확인\n"
       "- p < 0.05 인 변수가 통계적으로 유의한 변수"),
    code("import pandas as pd\nimport statsmodels.api as sm\n\n"
         "df = pd.read_csv('../data/synthetic/t3_ols_regression_v1.csv')\n\n"
         "# X, y 분리\n"
         "X = df[['x1', 'x2', 'x3']]\n"
         "y = df['y']\n\n"
         "# 상수항 추가 (필수!)\n"
         "X_const = sm.add_constant(X)\n\n"
         "# OLS 회귀분석\n"
         "model = sm.OLS(y, X_const).fit()\n"
         "print(model.summary())\n\n"
         "# 회귀계수 및 p-value 출력\n"
         "print('\\n=== 핵심 결과 ===')\n"
         "coef_df = pd.DataFrame({\n"
         "    'coef': model.params,\n"
         "    'p_value': model.pvalues\n"
         "})\n"
         "print(coef_df.round(4))\n"
         "print(f'\\nR-squared: {model.rsquared:.4f}')\n\n"
         "# 유의한 변수\n"
         "sig_vars = coef_df[coef_df['p_value'] < 0.05].index.tolist()\n"
         "print(f'\\n유의한 변수 (p<0.05): {sig_vars}')"),

    md("---\n## Q07 ⭐⭐ 정답 - 로지스틱 회귀분석\n\n"
       "**핵심 포인트:**\n"
       "- `sm.Logit(y, X_const).fit()` 사용\n"
       "- **오즈비 = exp(회귀계수)**: `np.exp(model.params)`\n"
       "- 오즈비 > 1: 해당 변수 증가 시 사건 발생 확률 **증가**\n"
       "- 오즈비 < 1: 해당 변수 증가 시 사건 발생 확률 **감소**"),
    code("import pandas as pd\nimport numpy as np\nimport statsmodels.api as sm\n\n"
         "df = pd.read_csv('../data/synthetic/t3_logistic_v1.csv')\n\n"
         "# X, y 분리\n"
         "X = df[['age', 'income', 'gender']]\n"
         "y = df['purchased']\n\n"
         "# 상수항 추가\n"
         "X_const = sm.add_constant(X)\n\n"
         "# 로지스틱 회귀\n"
         "model = sm.Logit(y, X_const).fit()\n"
         "print(model.summary())\n\n"
         "# 오즈비 계산\n"
         "odds_ratio = np.exp(model.params)\n"
         "result = pd.DataFrame({\n"
         "    'coef': model.params,\n"
         "    'p_value': model.pvalues,\n"
         "    'odds_ratio': odds_ratio\n"
         "}).round(4)\n"
         "print('\\n=== 핵심 결과 ===')\n"
         "print(result)\n\n"
         "# 유의한 변수\n"
         "sig = result[result['p_value'] < 0.05]\n"
         "print(f'\\n유의한 변수: {sig.index.tolist()}')\n\n"
         "# age 해석\n"
         "age_or = odds_ratio['age']\n"
         "print(f'\\nage 오즈비: {age_or:.4f}')\n"
         "if age_or > 1:\n"
         "    print(f'→ age 1 증가 시 구매 확률이 {age_or:.4f}배 증가')\n"
         "else:\n"
         "    print(f'→ age 1 증가 시 구매 확률이 {age_or:.4f}배 (감소)')"),

    md("---\n## Q08 ⭐⭐ 정답 - 정규성 검정 + 비모수 검정\n\n"
       "**핵심 포인트:**\n"
       "- Shapiro-Wilk: `shapiro(data)` → p > 0.05 이면 정규분포 따름\n"
       "- 비정규 → Mann-Whitney U: `mannwhitneyu(a, b, alternative='two-sided')`\n"
       "- **판단 흐름:** 정규성 확인 → 검정 방법 선택 → 검정 수행 → 결론"),
    code("import pandas as pd\nfrom scipy import stats\n\n"
         "df = pd.read_csv('../data/synthetic/t3_normality_nonparam_v1.csv')\n\n"
         "group_a = df[df['group'] == 'A']['value']\n"
         "group_b = df[df['group'] == 'B']['value']\n\n"
         "# 1. Shapiro-Wilk 정규성 검정\n"
         "sw_a, p_a = stats.shapiro(group_a)\n"
         "sw_b, p_b = stats.shapiro(group_b)\n\n"
         "print(f'A 그룹 - Shapiro stat: {sw_a:.4f}, p: {p_a:.4f}')\n"
         "print(f'B 그룹 - Shapiro stat: {sw_b:.4f}, p: {p_b:.4f}')\n\n"
         "norm_a = p_a >= 0.05\n"
         "norm_b = p_b >= 0.05\n"
         "print(f'A 정규성: {\"정규\" if norm_a else \"비정규\"}')\n"
         "print(f'B 정규성: {\"정규\" if norm_b else \"비정규\"}')\n\n"
         "# 2. 검정 방법 선택\n"
         "if norm_a and norm_b:\n"
         "    print('\\n→ 두 그룹 모두 정규분포 → 독립표본 t-검정 수행')\n"
         "    stat, p_val = stats.ttest_ind(group_a, group_b)\n"
         "    test_name = '독립표본 t-검정'\n"
         "else:\n"
         "    print('\\n→ 정규성 불만족 → Mann-Whitney U 검정 수행')\n"
         "    stat, p_val = stats.mannwhitneyu(group_a, group_b, alternative='two-sided')\n"
         "    test_name = 'Mann-Whitney U 검정'\n\n"
         "print(f'\\n[{test_name}]')\n"
         "print(f'통계량: {stat:.4f}')\n"
         "print(f'p-value: {p_val:.4f}')\n"
         "if p_val < 0.05:\n"
         "    print('결론: 귀무가설 기각 → 두 그룹 간 유의한 차이 있음')\n"
         "else:\n"
         "    print('결론: 귀무가설 채택 → 두 그룹 간 유의한 차이 없음')"),
]

save('T3-QUIZ-ANSWER.ipynb', notebook(t3_ans_cells))

print('\n✅ 모든 노트북 생성 완료!')
print('생성된 파일:')
for f in ['T1-QUIZ.ipynb', 'T1-QUIZ-ANSWER.ipynb',
          'T2-QUIZ.ipynb', 'T2-QUIZ-ANSWER.ipynb',
          'T3-QUIZ.ipynb', 'T3-QUIZ-ANSWER.ipynb']:
    full = os.path.join(OUT_DIR, f)
    size = os.path.getsize(full) // 1024
    print(f'  {f} ({size} KB)')
