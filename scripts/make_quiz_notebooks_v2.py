# -*- coding: utf-8 -*-
"""빅데이터분석기사 실기 - 유형별 추가 문제 Part 2 (심화)"""

import json, os

OUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'notebooks')

def md(lines):
    if isinstance(lines, str): lines = [lines]
    return {"cell_type": "markdown", "metadata": {}, "source": lines}

def code(lines, outputs=None):
    if isinstance(lines, str): lines = [lines]
    return {"cell_type": "code", "execution_count": None,
            "metadata": {}, "outputs": outputs or [], "source": lines}

def notebook(cells):
    return {"nbformat": 4, "nbformat_minor": 5,
            "metadata": {"kernelspec": {"display_name": "Python 3",
                         "language": "python", "name": "python3"},
                         "language_info": {"name": "python", "version": "3.9.0"}},
            "cells": cells}

def save(name, nb):
    path = os.path.join(OUT_DIR, name)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)
    size = os.path.getsize(path) // 1024
    print(f"  {name} ({size} KB)")


# =============================================================
# T1-QUIZ-02.ipynb  (Q16 ~ Q25, 10문제)
# =============================================================
t1q2_cells = [
    md("# 유형 1 추가 연습 문제 - Part 2 (Q16~Q25)\n\n"
       "> Part 1 (`T1-QUIZ.ipynb`) 을 먼저 풀고 오세요.\n\n"
       "| 번호 | 난이도 | 핵심 패턴 |\n"
       "|------|--------|----------|\n"
       "| Q16 | ⭐⭐ | apply/lambda |\n"
       "| Q17 | ⭐⭐ | groupby + transform |\n"
       "| Q18 | ⭐⭐ | rank() 순위 매기기 |\n"
       "| Q19 | ⭐⭐ | 문자열 처리 (contains / replace) |\n"
       "| Q20 | ⭐⭐ | 중복 처리 (duplicated / drop_duplicates) |\n"
       "| Q21 | ⭐⭐⭐ | groupby + filter (having절 효과) |\n"
       "| Q22 | ⭐⭐⭐ | 롤링 평균 (rolling) |\n"
       "| Q23 | ⭐⭐⭐ | melt (wide → long) |\n"
       "| Q24 | ⭐⭐⭐ | 조건별 집계 + 비교 |\n"
       "| Q25 | ⭐⭐⭐ | 실전 복합 문제 |\n"),

    md("---\n## Q16 ⭐⭐ apply/lambda 활용\n\n"
       "**데이터:** `data/synthetic/t1_outlier_filter_mid.csv`\n\n"
       "**문제:**\n"
       "1. `salary` 컬럼에 `apply`와 `lambda`를 사용하여\n"
       "   - 5000 미만: `'Low'`\n"
       "   - 5000~8000: `'Mid'`\n"
       "   - 8000 초과: `'High'`\n"
       "   로 분류하는 컬럼 `salary_band`를 만들어라.\n"
       "2. `salary_band`별 직원 수와 평균 `performance_score`를 출력하라."),
    code("import pandas as pd\nimport numpy as np\n\n"
         "df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q17 ⭐⭐ groupby + transform\n\n"
       "**데이터:** `data/synthetic/t1_outlier_filter_mid.csv`\n\n"
       "**문제:**\n"
       "1. `department`별 평균 `salary`를 계산하여 각 행에 붙이는 컬럼 `dept_avg_salary`를 만들어라.\n"
       "   (`groupby().transform('mean')` 사용 - 행 수 변하지 않음)\n"
       "2. 본인 급여에서 부서 평균을 뺀 `salary_diff` 컬럼을 만들어라.\n"
       "3. `salary_diff`가 가장 큰 직원의 `employee_id`, `department`, `salary`, `salary_diff`를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q18 ⭐⭐ rank() 순위 매기기\n\n"
       "**데이터:** `data/synthetic/t1_quantile_standard_easy.csv`\n\n"
       "**문제:**\n"
       "1. `math_score` 기준 **전체 석차**를 매기는 컬럼 `math_rank`를 만들어라.\n"
       "   (높을수록 1등, 동점은 평균 처리: `method='average'`)\n"
       "2. `class`별로 `math_score` 석차를 매기는 컬럼 `class_rank`를 만들어라.\n"
       "3. 전체 math 1등(`math_rank == 1`)인 학생의 `class` 석차도 함께 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q19 ⭐⭐ 문자열 처리 (contains / replace)\n\n"
       "**데이터:** `data/synthetic/t1_groupby_sort_mid.csv`\n\n"
       "**문제:**\n"
       "1. `order_id` 컬럼에서 숫자만 추출하여 정수로 변환한 컬럼 `order_num`을 만들어라.\n"
       "2. `product_category`에서 **'전자'** 가 포함된 카테고리의 주문만 필터링하라.\n"
       "3. 해당 주문의 월별 총 매출(`total_price` 합계)을 출력하라.\n"
       "   (힌트: `order_date`를 datetime으로 변환 후 `.dt.month`)"),
    code("df = pd.read_csv('../data/synthetic/t1_groupby_sort_mid.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q20 ⭐⭐ 중복 처리\n\n"
       "**데이터:** `data/synthetic/t1_pivot_merge_hard.csv`\n\n"
       "**문제:**\n"
       "1. 동일한 `customer_id`와 `product` 조합이 중복된 주문이 있는지 확인하라.\n"
       "2. 중복 행 수를 출력하라.\n"
       "3. 중복이 있을 경우, **가장 큰 `amount`를 가진 행만 남기고** 나머지를 제거하라.\n"
       "4. 중복 제거 전/후 행 수를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_pivot_merge_hard.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q21 ⭐⭐⭐ groupby + filter (HAVING 효과)\n\n"
       "**데이터:** `data/synthetic/t1_groupby_sort_mid.csv`\n\n"
       "**문제:**\n"
       "1. `product_category`별 주문 건수를 구하라.\n"
       "2. 주문 건수가 **전체 카테고리 평균 이상**인 카테고리만 필터링하라.\n"
       "3. 해당 카테고리들의 `total_price` 합계와 평균을 출력하라.\n"
       "4. `unit_price`가 **20,000원 이상**인 주문 중, 카테고리별 총 수량 Top 3를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_groupby_sort_mid.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q22 ⭐⭐⭐ 롤링 평균 (rolling)\n\n"
       "**데이터:** `data/synthetic/t1_ratio_cumsum_mid.csv`\n\n"
       "**문제:**\n"
       "1. `date`를 datetime 변환 후 오름차순 정렬, 전체 일별 `sales` 합계를 구하라.\n"
       "2. 일별 총 매출에 대해 **3일 이동평균** 컬럼 `sales_ma3`을 만들어라.\n"
       "   (`rolling(window=3).mean()`)\n"
       "3. `sales_ma3`이 가장 높은 날짜와 해당 이동평균값을 출력하라.\n"
       "4. 이동평균이 **NaN인 행의 수**를 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_ratio_cumsum_mid.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q23 ⭐⭐⭐ melt (wide → long 변환)\n\n"
       "**데이터:** `data/synthetic/t1_quantile_standard_easy.csv`\n\n"
       "**문제:**\n"
       "1. `student_id`, `class`, `math_score`, `english_score`, `science_score` 컬럼에서\n"
       "   점수 컬럼들을 **melt**하여 `long` 형태로 변환하라.\n"
       "   - `id_vars`: `['student_id', 'class']`\n"
       "   - `var_name`: `'subject'`\n"
       "   - `value_name`: `'score'`\n"
       "2. 변환 후 `subject`별 평균 점수를 구하라.\n"
       "3. 평균 점수가 가장 높은 과목을 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q24 ⭐⭐⭐ 조건별 집계 + 비교\n\n"
       "**데이터:** `data/synthetic/t1_missing_groupby_easy.csv`\n\n"
       "**문제:**\n"
       "1. 결측치를 제거한 후:\n"
       "   - `gender`가 `'M'`인 그룹과 `'F'`인 그룹의 `purchase_amt` 평균을 각각 구하라.\n"
       "2. 남성 평균 대비 여성 평균의 **비율(%)**을 구하라.\n"
       "   (공식: 여성평균 / 남성평균 * 100)\n"
       "3. `region`별, `gender`별 평균 구매금액을 구하는 **교차 집계표**를 만들어라.\n"
       "   (`pivot_table` 또는 `groupby` + `unstack` 사용)\n"
       "4. 교차 집계표에서 **각 지역별로 더 많이 구매하는 성별**을 출력하라."),
    code("df = pd.read_csv('../data/synthetic/t1_missing_groupby_easy.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q25 ⭐⭐⭐ 실전 복합 문제\n\n"
       "**데이터:**\n"
       "- `data/synthetic/t1_pivot_merge_hard.csv` (주문)\n"
       "- `data/synthetic/t1_pivot_merge_sub.csv` (고객 마스터)\n\n"
       "**문제:** 다음 분석을 순서대로 수행하라.\n\n"
       "1. 두 데이터를 `customer_id`로 **left join** 하라.\n"
       "2. `order_date`를 datetime 변환 후 **분기(quarter)** 컬럼을 만들어라.\n"
       "   (`dt.quarter`)\n"
       "3. `membership_grade`별, **분기별** 총 구매금액 **피벗 테이블**을 만들어라.\n"
       "4. 각 분기에서 **가장 많이 구매한 멤버십 등급**을 출력하라.\n"
       "5. `amount` 기준 **IQR 이상치 제거** 후, 동일한 피벗 테이블을 다시 만들어라.\n"
       "6. 이상치 제거 전/후 Gold 등급 1분기 매출 차이를 출력하라."),
    code("import pandas as pd\nimport numpy as np\n\n"
         "df_order = pd.read_csv('../data/synthetic/t1_pivot_merge_hard.csv')\n"
         "df_cust = pd.read_csv('../data/synthetic/t1_pivot_merge_sub.csv')\n\n"
         "# YOUR CODE HERE\n"),
]

save('T1-QUIZ-02.ipynb', notebook(t1q2_cells))


# =============================================================
# T1-QUIZ-02-ANSWER.ipynb
# =============================================================
t1a2_cells = [
    md("# 유형 1 추가 연습 문제 Part 2 - 정답 및 해설 (Q16~Q25)"),

    md("---\n## Q16 정답 - apply/lambda\n\n"
       "**핵심 포인트:**\n"
       "- `apply(lambda x: ...)` 는 행 단위 조건 처리에 강력\n"
       "- `pd.cut()` / `np.select()` 도 같은 결과를 더 빠르게 낼 수 있음"),
    code("import pandas as pd\nimport numpy as np\n\n"
         "df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n\n"
         "# 1. apply/lambda로 salary_band 생성\n"
         "df['salary_band'] = df['salary'].apply(\n"
         "    lambda x: 'Low' if x < 5000 else ('Mid' if x <= 8000 else 'High')\n"
         ")\n"
         "print('salary_band 분포:')\n"
         "print(df['salary_band'].value_counts())\n\n"
         "# 2. salary_band별 집계\n"
         "result = df.groupby('salary_band').agg(\n"
         "    count=('employee_id', 'count'),\n"
         "    avg_perf=('performance_score', 'mean')\n"
         ").round(2)\n"
         "print('\\nsalary_band별 인원 및 평균 성과점수:')\n"
         "print(result)"),

    md("---\n## Q17 정답 - groupby + transform\n\n"
       "**핵심 포인트:**\n"
       "- `transform`은 집계 결과를 원래 행 수와 동일하게 브로드캐스트\n"
       "- `groupby().mean()` 과 달리 인덱스가 보존됨"),
    code("df = pd.read_csv('../data/synthetic/t1_outlier_filter_mid.csv')\n\n"
         "# 1. 부서 평균 급여 (transform - 행 수 유지)\n"
         "df['dept_avg_salary'] = df.groupby('department')['salary'].transform('mean')\n\n"
         "# 2. 급여 차이\n"
         "df['salary_diff'] = df['salary'] - df['dept_avg_salary']\n\n"
         "# 3. 가장 큰 salary_diff 직원\n"
         "top_row = df.loc[df['salary_diff'].idxmax(),\n"
         "                 ['employee_id', 'department', 'salary', 'dept_avg_salary', 'salary_diff']]\n"
         "print('부서 평균 대비 급여가 가장 높은 직원:')\n"
         "print(top_row.round(0))"),

    md("---\n## Q18 정답 - rank()\n\n"
       "**핵심 포인트:**\n"
       "- `rank(ascending=False)` → 높을수록 1등\n"
       "- `groupby().rank()` → 그룹 내 순위 (행 수 유지)"),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n\n"
         "# 1. 전체 수학 석차\n"
         "df['math_rank'] = df['math_score'].rank(ascending=False, method='average')\n\n"
         "# 2. 반별 수학 석차\n"
         "df['class_rank'] = df.groupby('class')['math_score'].rank(\n"
         "    ascending=False, method='average'\n"
         ")\n\n"
         "# 3. 전체 1등 학생 정보\n"
         "top1 = df[df['math_rank'] == 1][['student_id', 'class', 'math_score', 'math_rank', 'class_rank']]\n"
         "print('수학 전체 1등:')\n"
         "print(top1)"),

    md("---\n## Q19 정답 - 문자열 처리\n\n"
       "**핵심 포인트:**\n"
       "- `str.extract(r'패턴')` → 정규식으로 추출\n"
       "- `str.contains('키워드')` → 포함 여부 불리언 반환"),
    code("df = pd.read_csv('../data/synthetic/t1_groupby_sort_mid.csv')\n\n"
         "# 1. order_id에서 숫자 추출\n"
         "df['order_num'] = df['order_id'].str.extract(r'(\\d+)').astype(int)\n"
         "print(df[['order_id', 'order_num']].head(3))\n\n"
         "# 2. '전자' 포함 카테고리 필터링\n"
         "elec = df[df['product_category'].str.contains('전자', na=False)]\n"
         "print(f'\\n전자 관련 주문 수: {len(elec)}')\n"
         "print(f'카테고리 종류: {elec[\"product_category\"].unique()}')\n\n"
         "# 3. 월별 총 매출\n"
         "elec = elec.copy()\n"
         "elec['order_date'] = pd.to_datetime(elec['order_date'])\n"
         "elec['month'] = elec['order_date'].dt.month\n"
         "monthly = elec.groupby('month')['total_price'].sum()\n"
         "print('\\n전자 카테고리 월별 매출:')\n"
         "print(monthly)"),

    md("---\n## Q20 정답 - 중복 처리\n\n"
       "**핵심 포인트:**\n"
       "- `duplicated(subset=[...])` 로 특정 컬럼 기준 중복 확인\n"
       "- 중복 중 특정 값 최대/최소 유지: `sort_values` 후 `drop_duplicates(keep='first')`"),
    code("df = pd.read_csv('../data/synthetic/t1_pivot_merge_hard.csv')\n"
         "print(f'원본 행수: {len(df)}')\n\n"
         "# 1. customer_id + product 기준 중복 확인\n"
         "dup_mask = df.duplicated(subset=['customer_id', 'product'], keep=False)\n"
         "dup_count = dup_mask.sum()\n"
         "print(f'중복 행 수: {dup_count}')\n\n"
         "if dup_count > 0:\n"
         "    print('\\n중복 예시:')\n"
         "    print(df[dup_mask].sort_values(['customer_id', 'product']).head(4))\n\n"
         "# 3. amount 가장 큰 행 유지\n"
         "df_sorted = df.sort_values('amount', ascending=False)\n"
         "df_dedup = df_sorted.drop_duplicates(subset=['customer_id', 'product'], keep='first')\n"
         "print(f'\\n중복 제거 후 행수: {len(df_dedup)}')\n"
         "print(f'제거된 행 수: {len(df) - len(df_dedup)}')"),

    md("---\n## Q21 정답 - groupby + filter (HAVING)\n\n"
       "**핵심 포인트:**\n"
       "- groupby 후 결과를 조건으로 다시 필터 = SQL HAVING 절\n"
       "- `groupby().filter(lambda x: ...)` 또는 집계 후 merge로 구현"),
    code("df = pd.read_csv('../data/synthetic/t1_groupby_sort_mid.csv')\n\n"
         "# 1. 카테고리별 주문 건수\n"
         "cat_count = df.groupby('product_category').size().reset_index(name='order_count')\n"
         "avg_count = cat_count['order_count'].mean()\n"
         "print(f'전체 평균 주문 건수: {avg_count:.1f}')\n\n"
         "# 2. 평균 이상 카테고리 필터\n"
         "high_cats = cat_count[cat_count['order_count'] >= avg_count]['product_category']\n"
         "df_filtered = df[df['product_category'].isin(high_cats)]\n"
         "print(f'\\n평균 이상 카테고리: {high_cats.tolist()}')\n\n"
         "# 3. 해당 카테고리 매출 통계\n"
         "print('\\n매출 합계 및 평균:')\n"
         "print(df_filtered.groupby('product_category')['total_price'].agg(['sum', 'mean']).round(0))\n\n"
         "# 4. unit_price >= 20000 중 카테고리별 총 수량 Top3\n"
         "exp_orders = df[df['unit_price'] >= 20000]\n"
         "top3_qty = exp_orders.groupby('product_category')['quantity'].sum().nlargest(3)\n"
         "print('\\n단가 20000 이상 카테고리별 총 수량 Top3:')\n"
         "print(top3_qty)"),

    md("---\n## Q22 정답 - 롤링 평균 (rolling)\n\n"
       "**핵심 포인트:**\n"
       "- `rolling(window=N).mean()` → 앞 N개 기준 이동평균\n"
       "- 처음 N-1 행은 NaN → `skipna=False` 또는 `min_periods` 조정"),
    code("df = pd.read_csv('../data/synthetic/t1_ratio_cumsum_mid.csv')\n\n"
         "# 1. 날짜별 총 매출\n"
         "df['date'] = pd.to_datetime(df['date'])\n"
         "daily = df.groupby('date')['sales'].sum().reset_index()\n"
         "daily = daily.sort_values('date').reset_index(drop=True)\n\n"
         "# 2. 3일 이동평균\n"
         "daily['sales_ma3'] = daily['sales'].rolling(window=3).mean()\n\n"
         "print(daily.head(10).round(1))\n\n"
         "# 3. 이동평균 최고 날짜\n"
         "best_idx = daily['sales_ma3'].idxmax()\n"
         "print(f'\\n이동평균 최고 날짜: {daily.loc[best_idx, \"date\"].date()}')\n"
         "print(f'해당 이동평균: {daily.loc[best_idx, \"sales_ma3\"]:.1f}')\n\n"
         "# 4. NaN 행 수\n"
         "nan_count = daily['sales_ma3'].isna().sum()\n"
         "print(f'\\nNaN 행 수: {nan_count}')"),

    md("---\n## Q23 정답 - melt (wide → long)\n\n"
       "**핵심 포인트:**\n"
       "- `pd.melt(df, id_vars=[...], value_vars=[...], var_name=, value_name=)`\n"
       "- 반대 방향(long→wide)은 `pivot_table` 또는 `pivot`"),
    code("df = pd.read_csv('../data/synthetic/t1_quantile_standard_easy.csv')\n"
         "print('변환 전 shape:', df.shape)\n"
         "print(df.head(2))\n\n"
         "# 1. melt 변환\n"
         "df_long = pd.melt(\n"
         "    df,\n"
         "    id_vars=['student_id', 'class'],\n"
         "    value_vars=['math_score', 'english_score', 'science_score'],\n"
         "    var_name='subject',\n"
         "    value_name='score'\n"
         ")\n"
         "print('\\n변환 후 shape:', df_long.shape)\n"
         "print(df_long.head())\n\n"
         "# 2. 과목별 평균 점수\n"
         "subj_mean = df_long.groupby('subject')['score'].mean().round(2)\n"
         "print('\\n과목별 평균 점수:')\n"
         "print(subj_mean)\n\n"
         "# 3. 최고 과목\n"
         "print(f'\\n평균 최고 과목: {subj_mean.idxmax()}')"),

    md("---\n## Q24 정답 - 조건별 집계 + 비교\n\n"
       "**핵심 포인트:**\n"
       "- `groupby` 결과에서 특정 그룹 값 추출: `.loc['그룹명']`\n"
       "- `unstack()` 으로 groupby 결과를 교차 집계표로 변환"),
    code("df = pd.read_csv('../data/synthetic/t1_missing_groupby_easy.csv')\n"
         "df = df.dropna(subset=['purchase_amt'])\n\n"
         "# 1. 성별 평균 구매금액\n"
         "gender_mean = df.groupby('gender')['purchase_amt'].mean()\n"
         "print('성별 평균 구매금액:')\n"
         "print(gender_mean.round(0))\n\n"
         "# 2. 여성 평균 / 남성 평균 비율\n"
         "ratio = gender_mean['F'] / gender_mean['M'] * 100\n"
         "print(f'\\n여성/남성 구매금액 비율: {ratio:.1f}%')\n\n"
         "# 3. 지역 x 성별 교차 집계표\n"
         "cross = df.groupby(['region', 'gender'])['purchase_amt'].mean().unstack()\n"
         "print('\\n지역별 성별 평균 구매금액:')\n"
         "print(cross.round(0))\n\n"
         "# 4. 각 지역별 더 많이 구매하는 성별\n"
         "cross['top_gender'] = cross.idxmax(axis=1)\n"
         "print('\\n지역별 구매 많은 성별:')\n"
         "print(cross[['top_gender']])"),

    md("---\n## Q25 정답 - 실전 복합 문제\n\n"
       "**핵심 포인트:**\n"
       "- 복합 문제는 단계별로 차근차근: merge → 파생변수 → 피벗 → 이상치\n"
       "- IQR 이상치 제거 후 피벗 결과가 달라지는 이유를 이해할 것"),
    code("import pandas as pd\nimport numpy as np\n\n"
         "df_order = pd.read_csv('../data/synthetic/t1_pivot_merge_hard.csv')\n"
         "df_cust = pd.read_csv('../data/synthetic/t1_pivot_merge_sub.csv')\n\n"
         "# 1. left join\n"
         "df = pd.merge(df_order, df_cust, on='customer_id', how='left')\n\n"
         "# 2. 분기 컬럼 생성\n"
         "df['order_date'] = pd.to_datetime(df['order_date'])\n"
         "df['quarter'] = df['order_date'].dt.quarter\n\n"
         "# 3. membership_grade x 분기 피벗\n"
         "pivot = pd.pivot_table(\n"
         "    df, values='amount', index='membership_grade',\n"
         "    columns='quarter', aggfunc='sum', fill_value=0\n"
         ")\n"
         "print('[이상치 제거 전] 등급x분기 총 구매금액:')\n"
         "print(pivot)\n\n"
         "# 4. 분기별 최고 등급\n"
         "print('\\n분기별 최고 구매 등급:')\n"
         "for q in pivot.columns:\n"
         "    print(f'  Q{q}: {pivot[q].idxmax()}')\n\n"
         "# 5. IQR 이상치 제거\n"
         "Q1 = df['amount'].quantile(0.25)\n"
         "Q3 = df['amount'].quantile(0.75)\n"
         "IQR = Q3 - Q1\n"
         "df_clean = df[(df['amount'] >= Q1-1.5*IQR) & (df['amount'] <= Q3+1.5*IQR)]\n"
         "print(f'\\n이상치 제거: {len(df)} → {len(df_clean)}행')\n\n"
         "pivot2 = pd.pivot_table(\n"
         "    df_clean, values='amount', index='membership_grade',\n"
         "    columns='quarter', aggfunc='sum', fill_value=0\n"
         ")\n"
         "print('\\n[이상치 제거 후] 등급x분기 총 구매금액:')\n"
         "print(pivot2)\n\n"
         "# 6. Gold 1분기 차이\n"
         "gold_q1_before = pivot.loc['Gold', 1] if 'Gold' in pivot.index else 0\n"
         "gold_q1_after = pivot2.loc['Gold', 1] if 'Gold' in pivot2.index else 0\n"
         "print(f'\\nGold 1분기 차이: {gold_q1_before - gold_q1_after:,.0f}원')\n"
         "print(f'  제거 전: {gold_q1_before:,.0f}원 / 제거 후: {gold_q1_after:,.0f}원')"),
]

save('T1-QUIZ-02-ANSWER.ipynb', notebook(t1a2_cells))


# =============================================================
# T2-QUIZ-02.ipynb  (Q05 ~ Q08, 4문제)
# =============================================================
t2q2_cells = [
    md("# 유형 2 추가 연습 문제 - Part 2 (Q05~Q08)\n\n"
       "| 번호 | 유형 | 난이도 | 특징 |\n"
       "|------|------|--------|------|\n"
       "| Q05 | 분류 | ⭐⭐⭐ | 교차검증(Cross-Validation) 활용 |\n"
       "| Q06 | 분류 | ⭐⭐⭐ | 피처 중요도 분석 |\n"
       "| Q07 | 회귀 | ⭐⭐⭐ | 하이퍼파라미터 조정 비교 |\n"
       "| Q08 | 분류 | ⭐⭐⭐ | 다중 평가지표 종합 분석 |\n"),

    md("---\n## Q05 ⭐⭐⭐ 분류 - 교차검증 활용\n\n"
       "**데이터:** `data/builtin/breast_cancer_raw.csv`\n\n"
       "**문제:**\n"
       "1. 데이터 로드, X/y 분리\n"
       "2. **5-Fold 교차검증**으로 `RandomForestClassifier`와 `GradientBoostingClassifier`의\n"
       "   ROC AUC 평균을 각각 구하라. (`cross_val_score` 사용, `scoring='roc_auc'`)\n"
       "3. 더 높은 AUC를 보인 모델로 **전체 데이터 학습** 후\n"
       "   7:3 홀드아웃 테스트셋 예측 결과를 저장 → `result_cls_q05.csv`\n"
       "4. 두 모델의 교차검증 AUC 평균과 표준편차를 출력하라."),
    code("import pandas as pd\nimport numpy as np\n"
         "from sklearn.model_selection import train_test_split, cross_val_score\n"
         "from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\n"
         "from sklearn.metrics import roc_auc_score\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q06 ⭐⭐⭐ 분류 - 피처 중요도 분석\n\n"
       "**데이터:** `data/synthetic/t2_breast_cancer_dirty_v1.csv`\n\n"
       "**문제:**\n"
       "1. 전처리 완료 후 `RandomForestClassifier`(`n_estimators=100, random_state=42`)를 학습하라.\n"
       "   (불필요 컬럼 제거, 수치형 변환, 결측치 처리, 7:3 분할)\n"
       "2. **피처 중요도 상위 5개** 변수명과 중요도 값을 출력하라.\n"
       "   (`model.feature_importances_`)\n"
       "3. **상위 5개 변수만** 사용해 동일 모델을 재학습 후 AUC를 비교하라.\n"
       "4. 전체 변수 vs 상위 5개 변수 사용 시 AUC 차이를 출력하라."),
    code("import pandas as pd\nimport numpy as np\n"
         "from sklearn.model_selection import train_test_split\n"
         "from sklearn.ensemble import RandomForestClassifier\n"
         "from sklearn.metrics import roc_auc_score\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q07 ⭐⭐⭐ 회귀 - 하이퍼파라미터 비교\n\n"
       "**데이터:** `data/builtin/diabetes_raw.csv`\n\n"
       "**문제:**\n"
       "1. 8:2 분할 후 `RandomForestRegressor`를 다음 3가지 설정으로 학습하고 RMSE를 비교하라:\n"
       "   - 설정A: `n_estimators=50, max_depth=3`\n"
       "   - 설정B: `n_estimators=100, max_depth=5`\n"
       "   - 설정C: `n_estimators=200, max_depth=None` (제한 없음)\n"
       "   모두 `random_state=42`\n"
       "2. 각 설정의 RMSE를 표로 출력하라.\n"
       "3. RMSE가 가장 낮은 설정의 예측값을 `result_reg_q07.csv`로 저장하라."),
    code("import pandas as pd\nimport numpy as np\n"
         "from sklearn.model_selection import train_test_split\n"
         "from sklearn.ensemble import RandomForestRegressor\n"
         "from sklearn.metrics import mean_squared_error\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q08 ⭐⭐⭐ 분류 - 다중 평가지표 종합\n\n"
       "**데이터:** `data/synthetic/t2_breast_cancer_dirty_v1.csv`\n\n"
       "**문제:**\n"
       "1. 전처리 후 `RandomForestClassifier`(`n_estimators=100, random_state=42`) 학습\n"
       "2. 테스트셋에서 다음 **5가지 지표**를 모두 계산하라:\n"
       "   - ROC AUC (`predict_proba` 사용)\n"
       "   - Accuracy\n"
       "   - F1-score (binary)\n"
       "   - Precision\n"
       "   - Recall\n"
       "3. 혼동행렬(Confusion Matrix)을 출력하라.\n"
       "4. 모델의 임계값(threshold)을 **0.3**으로 낮췄을 때의 Precision, Recall, F1을 비교하라.\n"
       "   (힌트: `predict_proba[:,1] >= 0.3` 으로 클래스 예측)"),
    code("import pandas as pd\nimport numpy as np\n"
         "from sklearn.model_selection import train_test_split\n"
         "from sklearn.ensemble import RandomForestClassifier\n"
         "from sklearn.metrics import (\n"
         "    roc_auc_score, accuracy_score, f1_score,\n"
         "    precision_score, recall_score, confusion_matrix\n"
         ")\n\n"
         "# YOUR CODE HERE\n"),
]

save('T2-QUIZ-02.ipynb', notebook(t2q2_cells))


# =============================================================
# T2-QUIZ-02-ANSWER.ipynb
# =============================================================
t2a2_cells = [
    md("# 유형 2 추가 연습 문제 Part 2 - 정답 및 해설 (Q05~Q08)"),

    md("---\n## Q05 정답 - 교차검증\n\n"
       "**핵심 포인트:**\n"
       "- 교차검증 AUC = 일반화 성능의 더 신뢰할 수 있는 지표\n"
       "- 표준편차 낮을수록 안정적인 모델\n"
       "- 실제 시험에서는 교차검증보다 단순 holdout이 많으나 알아두면 좋음"),
    code("import pandas as pd\nimport numpy as np\n"
         "from sklearn.model_selection import train_test_split, cross_val_score\n"
         "from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\n"
         "from sklearn.metrics import roc_auc_score\n\n"
         "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n"
         "X = df.drop('target', axis=1).fillna(df.drop('target', axis=1).median())\n"
         "y = df['target']\n\n"
         "# 2. 5-Fold CV\n"
         "models = {\n"
         "    'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42),\n"
         "    'GradientBoosting': GradientBoostingClassifier(n_estimators=100, random_state=42),\n"
         "}\n"
         "cv_results = {}\n"
         "for name, m in models.items():\n"
         "    scores = cross_val_score(m, X, y, cv=5, scoring='roc_auc')\n"
         "    cv_results[name] = scores\n"
         "    print(f'{name}: 평균 AUC={scores.mean():.4f} (±{scores.std():.4f})')\n\n"
         "# 3. 더 높은 모델로 전체 학습 후 예측\n"
         "best_name = max(cv_results, key=lambda k: cv_results[k].mean())\n"
         "print(f'\\n선택 모델: {best_name}')\n\n"
         "X_train, X_test, y_train, y_test = train_test_split(\n"
         "    X, y, test_size=0.3, random_state=42, stratify=y\n"
         ")\n"
         "best_model = models[best_name]\n"
         "best_model.fit(X_train, y_train)\n"
         "pred_proba = best_model.predict_proba(X_test)[:, 1]\n"
         "pd.DataFrame({'pred': pred_proba}).to_csv('../notebooks/result_cls_q05.csv', index=False)\n"
         "print(f'홀드아웃 AUC: {roc_auc_score(y_test, pred_proba):.4f}')"),

    md("---\n## Q06 정답 - 피처 중요도\n\n"
       "**핵심 포인트:**\n"
       "- `model.feature_importances_` → 각 피처의 중요도 배열\n"
       "- `pd.Series(importances, index=feature_names).sort_values(ascending=False)`\n"
       "- 상위 N개만 사용해도 성능이 비슷하거나 오히려 좋을 수 있음"),
    code("import pandas as pd\nimport numpy as np\n"
         "from sklearn.model_selection import train_test_split\n"
         "from sklearn.ensemble import RandomForestClassifier\n"
         "from sklearn.metrics import roc_auc_score\n\n"
         "df = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n"
         "df = df.drop(columns=['sample_id', 'radius_group', 'measurement_date'])\n"
         "for col in df.columns:\n"
         "    if col != 'target':\n"
         "        df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
         "X = df.drop('target', axis=1)\n"
         "y = df['target']\n"
         "X_train, X_test, y_train, y_test = train_test_split(\n"
         "    X, y, test_size=0.3, random_state=42, stratify=y\n"
         ")\n"
         "med = X_train.median()\n"
         "X_train = X_train.fillna(med)\n"
         "X_test = X_test.fillna(med)\n\n"
         "# 전체 피처 모델\n"
         "model_all = RandomForestClassifier(n_estimators=100, random_state=42)\n"
         "model_all.fit(X_train, y_train)\n"
         "auc_all = roc_auc_score(y_test, model_all.predict_proba(X_test)[:,1])\n"
         "print(f'전체 피처 AUC: {auc_all:.4f}')\n\n"
         "# 2. 피처 중요도 Top 5\n"
         "importances = pd.Series(model_all.feature_importances_, index=X.columns)\n"
         "top5 = importances.sort_values(ascending=False).head(5)\n"
         "print('\\n피처 중요도 Top 5:')\n"
         "print(top5.round(4))\n\n"
         "# 3. Top5만 재학습\n"
         "top5_cols = top5.index.tolist()\n"
         "model_top5 = RandomForestClassifier(n_estimators=100, random_state=42)\n"
         "model_top5.fit(X_train[top5_cols], y_train)\n"
         "auc_top5 = roc_auc_score(y_test, model_top5.predict_proba(X_test[top5_cols])[:,1])\n"
         "print(f'\\nTop5 피처 AUC: {auc_top5:.4f}')\n"
         "print(f'AUC 차이: {auc_all - auc_top5:.4f}')"),

    md("---\n## Q07 정답 - 하이퍼파라미터 비교\n\n"
       "**핵심 포인트:**\n"
       "- `max_depth=None` → 제한 없이 완전히 성장 (과적합 위험)\n"
       "- 트리 기반 모델: `n_estimators` 많을수록 안정적, `max_depth`가 성능 좌우\n"
       "- 실제 시험에서는 주어진 설정 그대로 사용"),
    code("import pandas as pd\nimport numpy as np\n"
         "from sklearn.model_selection import train_test_split\n"
         "from sklearn.ensemble import RandomForestRegressor\n"
         "from sklearn.metrics import mean_squared_error\n\n"
         "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n"
         "X = df.drop('target', axis=1)\n"
         "y = df['target']\n"
         "X_train, X_test, y_train, y_test = train_test_split(\n"
         "    X, y, test_size=0.2, random_state=42\n"
         ")\n"
         "X_train = X_train.fillna(X_train.median())\n"
         "X_test = X_test.fillna(X_train.median())\n\n"
         "# 3가지 설정 비교\n"
         "configs = [\n"
         "    ('설정A', dict(n_estimators=50,  max_depth=3,    random_state=42)),\n"
         "    ('설정B', dict(n_estimators=100, max_depth=5,    random_state=42)),\n"
         "    ('설정C', dict(n_estimators=200, max_depth=None, random_state=42)),\n"
         "]\n"
         "rmse_list = []\n"
         "best_rmse, best_pred, best_cfg = float('inf'), None, ''\n\n"
         "for cfg_name, params in configs:\n"
         "    m = RandomForestRegressor(**params)\n"
         "    m.fit(X_train, y_train)\n"
         "    pred = m.predict(X_test)\n"
         "    rmse = np.sqrt(mean_squared_error(y_test, pred))\n"
         "    rmse_list.append({'설정': cfg_name, 'RMSE': round(rmse, 4)})\n"
         "    if rmse < best_rmse:\n"
         "        best_rmse, best_pred, best_cfg = rmse, pred, cfg_name\n\n"
         "print(pd.DataFrame(rmse_list).to_string(index=False))\n"
         "print(f'\\n최적 설정: {best_cfg} (RMSE={best_rmse:.4f})')\n"
         "pd.DataFrame({'pred': best_pred}).to_csv('../notebooks/result_reg_q07.csv', index=False)\n"
         "print('저장 완료: result_reg_q07.csv')"),

    md("---\n## Q08 정답 - 다중 평가지표 + 임계값 조정\n\n"
       "**핵심 포인트:**\n"
       "- 임계값 낮추면: Recall ↑, Precision ↓ (더 많이 양성으로 예측)\n"
       "- 임계값 높이면: Precision ↑, Recall ↓\n"
       "- 의료/사기탐지 등 중요 도메인에서는 Recall이 더 중요한 경우 많음"),
    code("import pandas as pd\nimport numpy as np\n"
         "from sklearn.model_selection import train_test_split\n"
         "from sklearn.ensemble import RandomForestClassifier\n"
         "from sklearn.metrics import (\n"
         "    roc_auc_score, accuracy_score, f1_score,\n"
         "    precision_score, recall_score, confusion_matrix\n"
         ")\n\n"
         "df = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n"
         "df = df.drop(columns=['sample_id', 'radius_group', 'measurement_date'])\n"
         "for col in df.columns:\n"
         "    if col != 'target':\n"
         "        df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
         "X = df.drop('target', axis=1)\n"
         "y = df['target']\n"
         "X_train, X_test, y_train, y_test = train_test_split(\n"
         "    X, y, test_size=0.3, random_state=42, stratify=y\n"
         ")\n"
         "med = X_train.median()\n"
         "X_train = X_train.fillna(med)\n"
         "X_test = X_test.fillna(med)\n\n"
         "model = RandomForestClassifier(n_estimators=100, random_state=42)\n"
         "model.fit(X_train, y_train)\n"
         "proba = model.predict_proba(X_test)[:, 1]\n\n"
         "# 2. 기본 지표 (threshold=0.5)\n"
         "pred_05 = (proba >= 0.5).astype(int)\n"
         "print('=== threshold=0.5 ===')\n"
         "print(f'ROC AUC:   {roc_auc_score(y_test, proba):.4f}')\n"
         "print(f'Accuracy:  {accuracy_score(y_test, pred_05):.4f}')\n"
         "print(f'F1:        {f1_score(y_test, pred_05):.4f}')\n"
         "print(f'Precision: {precision_score(y_test, pred_05):.4f}')\n"
         "print(f'Recall:    {recall_score(y_test, pred_05):.4f}')\n\n"
         "# 3. 혼동행렬\n"
         "print('\\n혼동행렬:')\n"
         "print(confusion_matrix(y_test, pred_05))\n\n"
         "# 4. threshold=0.3\n"
         "pred_03 = (proba >= 0.3).astype(int)\n"
         "print('\\n=== threshold=0.3 ===')\n"
         "print(f'F1:        {f1_score(y_test, pred_03):.4f}')\n"
         "print(f'Precision: {precision_score(y_test, pred_03):.4f}')\n"
         "print(f'Recall:    {recall_score(y_test, pred_03):.4f}')\n"
         "print('\\n임계값 0.3으로 낮추면 Recall 증가, Precision 감소')"),
]

save('T2-QUIZ-02-ANSWER.ipynb', notebook(t2a2_cells))


# =============================================================
# T3-QUIZ-02.ipynb  (Q09 ~ Q15, 7문제)
# =============================================================
t3q2_cells = [
    md("# 유형 3 추가 연습 문제 - Part 2 (Q09~Q15)\n\n"
       "| 번호 | 난이도 | 핵심 패턴 |\n"
       "|------|--------|----------|\n"
       "| Q09 | ⭐⭐ | Spearman 상관분석 (비모수) |\n"
       "| Q10 | ⭐⭐ | Levene 등분산 검정 |\n"
       "| Q11 | ⭐⭐ | Wilcoxon 부호순위 검정 |\n"
       "| Q12 | ⭐⭐ | Kruskal-Wallis 검정 |\n"
       "| Q13 | ⭐⭐⭐ | OLS 결과 심화 해석 |\n"
       "| Q14 | ⭐⭐⭐ | 로지스틱 회귀 심화 |\n"
       "| Q15 | ⭐⭐⭐ | 검정 선택 → 수행 → 결론 (플로우 전체) |\n"),

    md("---\n## Q09 ⭐⭐ Spearman 상관분석\n\n"
       "**데이터:** `data/synthetic/t3_correlation_v1.csv`\n\n"
       "**문제:**\n"
       "1. `study_hours`와 `exam_score`에 대해 **Spearman 상관분석**을 수행하라.\n"
       "   (`spearmanr` 사용)\n"
       "2. 같은 쌍에 대해 **Pearson** 상관분석도 수행하라.\n"
       "3. 두 결과(상관계수, p-value)를 비교 출력하라.\n"
       "4. 두 계수의 차이가 크다면 어떤 의미인지 설명하라.\n"
       "   (힌트: 비선형 관계, 순위 기반 vs 선형 기반)"),
    code("import pandas as pd\nfrom scipy.stats import spearmanr, pearsonr\n\n"
         "df = pd.read_csv('../data/synthetic/t3_correlation_v1.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q10 ⭐⭐ Levene 등분산 검정\n\n"
       "**데이터:** `data/synthetic/t3_ttest_independent_v1.csv`\n\n"
       "**문제:**\n"
       "1. A, B 그룹의 `score` 분산이 동일한지 **Levene 검정**을 수행하라.\n"
       "   - H0: 두 그룹의 분산은 같다.\n"
       "2. 검정 통계량, p-value, 결론을 출력하라.\n"
       "3. Levene 결과에 따라 **t-검정의 `equal_var` 파라미터**를 올바르게 설정하여\n"
       "   독립표본 t-검정을 수행하라.\n"
       "   - 등분산 가정 충족: `equal_var=True`\n"
       "   - 충족 안 됨: `equal_var=False` (Welch's t-test)"),
    code("import pandas as pd\nfrom scipy.stats import levene, ttest_ind\n\n"
         "df = pd.read_csv('../data/synthetic/t3_ttest_independent_v1.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q11 ⭐⭐ Wilcoxon 부호순위 검정\n\n"
       "**데이터:** `data/synthetic/t3_ttest_paired_v1.csv`\n\n"
       "**문제:**\n"
       "1. `before`와 `after` 데이터에 대해 **Shapiro-Wilk 정규성 검정**을 수행하라.\n"
       "2. 정규성 미충족 시 **Wilcoxon 부호순위 검정**을 수행하라.\n"
       "   - H0: 전후 차이의 중앙값은 0이다.\n"
       "3. 검정 통계량, p-value, 결론을 출력하라.\n"
       "4. 대응표본 t-검정 결과와 비교 출력하라."),
    code("import pandas as pd\nfrom scipy.stats import shapiro, wilcoxon, ttest_rel\n\n"
         "df = pd.read_csv('../data/synthetic/t3_ttest_paired_v1.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q12 ⭐⭐ Kruskal-Wallis 검정\n\n"
       "**데이터:** `data/synthetic/t3_anova_v1.csv`\n\n"
       "**문제:**\n"
       "1. 각 그룹(A, B, C)에 대해 **Shapiro-Wilk 정규성 검정**을 수행하라.\n"
       "2. 정규성 미충족 시 **Kruskal-Wallis 검정**으로 세 그룹을 비교하라.\n"
       "   - H0: 세 그룹의 분포는 같다.\n"
       "3. 검정 통계량(H), p-value, 결론을 출력하라.\n"
       "4. ANOVA 결과와 비교 출력하라."),
    code("import pandas as pd\nfrom scipy.stats import shapiro, kruskal, f_oneway\n\n"
         "df = pd.read_csv('../data/synthetic/t3_anova_v1.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q13 ⭐⭐⭐ OLS 회귀분석 심화 해석\n\n"
       "**데이터:** `data/synthetic/t3_ols_regression_v1.csv`\n\n"
       "**문제:**\n"
       "1. OLS 회귀분석을 수행하라 (`sm.add_constant` 포함).\n"
       "2. 결과에서 다음을 출력하라:\n"
       "   - 회귀식 (y = a + b1*x1 + b2*x2 + b3*x3 형태)\n"
       "   - 각 변수의 95% 신뢰구간 (`conf_int()`)\n"
       "   - Adjusted R-squared (수정 결정계수)\n"
       "3. **x1이 1 증가할 때** y의 예상 변화량을 출력하라.\n"
       "4. 전체 모델의 유의성 (F-통계량, p-value)을 해석하라."),
    code("import pandas as pd\nimport statsmodels.api as sm\n\n"
         "df = pd.read_csv('../data/synthetic/t3_ols_regression_v1.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q14 ⭐⭐⭐ 로지스틱 회귀 심화\n\n"
       "**데이터:** `data/synthetic/t3_logistic_v1.csv`\n\n"
       "**문제:**\n"
       "1. 로지스틱 회귀분석을 수행하라 (`sm.Logit` + `add_constant`).\n"
       "2. 각 변수의 **오즈비(odds ratio)**와 **95% 신뢰구간**을 표로 출력하라.\n"
       "   (신뢰구간은 `np.exp(model.conf_int())`)\n"
       "3. `income`이 10,000 증가할 때 구매 확률 변화를 오즈비로 해석하라.\n"
       "4. 모델의 **McFadden R-squared** (유사 결정계수)를 출력하라.\n"
       "   (`model.prsquared`)"),
    code("import pandas as pd\nimport numpy as np\nimport statsmodels.api as sm\n\n"
         "df = pd.read_csv('../data/synthetic/t3_logistic_v1.csv')\n\n"
         "# YOUR CODE HERE\n"),

    md("---\n## Q15 ⭐⭐⭐ 검정 선택 플로우 전체\n\n"
       "**데이터:** `data/synthetic/t3_normality_nonparam_v1.csv` + `data/synthetic/t3_anova_v1.csv`\n\n"
       "**문제:** 아래 두 상황을 각각 분석하라.\n\n"
       "**상황 A (t3_normality_nonparam_v1.csv):**\n"
       "1. A, B 그룹 정규성 확인 → 적절한 검정 선택 → 수행 → 결론\n\n"
       "**상황 B (t3_anova_v1.csv):**\n"
       "2. A, B, C 그룹 각각 정규성 확인 → 적절한 검정 선택 → 수행 → 결론\n"
       "   (모든 그룹 정규: ANOVA, 하나라도 비정규: Kruskal-Wallis)\n\n"
       "**요구사항:**\n"
       "- 각 단계(정규성 결과, 선택 이유, 검정 결과, 결론)를 명확히 출력하라."),
    code("import pandas as pd\nfrom scipy import stats\n\n"
         "# 상황 A\n"
         "df_a = pd.read_csv('../data/synthetic/t3_normality_nonparam_v1.csv')\n\n"
         "# 상황 B\n"
         "df_b = pd.read_csv('../data/synthetic/t3_anova_v1.csv')\n\n"
         "# YOUR CODE HERE\n"),
]

save('T3-QUIZ-02.ipynb', notebook(t3q2_cells))


# =============================================================
# T3-QUIZ-02-ANSWER.ipynb
# =============================================================
t3a2_cells = [
    md("# 유형 3 추가 연습 문제 Part 2 - 정답 및 해설 (Q09~Q15)"),

    md("---\n## Q09 정답 - Spearman 상관분석\n\n"
       "**핵심 포인트:**\n"
       "- Pearson: 선형 관계 + 정규분포 가정 → 정확한 선형 상관\n"
       "- Spearman: 순위 기반 → 비선형 단조 관계도 측정, 이상치에 강건\n"
       "- 두 계수 차이 큰 경우: 비선형 관계 가능성"),
    code("import pandas as pd\nfrom scipy.stats import spearmanr, pearsonr\n\n"
         "df = pd.read_csv('../data/synthetic/t3_correlation_v1.csv')\n\n"
         "# Spearman\n"
         "r_sp, p_sp = spearmanr(df['study_hours'], df['exam_score'])\n"
         "# Pearson\n"
         "r_pe, p_pe = pearsonr(df['study_hours'], df['exam_score'])\n\n"
         "print('=== study_hours vs exam_score 상관분석 비교 ===')\n"
         "print(f'Pearson  r={r_pe:.4f}  p={p_pe:.4f}')\n"
         "print(f'Spearman r={r_sp:.4f}  p={p_sp:.4f}')\n\n"
         "diff = abs(r_pe - r_sp)\n"
         "print(f'\\n두 계수 차이: {diff:.4f}')\n"
         "if diff < 0.05:\n"
         "    print('해석: 두 계수 차이 작음 → 선형 관계가 강함')\n"
         "else:\n"
         "    print('해석: 두 계수 차이 있음 → 비선형 단조 관계 가능성, 이상치 영향')\n\n"
         "print()\n"
         "if p_sp < 0.05:\n"
         "    print('결론: 유의미한 양의 상관관계 있음 (H0 기각)')\n"
         "else:\n"
         "    print('결론: 유의미한 상관관계 없음 (H0 채택)')"),

    md("---\n## Q10 정답 - Levene 등분산 검정\n\n"
       "**핵심 포인트:**\n"
       "- `ttest_ind`의 `equal_var` 파라미터:\n"
       "  - `True` (기본값): 등분산 가정한 Student's t-test\n"
       "  - `False`: 등분산 가정 없는 Welch's t-test (더 안전)"),
    code("import pandas as pd\nfrom scipy.stats import levene, ttest_ind\n\n"
         "df = pd.read_csv('../data/synthetic/t3_ttest_independent_v1.csv')\n"
         "group_a = df[df['group']=='A']['score']\n"
         "group_b = df[df['group']=='B']['score']\n\n"
         "# 1. Levene 등분산 검정\n"
         "lev_stat, lev_p = levene(group_a, group_b)\n"
         "print(f'Levene 통계량: {lev_stat:.4f}')\n"
         "print(f'p-value: {lev_p:.4f}')\n\n"
         "if lev_p >= 0.05:\n"
         "    print('결론: 등분산 가정 충족 (H0 채택) → equal_var=True')\n"
         "    eq_var = True\n"
         "else:\n"
         "    print('결론: 등분산 가정 불충족 (H0 기각) → equal_var=False (Welch)')\n"
         "    eq_var = False\n\n"
         "# 3. 적절한 t-검정\n"
         "t_stat, p_val = ttest_ind(group_a, group_b, equal_var=eq_var)\n"
         "test_type = 'Student t' if eq_var else \"Welch's t\"\n"
         "print(f'\\n[{test_type}-검정]')\n"
         "print(f't-통계량: {t_stat:.4f}')\n"
         "print(f'p-value: {p_val:.4f}')\n"
         "if p_val < 0.05:\n"
         "    print('결론: 귀무가설 기각 → 두 그룹 평균에 유의한 차이 있음')\n"
         "else:\n"
         "    print('결론: 귀무가설 채택 → 두 그룹 평균에 유의한 차이 없음')"),

    md("---\n## Q11 정답 - Wilcoxon 검정\n\n"
       "**핵심 포인트:**\n"
       "- `wilcoxon(before, after)` 또는 `wilcoxon(after - before)`\n"
       "- 대응 비모수 검정 = 대응표본 t-검정의 비모수 대안"),
    code("import pandas as pd\nfrom scipy.stats import shapiro, wilcoxon, ttest_rel\n\n"
         "df = pd.read_csv('../data/synthetic/t3_ttest_paired_v1.csv')\n\n"
         "# 1. 정규성 검정\n"
         "sw_b, p_b = shapiro(df['before'])\n"
         "sw_a, p_a = shapiro(df['after'])\n"
         "print(f'before 정규성: stat={sw_b:.4f}, p={p_b:.4f} → {\"정규\" if p_b>=0.05 else \"비정규\"}')\n"
         "print(f'after  정규성: stat={sw_a:.4f}, p={p_a:.4f} → {\"정규\" if p_a>=0.05 else \"비정규\"}')\n\n"
         "# 2. 검정 선택 및 수행\n"
         "if p_b >= 0.05 and p_a >= 0.05:\n"
         "    stat, p_val = ttest_rel(df['before'], df['after'])\n"
         "    print('\\n→ 정규성 충족: 대응표본 t-검정')\n"
         "else:\n"
         "    stat, p_val = wilcoxon(df['before'], df['after'])\n"
         "    print('\\n→ 정규성 미충족: Wilcoxon 부호순위 검정')\n\n"
         "print(f'통계량: {stat:.4f}')\n"
         "print(f'p-value: {p_val:.4f}')\n"
         "if p_val < 0.05:\n"
         "    print('결론: 귀무가설 기각 → 전후 유의한 차이 있음')\n"
         "else:\n"
         "    print('결론: 귀무가설 채택 → 전후 유의한 차이 없음')\n\n"
         "# 4. 대응 t-검정과 비교\n"
         "t_stat, t_p = ttest_rel(df['before'], df['after'])\n"
         "print(f'\\n대응 t-검정: t={t_stat:.4f}, p={t_p:.4f}')"),

    md("---\n## Q12 정답 - Kruskal-Wallis 검정\n\n"
       "**핵심 포인트:**\n"
       "- `kruskal(a, b, c)` - ANOVA의 비모수 대안\n"
       "- 3그룹 이상에서 하나라도 정규성 불충족 → Kruskal-Wallis"),
    code("import pandas as pd\nfrom scipy.stats import shapiro, kruskal, f_oneway\n\n"
         "df = pd.read_csv('../data/synthetic/t3_anova_v1.csv')\n"
         "groups = {g: df[df['group']==g]['value'] for g in ['A','B','C']}\n\n"
         "# 1. 각 그룹 정규성 검정\n"
         "all_normal = True\n"
         "for g, data in groups.items():\n"
         "    stat, p = shapiro(data)\n"
         "    normal = p >= 0.05\n"
         "    if not normal:\n"
         "        all_normal = False\n"
         "    print(f'{g}그룹: stat={stat:.4f}, p={p:.4f} → {\"정규\" if normal else \"비정규\"}')\n\n"
         "# 2. 검정 선택 및 수행\n"
         "if all_normal:\n"
         "    f_stat, f_p = f_oneway(*groups.values())\n"
         "    print('\\n→ 모든 그룹 정규: ANOVA')\n"
         "    h_stat, h_p = kruskal(*groups.values())  # 비교용\n"
         "    print(f'ANOVA: F={f_stat:.4f}, p={f_p:.4f}')\n"
         "else:\n"
         "    h_stat, h_p = kruskal(*groups.values())\n"
         "    print('\\n→ 정규성 불충족: Kruskal-Wallis')\n"
         "    f_stat, f_p = f_oneway(*groups.values())  # 비교용\n"
         "    print(f'Kruskal-Wallis: H={h_stat:.4f}, p={h_p:.4f}')\n\n"
         "if h_p < 0.05:\n"
         "    print('결론: 귀무가설 기각 → 그룹 간 유의한 차이 있음')\n"
         "else:\n"
         "    print('결론: 귀무가설 채택 → 그룹 간 유의한 차이 없음')\n\n"
         "print(f'\\n비교] ANOVA: F={f_stat:.4f}, p={f_p:.4f}')"),

    md("---\n## Q13 정답 - OLS 심화 해석\n\n"
       "**핵심 포인트:**\n"
       "- Adjusted R-squared: 변수 수 많을수록 R² 인위적 상승 → 조정 버전이 더 공정\n"
       "- 신뢰구간 포함 0 → 해당 변수 영향 불확실\n"
       "- F-통계량 p값: 전체 모델 유의성"),
    code("import pandas as pd\nimport statsmodels.api as sm\n\n"
         "df = pd.read_csv('../data/synthetic/t3_ols_regression_v1.csv')\n"
         "X = sm.add_constant(df[['x1','x2','x3']])\n"
         "y = df['y']\n"
         "model = sm.OLS(y, X).fit()\n\n"
         "# 2. 회귀식\n"
         "params = model.params\n"
         "print('회귀식:')\n"
         "print(f'y = {params[\"const\"]:.4f} + {params[\"x1\"]:.4f}*x1 + {params[\"x2\"]:.4f}*x2 + {params[\"x3\"]:.4f}*x3')\n\n"
         "# 95% 신뢰구간\n"
         "ci = model.conf_int()\n"
         "ci.columns = ['CI_lower', 'CI_upper']\n"
         "result = pd.concat([model.params.rename('coef'), model.pvalues.rename('p_value'), ci], axis=1)\n"
         "print('\\n계수 + 신뢰구간:')\n"
         "print(result.round(4))\n\n"
         "# Adjusted R-squared\n"
         "print(f'\\nR-squared:          {model.rsquared:.4f}')\n"
         "print(f'Adjusted R-squared: {model.rsquared_adj:.4f}')\n\n"
         "# 3. x1 1 증가 시 y 변화\n"
         "print(f'\\nx1 1 증가 시 y 예상 변화: {params[\"x1\"]:.4f}')\n\n"
         "# 4. F-통계량\n"
         "print(f'\\nF-통계량: {model.fvalue:.4f}')\n"
         "print(f'F p-value: {model.f_pvalue:.4f}')\n"
         "if model.f_pvalue < 0.05:\n"
         "    print('전체 모델이 통계적으로 유의함 (H0: 모든 계수=0 기각)')"),

    md("---\n## Q14 정답 - 로지스틱 심화\n\n"
       "**핵심 포인트:**\n"
       "- 오즈비 신뢰구간이 1 포함 시 → 해당 변수 통계적으로 유의하지 않을 수 있음\n"
       "- income 10,000 단위 해석: `exp(coef * 10000)` 또는 오즈비^10000\n"
       "- McFadden R² 0.2~0.4 → 우수한 적합도"),
    code("import pandas as pd\nimport numpy as np\nimport statsmodels.api as sm\n\n"
         "df = pd.read_csv('../data/synthetic/t3_logistic_v1.csv')\n"
         "X = sm.add_constant(df[['age','income','gender']])\n"
         "y = df['purchased']\n"
         "model = sm.Logit(y, X).fit(disp=0)\n\n"
         "# 2. 오즈비 + 95% 신뢰구간\n"
         "odds = np.exp(model.params)\n"
         "ci_low = np.exp(model.conf_int()[0])\n"
         "ci_high = np.exp(model.conf_int()[1])\n"
         "result = pd.DataFrame({\n"
         "    'coef': model.params,\n"
         "    'p_value': model.pvalues,\n"
         "    'odds_ratio': odds,\n"
         "    'CI_lower': ci_low,\n"
         "    'CI_upper': ci_high\n"
         "}).round(4)\n"
         "print('로지스틱 회귀 결과 (오즈비 + 신뢰구간):')\n"
         "print(result)\n\n"
         "# 3. income 10,000 증가 시 오즈비\n"
         "income_coef = model.params['income']\n"
         "income_or_10k = np.exp(income_coef * 10000)\n"
         "print(f'\\nincome 10,000 증가 시 오즈비: {income_or_10k:.4f}')\n"
         "if income_or_10k > 1:\n"
         "    print(f'해석: income 1만 증가 시 구매 가능성 {income_or_10k:.4f}배 증가')\n"
         "else:\n"
         "    print(f'해석: income 1만 증가 시 구매 가능성 {income_or_10k:.4f}배 (감소)')\n\n"
         "# 4. McFadden R-squared\n"
         "print(f'\\nMcFadden R-squared: {model.prsquared:.4f}')\n"
         "if model.prsquared >= 0.2:\n"
         "    print('적합도: 우수 (0.2 이상)')"),

    md("---\n## Q15 정답 - 검정 선택 플로우 전체\n\n"
       "**핵심 포인트:**\n"
       "- 정규성 → 등분산(Levene) → 검정 선택 순서로 진행\n"
       "- 3그룹: 하나라도 비정규 → Kruskal-Wallis\n"
       "- 모든 과정을 코드에서 자동으로 판단하도록 작성하면 재사용성 ↑"),
    code("import pandas as pd\nfrom scipy import stats\n\n"
         "print('=' * 50)\n"
         "print('상황 A: 2그룹 비교 (t3_normality_nonparam_v1)')\n"
         "print('=' * 50)\n"
         "df_a = pd.read_csv('../data/synthetic/t3_normality_nonparam_v1.csv')\n"
         "ga = df_a[df_a['group']=='A']['value']\n"
         "gb = df_a[df_a['group']=='B']['value']\n\n"
         "# 정규성 검정\n"
         "_, pa = stats.shapiro(ga)\n"
         "_, pb = stats.shapiro(gb)\n"
         "print(f'A 정규성 p={pa:.4f} → {\"정규\" if pa>=0.05 else \"비정규\"}')\n"
         "print(f'B 정규성 p={pb:.4f} → {\"정규\" if pb>=0.05 else \"비정규\"}')\n\n"
         "if pa >= 0.05 and pb >= 0.05:\n"
         "    stat, p = stats.ttest_ind(ga, gb)\n"
         "    print('선택: 독립표본 t-검정')\n"
         "else:\n"
         "    stat, p = stats.mannwhitneyu(ga, gb, alternative='two-sided')\n"
         "    print('선택: Mann-Whitney U 검정')\n\n"
         "print(f'통계량={stat:.4f}, p={p:.4f}')\n"
         "print('결론:', '귀무가설 기각 (차이 있음)' if p < 0.05 else '귀무가설 채택 (차이 없음)')\n\n"
         "print()\n"
         "print('=' * 50)\n"
         "print('상황 B: 3그룹 비교 (t3_anova_v1)')\n"
         "print('=' * 50)\n"
         "df_b = pd.read_csv('../data/synthetic/t3_anova_v1.csv')\n"
         "groups_b = {g: df_b[df_b['group']==g]['value'] for g in ['A','B','C']}\n\n"
         "all_norm = True\n"
         "for g, d in groups_b.items():\n"
         "    _, pg = stats.shapiro(d)\n"
         "    norm = pg >= 0.05\n"
         "    if not norm: all_norm = False\n"
         "    print(f'{g} 정규성 p={pg:.4f} → {\"정규\" if norm else \"비정규\"}')\n\n"
         "if all_norm:\n"
         "    stat, p = stats.f_oneway(*groups_b.values())\n"
         "    print('선택: One-way ANOVA')\n"
         "else:\n"
         "    stat, p = stats.kruskal(*groups_b.values())\n"
         "    print('선택: Kruskal-Wallis')\n\n"
         "print(f'통계량={stat:.4f}, p={p:.4f}')\n"
         "print('결론:', '귀무가설 기각 (차이 있음)' if p < 0.05 else '귀무가설 채택 (차이 없음)')"),
]

save('T3-QUIZ-02-ANSWER.ipynb', notebook(t3a2_cells))

print('\n완료! 생성된 파일:')
print('  T1: Q16~Q25 (10문제) + 정답')
print('  T2: Q05~Q08 (4문제) + 정답')
print('  T3: Q09~Q15 (7문제) + 정답')
