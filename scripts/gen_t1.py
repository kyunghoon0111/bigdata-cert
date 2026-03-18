"""
gen_t1.py - 빅데이터분석기사 실기 유형1 완전정복 노트북 생성기
생성 파일: notebooks/T1-데이터전처리.ipynb
"""
import json, os

# ── helper functions ──────────────────────────────────────────────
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
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)

# data path prefix (notebook lives in notebooks/)
D = "../data/synthetic"

# ── cells 리스트 ──────────────────────────────────────────────────
cells = []

# ================================================================
# TITLE & INTRO
# ================================================================
cells.append(md(
"""# 빅데이터분석기사 실기 - 유형 1 완전정복: 데이터 전처리
---

**시험 정보**
- 유형 1: 데이터 전처리 (3문제 x 10점 = 30점, 약 25분)
- pandas / numpy 활용 데이터 가공, 집계, 변환 문제
- 결과를 `print()` 로 출력 (소수점 반올림 주의)

**이 노트북 사용법**
1. 각 패턴의 **학습 코드** 를 먼저 실행하며 이해
2. **연습 문제** 를 직접 풀어봄
3. 모르겠으면 **정답 보기** 토글을 열어 확인
4. 코드 셀은 모두 **self-contained** (각 셀에 import + 데이터 로드 포함)

---

## 목차

### PART A: 기초 패턴 (1-10)
1. [결측치 처리](#pattern-1)
2. [데이터 타입 변환](#pattern-2)
3. [조건 필터링](#pattern-3)
4. [정렬과 순위](#pattern-4)
5. [Groupby 기초](#pattern-5)
6. [Groupby 심화](#pattern-6)
7. [이상치 처리](#pattern-7)
8. [파생변수 생성](#pattern-8)
9. [분위수/표준화/정규화](#pattern-9)
10. [문자열 처리](#pattern-10)

### PART B: 심화 패턴 (11-20)
11. [날짜/시간 처리](#pattern-11)
12. [누적/윈도우 연산](#pattern-12)
13. [비율 계산](#pattern-13)
14. [피벗 테이블](#pattern-14)
15. [Melt & Stack/Unstack](#pattern-15)
16. [데이터 병합](#pattern-16)
17. [중복 처리](#pattern-17)
18. [인덱싱 심화](#pattern-18)
19. [인코딩](#pattern-19)
20. [복합 실전 문제](#pattern-20)
"""))

cells.append(code(
"""# 공통 임포트 (참고용 - 각 코드 셀에도 포함되어 있음)
import pandas as pd
import numpy as np
print("pandas", pd.__version__)
print("numpy", np.__version__)
"""))

# ================================================================
# PART A: 기초 패턴 (1-10)
# ================================================================
cells.append(md("---\n# PART A: 기초 패턴 (Pattern 1-10)\n---"))

# ────────────────────────────────────────────────────────────────
# Pattern 1: 결측치 처리
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-1"></a>
## Pattern 1: 결측치 처리

| 함수 | 설명 | 예시 |
|------|------|------|
| `isna()` / `isnull()` | 결측 여부 확인 | `df.isna().sum()` |
| `dropna()` | 결측 행/열 제거 | `df.dropna(subset=['col'])` |
| `fillna(value)` | 특정 값으로 대체 | `df['col'].fillna(0)` |
| `fillna(method)` | ffill(앞값)/bfill(뒷값) | `df.fillna(method='ffill')` |
| `interpolate()` | 보간법 | `df['col'].interpolate()` |

**주의사항**
- `dropna()` 는 기본적으로 **행(axis=0)** 을 삭제
- `subset` 파라미터로 특정 열 기준 결측 제거 가능
- `fillna` 와 `groupby` 조합: `df['col'].fillna(df.groupby('grp')['col'].transform('mean'))`
- 시험에서는 결측치 처리 후 집계하는 문제가 자주 출제됨
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'print("=== 데이터 확인 ===")\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) 결측치 현황\n'
'print("=== 결측치 현황 ===")\n'
'print(df.isna().sum())\n'
'print()\n'
'\n'
'# 2) 특정 열 결측 행 제거\n'
'df_dropped = df.dropna(subset=["purchase_amt"])\n'
'print("purchase_amt 결측 제거 후 행수:", len(df_dropped))\n'
'\n'
'# 3) 평균으로 대체\n'
'df_filled = df.copy()\n'
'df_filled["age"] = df_filled["age"].fillna(df_filled["age"].mean())\n'
'print("age 평균 대체 후 결측:", df_filled["age"].isna().sum())\n'
'\n'
'# 4) 그룹별 평균으로 대체\n'
'df_grp = df.copy()\n'
'df_grp["purchase_amt"] = df_grp.groupby("region")["purchase_amt"].transform(\n'
'    lambda x: x.fillna(x.mean())\n'
')\n'
'print("region별 평균 대체 후 결측:", df_grp["purchase_amt"].isna().sum())\n'
'\n'
'# 5) ffill / bfill\n'
'df_fb = df.copy()\n'
'df_fb["grade"] = df_fb["grade"].fillna(method="ffill")\n'
'print("grade ffill 후 결측:", df_fb["grade"].isna().sum())\n'
))

cells.append(md(
"""### 연습 문제 1
**t1_missing_groupby_easy.csv** 를 이용하여:
1. `purchase_amt` 결측치가 있는 행을 **제거** 하시오
2. 결측 제거 후 **지역(region)별 평균 구매금액(purchase_amt)** 을 구하시오
3. 평균 구매금액이 **가장 높은 지역명** 을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_missing_groupby_easy.csv")

# 1) 결측 제거
df = df.dropna(subset=['purchase_amt'])

# 2) 지역별 평균
region_mean = df.groupby('region')['purchase_amt'].mean()
print(region_mean)

# 3) 최고 지역
top_region = region_mean.idxmax()
print(top_region)
```

**해설:** `dropna(subset=...)` 로 특정 열 기준 결측 제거 후, `groupby().mean()` 집계. `idxmax()` 로 최대값의 인덱스(지역명)를 얻는 것이 핵심.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 2: 데이터 타입 변환
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-2"></a>
## Pattern 2: 데이터 타입 변환

| 함수 | 설명 | 예시 |
|------|------|------|
| `astype(dtype)` | 타입 강제 변환 | `df['col'].astype(int)` |
| `pd.to_numeric()` | 숫자 변환 (에러 처리) | `pd.to_numeric(df['col'], errors='coerce')` |
| `pd.to_datetime()` | 날짜 변환 | `pd.to_datetime(df['col'], format='%Y-%m-%d')` |
| `df.dtypes` | 현재 타입 확인 | `df.dtypes` |

**주의사항**
- `errors='coerce'`: 변환 불가한 값을 NaN 으로 처리 (시험 필수!)
- `astype(int)` 는 NaN 이 있으면 에러 -> `astype('Int64')` (nullable) 사용
- 날짜 format: `%Y`(4자리연도), `%m`(월), `%d`(일), `%H`(시), `%M`(분)
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_groupby_sort_mid.csv")\n'
'print("=== 원본 타입 ===")\n'
'print(df.dtypes)\n'
'print()\n'
'\n'
'# 1) order_date 를 datetime 으로 변환\n'
'df["order_date"] = pd.to_datetime(df["order_date"])\n'
'print("변환 후 order_date dtype:", df["order_date"].dtype)\n'
'\n'
'# 2) 연/월/일 추출\n'
'df["year"] = df["order_date"].dt.year\n'
'df["month"] = df["order_date"].dt.month\n'
'df["day"] = df["order_date"].dt.day\n'
'print(df[["order_date", "year", "month", "day"]].head())\n'
'print()\n'
'\n'
'# 3) to_numeric 사용 예시\n'
'sample = pd.Series(["10", "20", "abc", "40"])\n'
'converted = pd.to_numeric(sample, errors="coerce")\n'
'print("to_numeric 결과:", converted.tolist())\n'
'\n'
'# 4) astype 사용\n'
'df["quantity"] = df["quantity"].astype(float)\n'
'print("quantity dtype:", df["quantity"].dtype)\n'
))

cells.append(md(
"""### 연습 문제 2
**t1_groupby_sort_mid.csv** 를 이용하여:
1. `order_date` 를 datetime 타입으로 변환하시오
2. 주문 **월(month)** 을 추출하여 새 컬럼 `month` 를 만드시오
3. 월별 총 매출(`total_price` 합계)을 구하고, **매출이 가장 높은 월** 을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_groupby_sort_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_groupby_sort_mid.csv")

# 1) datetime 변환
df['order_date'] = pd.to_datetime(df['order_date'])

# 2) 월 추출
df['month'] = df['order_date'].dt.month

# 3) 월별 총 매출
monthly = df.groupby('month')['total_price'].sum()
print(monthly)
print("매출 최고 월:", monthly.idxmax())
```

**해설:** `pd.to_datetime()` 으로 변환 후 `.dt.month` 로 월 추출. 시험에서 날짜 변환은 거의 필수로 등장하므로 이 패턴을 반드시 숙지.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 3: 조건 필터링
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-3"></a>
## Pattern 3: 조건 필터링

| 함수 | 설명 | 예시 |
|------|------|------|
| `df[조건]` | 불리언 인덱싱 | `df[df['age'] >= 30]` |
| `&` / `\\|` | AND / OR (괄호 필수!) | `df[(조건1) & (조건2)]` |
| `isin(list)` | 목록 포함 여부 | `df[df['col'].isin(['A','B'])]` |
| `between(a,b)` | 범위 필터 | `df[df['age'].between(20,30)]` |
| `str.contains()` | 문자열 포함 | `df[df['name'].str.contains('kim')]` |
| `query()` | 문자열 조건식 | `df.query('age >= 30 and gender == "M"')` |

**주의사항**
- 복합 조건 시 **각 조건에 괄호** 필수: `(조건1) & (조건2)`
- `~` 연산자로 조건 반전: `df[~df['col'].isin(['X'])]`
- `str.contains()` 는 NaN 에러 -> `na=False` 추가
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'df = df.dropna()  # 깨끗한 데이터로 시작\n'
'print("전체 행수:", len(df))\n'
'print()\n'
'\n'
'# 1) 단일 조건\n'
'print("=== 여성만 ===")\n'
'female = df[df["gender"] == "F"]\n'
'print("여성 수:", len(female))\n'
'\n'
'# 2) 복합 조건 (AND)\n'
'print("\\n=== 여성 AND 40세 이상 ===")\n'
'cond = df[(df["gender"] == "F") & (df["age"] >= 40)]\n'
'print("결과 수:", len(cond))\n'
'\n'
'# 3) isin\n'
'print("\\n=== 서울 또는 부산 ===")\n'
'metro = df[df["region"].isin(["Seoul", "Busan"])]\n'
'print("결과 수:", len(metro))\n'
'\n'
'# 4) between\n'
'print("\\n=== 나이 25~35 ===")\n'
'mid_age = df[df["age"].between(25, 35)]\n'
'print("결과 수:", len(mid_age))\n'
'\n'
'# 5) query\n'
'print("\\n=== query 사용 ===")\n'
'q = df.query("age >= 30 and purchase_amt > 50000")\n'
'print("결과 수:", len(q))\n'
))

cells.append(md(
"""### 연습 문제 3
**t1_missing_groupby_easy.csv** 를 이용하여:
1. 결측치를 모두 제거하시오
2. **여성(gender=='F')** 이면서 **40세 이상** 인 데이터를 필터링하시오
3. 필터링된 데이터에서 **등급(grade)별 평균 구매금액** 을 구하시오
4. 결과를 평균 구매금액 **내림차순** 으로 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_missing_groupby_easy.csv")

# 1) 결측 제거
df = df.dropna()

# 2) 조건 필터링
filtered = df[(df['gender'] == 'F') & (df['age'] >= 40)]

# 3) 등급별 평균
result = filtered.groupby('grade')['purchase_amt'].mean()

# 4) 내림차순 정렬
result = result.sort_values(ascending=False)
print(result)
```

**해설:** 복합 조건 필터링에서 `&` 사용 시 각 조건을 **반드시 괄호로** 감싸야 함. 필터 후 groupby 집계는 가장 흔한 시험 패턴.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 4: 정렬과 순위
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-4"></a>
## Pattern 4: 정렬과 순위

| 함수 | 설명 | 예시 |
|------|------|------|
| `sort_values()` | 값 기준 정렬 | `df.sort_values('col', ascending=False)` |
| `nlargest(n, col)` | 상위 n개 | `df.nlargest(3, 'score')` |
| `nsmallest(n, col)` | 하위 n개 | `df.nsmallest(3, 'score')` |
| `rank()` | 순위 매기기 | `df['col'].rank(ascending=False)` |

**rank method 옵션**
- `'average'` (기본): 동순위 평균
- `'min'`: 동순위 중 최소 순위
- `'max'`: 동순위 중 최대 순위
- `'first'`: 먼저 나온 순
- `'dense'`: 빽빽한 순위 (1,2,2,3...)
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_quantile_standard_easy.csv")\n'
'print("=== 데이터 확인 ===")\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) 수학 점수 내림차순 정렬\n'
'print("=== 수학 점수 상위 5명 ===")\n'
'print(df.sort_values("math_score", ascending=False).head())\n'
'print()\n'
'\n'
'# 2) nlargest\n'
'print("=== 영어 점수 Top 3 ===")\n'
'print(df.nlargest(3, "english_score"))\n'
'print()\n'
'\n'
'# 3) 전체 순위\n'
'df["math_rank"] = df["math_score"].rank(ascending=False, method="min")\n'
'print("=== 순위 추가 ===")\n'
'print(df[["student_id", "math_score", "math_rank"]].sort_values("math_rank").head())\n'
'print()\n'
'\n'
'# 4) 그룹별 순위\n'
'df["class_rank"] = df.groupby("class")["math_score"].rank(ascending=False, method="min")\n'
'print("=== 반별 순위 ===")\n'
'print(df[["student_id", "class", "math_score", "class_rank"]].sort_values(["class", "class_rank"]).head(10))\n'
))

cells.append(md(
"""### 연습 문제 4
**t1_quantile_standard_easy.csv** 를 이용하여:
1. 수학 점수(math_score) 기준으로 **전체 순위** 를 매기시오 (내림차순, method='min')
2. 반(class)별로 수학 점수 **반 내 순위** 도 매기시오
3. **전체 순위 1등** 학생의 student_id 를 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_quantile_standard_easy.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_quantile_standard_easy.csv")

# 1) 전체 순위
df['total_rank'] = df['math_score'].rank(ascending=False, method='min')

# 2) 반별 순위
df['class_rank'] = df.groupby('class')['math_score'].rank(ascending=False, method='min')

# 3) 1등 학생
top_student = df[df['total_rank'] == 1]['student_id'].values[0]
print("전체 1등:", top_student)
```

**해설:** `rank(ascending=False)` 는 값이 클수록 1등. `groupby().rank()` 로 그룹 내 순위를 매길 수 있음. `method='min'` 은 동순위 시 작은 순위 부여.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 5: Groupby 기초
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-5"></a>
## Pattern 5: Groupby 기초

| 함수 | 설명 | 예시 |
|------|------|------|
| `groupby('col').mean()` | 그룹별 평균 | `df.groupby('dept')['salary'].mean()` |
| `groupby().agg()` | 복수 집계 | `df.groupby('dept').agg({'sal':'mean','cnt':'sum'})` |
| `groupby().agg(함수리스트)` | 한 컬럼 복수 집계 | `df.groupby('dept')['sal'].agg(['mean','sum'])` |
| named agg | 결과 컬럼명 지정 | `df.groupby('dept').agg(avg_sal=('sal','mean'))` |

**핵심 집계 함수**: `mean, sum, count, min, max, std, var, median, first, last, nunique`

**주의사항**
- `count()` 는 NaN 제외, `size()` 는 NaN 포함
- `agg` 딕셔너리: `{'컬럼명': '함수'}`
- `as_index=False` 로 인덱스 대신 컬럼으로 유지
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_groupby_sort_mid.csv")\n'
'print("=== 데이터 확인 ===")\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) 기본 groupby\n'
'print("=== 카테고리별 평균 단가 ===")\n'
'print(df.groupby("product_category")["unit_price"].mean())\n'
'print()\n'
'\n'
'# 2) named agg\n'
'print("=== 카테고리별 복수 집계 ===")\n'
'result = df.groupby("product_category").agg(\n'
'    total_sales=("total_price", "sum"),\n'
'    avg_qty=("quantity", "mean"),\n'
'    order_count=("order_id", "count")\n'
')\n'
'print(result)\n'
'print()\n'
'\n'
'# 3) 정렬 조합\n'
'print("=== 총매출 Top 3 카테고리 ===")\n'
'top3 = df.groupby("product_category")["total_price"].sum().nlargest(3)\n'
'print(top3)\n'
))

cells.append(md(
"""### 연습 문제 5
**t1_groupby_sort_mid.csv** 를 이용하여:
1. 제품 카테고리(product_category)별 **총매출(total_price 합)** 과 **평균 수량(quantity 평균)** 을 구하시오
2. 총매출 기준 **상위 3개 카테고리** 를 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_groupby_sort_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_groupby_sort_mid.csv")

# 1) 카테고리별 집계
result = df.groupby('product_category').agg(
    total_sales=('total_price', 'sum'),
    avg_quantity=('quantity', 'mean')
)

# 2) 총매출 Top 3
top3 = result.sort_values('total_sales', ascending=False).head(3)
print(top3)
```

**해설:** `agg` 의 named aggregation 문법 `컬럼명=('원본컬럼', '함수')` 을 사용하면 결과 컬럼명을 깔끔하게 지정 가능. `sort_values().head(3)` 또는 `nlargest(3, 'col')` 사용.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 6: Groupby 심화
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-6"></a>
## Pattern 6: Groupby 심화 (transform, apply, filter)

| 함수 | 설명 | 예시 |
|------|------|------|
| `transform()` | 그룹 집계값을 원본 크기로 복원 | `df.groupby('dept')['sal'].transform('mean')` |
| `apply(func)` | 그룹별 사용자 함수 적용 | `df.groupby('dept').apply(lambda x: ...)` |
| `filter(func)` | 그룹 단위 필터 (HAVING절) | `df.groupby('dept').filter(lambda x: len(x) >= 5)` |

**transform vs agg**
- `agg`: 그룹 수만큼 결과 (축소)
- `transform`: 원본 행 수 유지 (브로드캐스트)
- transform 활용: 그룹 평균 대비 차이, 그룹 내 정규화 등
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_outlier_filter_mid.csv")\n'
'print("=== 데이터 확인 ===")\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) transform: 부서 평균 급여\n'
'df["dept_avg_salary"] = df.groupby("department")["salary"].transform("mean")\n'
'df["salary_diff"] = df["salary"] - df["dept_avg_salary"]\n'
'print("=== 부서 평균 대비 급여 차이 ===")\n'
'print(df[["employee_id", "department", "salary", "dept_avg_salary", "salary_diff"]].head(10))\n'
'print()\n'
'\n'
'# 2) filter: 부서 인원 5명 이상만\n'
'df2 = pd.read_csv("' + D + '/t1_outlier_filter_mid.csv")\n'
'filtered = df2.groupby("department").filter(lambda x: len(x) >= 5)\n'
'print("필터 전:", len(df2), "-> 필터 후:", len(filtered))\n'
'print("남은 부서:", filtered["department"].unique())\n'
'print()\n'
'\n'
'# 3) apply 예시: 각 부서별 상위 2명\n'
'df3 = pd.read_csv("' + D + '/t1_outlier_filter_mid.csv")\n'
'top2_per_dept = df3.groupby("department").apply(\n'
'    lambda x: x.nlargest(2, "salary")\n'
').reset_index(drop=True)\n'
'print("=== 부서별 급여 상위 2명 ===")\n'
'print(top2_per_dept[["department", "employee_id", "salary"]])\n'
))

cells.append(md(
"""### 연습 문제 6
**t1_outlier_filter_mid.csv** 를 이용하여:
1. 각 직원의 급여(salary)에서 **소속 부서(department)의 평균 급여** 를 뺀 차이 컬럼(`salary_diff`)을 만드시오 (transform 활용)
2. `salary_diff` 가 **양수인 직원** (평균 이상)의 수를 출력하시오
3. **부서별 인원이 5명 이상** 인 부서만 남기고 (filter), 해당 부서들의 평균 성과점수(performance_score)를 구하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_outlier_filter_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_outlier_filter_mid.csv")

# 1) transform 으로 부서 평균 급여 차이
df['dept_mean'] = df.groupby('department')['salary'].transform('mean')
df['salary_diff'] = df['salary'] - df['dept_mean']

# 2) 평균 이상 직원 수
above_avg = df[df['salary_diff'] > 0]
print("평균 이상 직원 수:", len(above_avg))

# 3) filter 후 평균 성과점수
filtered = df.groupby('department').filter(lambda x: len(x) >= 5)
result = filtered.groupby('department')['performance_score'].mean()
print(result)
```

**해설:** `transform('mean')` 은 원본 행 수를 유지하면서 그룹 평균을 붙여줌. `filter()` 는 SQL의 HAVING절과 같은 역할.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 7: 이상치 처리
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-7"></a>
## Pattern 7: 이상치 처리

| 방법 | 설명 | 핵심 코드 |
|------|------|----------|
| IQR | 사분위 범위 기반 | Q1 - 1.5*IQR ~ Q3 + 1.5*IQR |
| Z-score | 표준 편차 기반 | abs(z) > 2 or 3 이면 이상치 |
| Clip (캡핑) | 상/하한 제한 | `df['col'].clip(lower, upper)` |

**IQR 방법 공식** (시험 단골!)
```
Q1 = df['col'].quantile(0.25)
Q3 = df['col'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
df_clean = df[(df['col'] >= lower) & (df['col'] <= upper)]
```
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_outlier_filter_mid.csv")\n'
'print("=== salary 기술통계 ===")\n'
'print(df["salary"].describe())\n'
'print()\n'
'\n'
'# 1) IQR 방법\n'
'Q1 = df["salary"].quantile(0.25)\n'
'Q3 = df["salary"].quantile(0.75)\n'
'IQR = Q3 - Q1\n'
'lower = Q1 - 1.5 * IQR\n'
'upper = Q3 + 1.5 * IQR\n'
'print("Q1={}, Q3={}, IQR={}".format(Q1, Q3, IQR))\n'
'print("정상 범위: [{}, {}]".format(lower, upper))\n'
'\n'
'df_iqr = df[(df["salary"] >= lower) & (df["salary"] <= upper)]\n'
'print("IQR 제거: {} -> {} (제거: {})".format(len(df), len(df_iqr), len(df)-len(df_iqr)))\n'
'print()\n'
'\n'
'# 2) Z-score 방법\n'
'df["z_salary"] = (df["salary"] - df["salary"].mean()) / df["salary"].std()\n'
'outliers_z = df[df["z_salary"].abs() > 2]\n'
'print("Z-score |z|>2 이상치: {}개".format(len(outliers_z)))\n'
'print()\n'
'\n'
'# 3) Clip (캡핑)\n'
'df["salary_clipped"] = df["salary"].clip(lower=lower, upper=upper)\n'
'print("=== Clip 전후 비교 ===")\n'
'print("원본 min/max:", df["salary"].min(), df["salary"].max())\n'
'print("Clip min/max:", df["salary_clipped"].min(), df["salary_clipped"].max())\n'
))

cells.append(md(
"""### 연습 문제 7
**t1_outlier_filter_mid.csv** 를 이용하여:
1. salary 컬럼에 대해 **IQR 방법** 으로 이상치를 제거하시오
2. 이상치 제거 후 **부서(department)별 평균 급여** 를 구하시오
3. 평균 급여가 가장 높은 부서명과 그 평균 급여(소수점 둘째자리 반올림)를 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_outlier_filter_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_outlier_filter_mid.csv")

# 1) IQR 이상치 제거
Q1 = df['salary'].quantile(0.25)
Q3 = df['salary'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
df = df[(df['salary'] >= lower) & (df['salary'] <= upper)]

# 2) 부서별 평균 급여
dept_mean = df.groupby('department')['salary'].mean()

# 3) 최고 부서
top_dept = dept_mean.idxmax()
top_salary = round(dept_mean.max(), 2)
print("최고 부서: {}, 평균 급여: {}".format(top_dept, top_salary))
```

**해설:** IQR 방법은 `Q1 - 1.5*IQR` ~ `Q3 + 1.5*IQR` 범위 밖을 이상치로 판단. 시험에서 가장 자주 출제되는 이상치 처리법. `round()` 으로 소수점 처리 잊지 말것.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 8: 파생변수 생성
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-8"></a>
## Pattern 8: 파생변수 생성

| 함수 | 설명 | 예시 |
|------|------|------|
| 산술 연산 | 컬럼 간 계산 | `df['total'] = df['qty'] * df['price']` |
| `np.where()` | 이진 조건 | `np.where(조건, 참값, 거짓값)` |
| `np.select()` | 다중 조건 | `np.select(조건리스트, 값리스트, default)` |
| `pd.cut()` | 구간 분할 (동일 간격) | `pd.cut(df['age'], bins=[0,20,40,60])` |
| `pd.qcut()` | 분위수 분할 (동일 개수) | `pd.qcut(df['score'], q=4)` |

**np.where vs np.select**
- `np.where`: 조건이 1개일 때 (if-else)
- `np.select`: 조건이 2개 이상일 때 (if-elif-else)
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_outlier_filter_mid.csv")\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) 산술 파생변수\n'
'df["salary_per_year"] = df["salary"] / df["years_exp"].replace(0, np.nan)\n'
'print("=== salary_per_year ===")\n'
'print(df[["employee_id", "salary", "years_exp", "salary_per_year"]].head())\n'
'print()\n'
'\n'
'# 2) np.where (이진)\n'
'df["high_performer"] = np.where(df["performance_score"] >= 4, "Yes", "No")\n'
'print("=== high_performer ===")\n'
'print(df["high_performer"].value_counts())\n'
'print()\n'
'\n'
'# 3) np.select (다중 조건)\n'
'conditions = [\n'
'    df["salary"] >= 80000,\n'
'    df["salary"] >= 50000,\n'
'    df["salary"] < 50000\n'
']\n'
'choices = ["High", "Mid", "Low"]\n'
'df["salary_level"] = np.select(conditions, choices, default="Unknown")\n'
'print("=== salary_level ===")\n'
'print(df["salary_level"].value_counts())\n'
'print()\n'
'\n'
'# 4) pd.cut\n'
'df2 = pd.read_csv("' + D + '/t1_quantile_standard_easy.csv")\n'
'df2["math_grade"] = pd.cut(df2["math_score"], bins=[0, 60, 70, 80, 90, 100],\n'
'                           labels=["F", "D", "C", "B", "A"])\n'
'print("=== pd.cut 등급 ===")\n'
'print(df2["math_grade"].value_counts().sort_index())\n'
'\n'
'# 5) pd.qcut\n'
'df2["math_qcut"] = pd.qcut(df2["math_score"], q=4, labels=["Q1","Q2","Q3","Q4"])\n'
'print("\\n=== pd.qcut 분위 ===")\n'
'print(df2["math_qcut"].value_counts().sort_index())\n'
))

cells.append(md(
"""### 연습 문제 8
**t1_outlier_filter_mid.csv** 를 이용하여:
1. `salary_per_year` = salary / years_exp 파생변수를 만드시오 (years_exp 가 0 이면 NaN 처리)
2. `salary_per_year` 가 NaN 인 행을 제거하시오
3. `salary_per_year` 가 **10000 이상** 인 직원의 수를 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_outlier_filter_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_outlier_filter_mid.csv")

# 1) 파생변수 생성 (0은 NaN 처리)
df['salary_per_year'] = df['salary'] / df['years_exp'].replace(0, np.nan)

# 2) NaN 제거
df = df.dropna(subset=['salary_per_year'])

# 3) 조건 필터 후 개수
count = len(df[df['salary_per_year'] >= 10000])
print("salary_per_year >= 10000:", count)
```

**해설:** 0으로 나누기 방지를 위해 `replace(0, np.nan)` 사용. 파생변수 생성 후 조건 필터는 매우 흔한 시험 패턴.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 9: 분위수/표준화/정규화
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-9"></a>
## Pattern 9: 분위수 / 표준화 / 정규화

| 개념 | 공식 | pandas |
|------|------|--------|
| 분위수 | Q1(25%), Q2(50%), Q3(75%) | `df['col'].quantile(0.75)` |
| Z-score (표준화) | (x - mean) / std | 직접 계산 |
| Min-Max (정규화) | (x - min) / (max - min) | 직접 계산 |

**주의사항**
- 시험에서는 sklearn 사용 불가인 경우가 많으므로 **직접 계산** 연습 필수!
- `quantile([0.25, 0.5, 0.75])` 으로 한번에 여러 분위수 가능
- percentile 은 numpy: `np.percentile(arr, 75)`
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_quantile_standard_easy.csv")\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) 분위수\n'
'Q1 = df["math_score"].quantile(0.25)\n'
'Q2 = df["math_score"].quantile(0.50)  # 중앙값\n'
'Q3 = df["math_score"].quantile(0.75)\n'
'print("Q1={}, Q2(중앙값)={}, Q3={}".format(Q1, Q2, Q3))\n'
'print()\n'
'\n'
'# 2) Z-score 표준화 (직접 계산)\n'
'mean_val = df["math_score"].mean()\n'
'std_val = df["math_score"].std()\n'
'df["math_zscore"] = (df["math_score"] - mean_val) / std_val\n'
'print("=== Z-score 결과 ===")\n'
'print(df[["student_id", "math_score", "math_zscore"]].head())\n'
'print("Z-score 평균: {:.4f}, 표준편차: {:.4f}".format(df["math_zscore"].mean(), df["math_zscore"].std()))\n'
'print()\n'
'\n'
'# 3) Min-Max 정규화 (직접 계산)\n'
'min_val = df["math_score"].min()\n'
'max_val = df["math_score"].max()\n'
'df["math_minmax"] = (df["math_score"] - min_val) / (max_val - min_val)\n'
'print("=== Min-Max 결과 ===")\n'
'print(df[["student_id", "math_score", "math_minmax"]].head())\n'
'print("Min-Max 범위: [{}, {}]".format(df["math_minmax"].min(), df["math_minmax"].max()))\n'
'\n'
'# 4) Q3 이상인 학생 필터\n'
'q3_above = df[df["math_score"] >= Q3]\n'
'print("\\nQ3 이상 학생 수:", len(q3_above))\n'
))

cells.append(md(
"""### 연습 문제 9
**t1_quantile_standard_easy.csv** 를 이용하여:
1. 수학 점수(math_score) 의 **Q3 (75% 분위수)** 를 구하시오
2. Q3 이상인 학생들의 **평균 영어 점수(english_score)** 를 소수점 둘째자리에서 반올림하여 출력하시오
3. 수학 점수를 **Z-score 표준화** 하여 Z-score 가 **2.0 이상** 인 학생의 student_id 를 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_quantile_standard_easy.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_quantile_standard_easy.csv")

# 1) Q3
Q3 = df['math_score'].quantile(0.75)
print("Q3:", Q3)

# 2) Q3 이상 학생의 평균 영어 점수
q3_students = df[df['math_score'] >= Q3]
avg_eng = round(q3_students['english_score'].mean(), 2)
print("Q3 이상 학생 평균 영어:", avg_eng)

# 3) Z-score >= 2.0
mean_val = df['math_score'].mean()
std_val = df['math_score'].std()
df['z_score'] = (df['math_score'] - mean_val) / std_val
high_z = df[df['z_score'] >= 2.0]
print("Z-score >= 2.0 학생:", high_z['student_id'].tolist())
```

**해설:** 분위수는 `quantile()`, 표준화는 `(x - mean) / std` 직접 계산. 시험에서 sklearn 없이 직접 계산하라는 문제 자주 출제.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 10: 문자열 처리
# ────────────────────────────────────────────────────────────────
cells.append(md(
r"""<a id="pattern-10"></a>
## Pattern 10: 문자열 처리

| 함수 | 설명 | 예시 |
|------|------|------|
| `str.contains()` | 포함 여부 | `df[df['col'].str.contains('abc', na=False)]` |
| `str.extract()` | 정규식 추출 | `df['col'].str.extract(r'(\d+)')` |
| `str.replace()` | 문자열 치환 | `df['col'].str.replace('old', 'new')` |
| `str.split()` | 문자열 분리 | `df['col'].str.split('-', expand=True)` |
| `str.len()` | 문자열 길이 | `df['col'].str.len()` |
| `str.lower()` / `str.upper()` | 대소문자 변환 | `df['col'].str.upper()` |
| `str.strip()` | 공백 제거 | `df['col'].str.strip()` |
| `str[:n]` / `str[n:]` | 슬라이싱 | `df['col'].str[:3]` |

**주의사항**
- `str.contains()` 에서 NaN 이 있으면 에러 -> `na=False` 필수
- `str.extract()` 는 반드시 **캡처 그룹 ()** 사용
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'df = df.dropna()\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) customer_id 에서 숫자 추출\n'
'df["cust_num"] = df["customer_id"].str.extract(r"(\\d+)")\n'
'print("=== 숫자 추출 ===")\n'
'print(df[["customer_id", "cust_num"]].head())\n'
'print()\n'
'\n'
'# 2) str.contains\n'
'print("=== customer_id 에 \'00\' 포함 ===")\n'
'has_00 = df[df["customer_id"].str.contains("00", na=False)]\n'
'print("\'00\' 포함 고객 수:", len(has_00))\n'
'print()\n'
'\n'
'# 3) str.len\n'
'df["id_length"] = df["customer_id"].str.len()\n'
'print("=== customer_id 길이 ===")\n'
'print(df["id_length"].value_counts())\n'
'print()\n'
'\n'
'# 4) str.upper / str.lower\n'
'df["region_upper"] = df["region"].str.upper()\n'
'print("=== 대문자 변환 ===")\n'
'print(df["region_upper"].unique())\n'
'\n'
'# 5) str.replace\n'
'df["region_clean"] = df["region"].str.replace("Seoul", "SE")\n'
'print("\\n=== replace 결과 ===")\n'
'print(df["region_clean"].unique())\n'
))

cells.append(md(
r"""### 연습 문제 10
**t1_missing_groupby_easy.csv** 를 이용하여:
1. 결측치를 제거하시오
2. `customer_id` 에서 **숫자 부분만 추출** 하여 `cust_num` 컬럼을 만드시오 (str.extract 사용)
3. `cust_num` 을 **정수(int)** 로 변환하시오
4. `cust_num` 이 **100 이상** 인 고객의 수를 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
r"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_missing_groupby_easy.csv")

# 1) 결측 제거
df = df.dropna()

# 2) 숫자 추출
df['cust_num'] = df['customer_id'].str.extract(r'(\d+)')

# 3) 정수 변환
df['cust_num'] = df['cust_num'].astype(int)

# 4) 100 이상 고객 수
count = len(df[df['cust_num'] >= 100])
print("cust_num >= 100:", count)
```

**해설:** `str.extract(r'(\d+)')` 에서 `\d+` 는 연속 숫자를 의미. 괄호(캡처 그룹)가 반드시 있어야 함. 추출 후 `astype(int)` 로 타입 변환.
</details>
"""))

# ================================================================
# PART B: 심화 패턴 (11-20)
# ================================================================
cells.append(md("---\n# PART B: 심화 패턴 (Pattern 11-20)\n---"))

# ────────────────────────────────────────────────────────────────
# Pattern 11: 날짜/시간 처리
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-11"></a>
## Pattern 11: 날짜/시간 처리

| 속성/함수 | 설명 | 예시 |
|-----------|------|------|
| `pd.to_datetime()` | 날짜 변환 | `pd.to_datetime(df['date'])` |
| `dt.year` | 연도 | `df['date'].dt.year` |
| `dt.month` | 월 | `df['date'].dt.month` |
| `dt.day` | 일 | `df['date'].dt.day` |
| `dt.quarter` | 분기 | `df['date'].dt.quarter` |
| `dt.dayofweek` | 요일(0=월) | `df['date'].dt.dayofweek` |
| `dt.day_name()` | 요일명 | `df['date'].dt.day_name()` |
| 기간 계산 | 날짜 차이 | `(날짜2 - 날짜1).dt.days` |

**format 코드**: `%Y`(4자리연도), `%y`(2자리), `%m`(월), `%d`(일), `%H`(시24), `%M`(분), `%S`(초)
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_groupby_sort_mid.csv")\n'
'\n'
'# 1) datetime 변환\n'
'df["order_date"] = pd.to_datetime(df["order_date"])\n'
'\n'
'# 2) 각종 추출\n'
'df["year"] = df["order_date"].dt.year\n'
'df["month"] = df["order_date"].dt.month\n'
'df["quarter"] = df["order_date"].dt.quarter\n'
'df["dayofweek"] = df["order_date"].dt.dayofweek  # 0=월요일\n'
'df["day_name"] = df["order_date"].dt.day_name()\n'
'print("=== 날짜 파생변수 ===")\n'
'print(df[["order_date", "year", "month", "quarter", "dayofweek", "day_name"]].head(10))\n'
'print()\n'
'\n'
'# 3) 월별 집계\n'
'monthly = df.groupby("month").agg(\n'
'    order_count=("order_id", "count"),\n'
'    total_sales=("total_price", "sum")\n'
').sort_values("total_sales", ascending=False)\n'
'print("=== 월별 주문건수 + 매출 (매출 내림차순) ===")\n'
'print(monthly)\n'
'print()\n'
'\n'
'# 4) 기간 계산\n'
'df["days_from_first"] = (df["order_date"] - df["order_date"].min()).dt.days\n'
'print("=== 첫 주문 대비 경과일 ===")\n'
'print(df[["order_date", "days_from_first"]].head())\n'
))

cells.append(md(
"""### 연습 문제 11
**t1_groupby_sort_mid.csv** 를 이용하여:
1. `order_date` 를 datetime 으로 변환하시오
2. **월(month)** 을 추출하시오
3. 월별 **주문 건수** 와 **총 매출(total_price 합계)** 을 구하시오
4. 총 매출 기준 **내림차순** 으로 정렬하여 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_groupby_sort_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_groupby_sort_mid.csv")

# 1) datetime 변환
df['order_date'] = pd.to_datetime(df['order_date'])

# 2) 월 추출
df['month'] = df['order_date'].dt.month

# 3) 월별 집계
monthly = df.groupby('month').agg(
    order_count=('order_id', 'count'),
    total_sales=('total_price', 'sum')
)

# 4) 매출 내림차순
result = monthly.sort_values('total_sales', ascending=False)
print(result)
```

**해설:** `dt.month` 로 월 추출 후 groupby 집계. named agg 문법으로 깔끔하게 결과 컬럼명 지정.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 12: 누적/윈도우 연산
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-12"></a>
## Pattern 12: 누적 / 윈도우 연산

| 함수 | 설명 | 예시 |
|------|------|------|
| `cumsum()` | 누적 합계 | `df['cum'] = df['sales'].cumsum()` |
| `cummax()` / `cummin()` | 누적 최대/최소 | `df['sales'].cummax()` |
| `cumprod()` | 누적 곱 | `df['val'].cumprod()` |
| `rolling(n)` | n일 이동 윈도우 | `df['sales'].rolling(3).mean()` |
| `expanding()` | 확장 윈도우 | `df['sales'].expanding().mean()` |
| `shift(n)` | n행 이동 | `df['sales'].shift(1)` (전일값) |
| `diff(n)` | n행 차이 | `df['sales'].diff(1)` (전일 대비) |
| `pct_change()` | 변화율 | `df['sales'].pct_change()` |

**groupby와 조합**
- `df.groupby('cat')['sales'].cumsum()`: 그룹별 누적합
- `df.groupby('cat')['sales'].rolling(3).mean()`: 그룹별 이동평균 (주의: reset_index 필요)
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_ratio_cumsum_mid.csv")\n'
'print("=== 데이터 확인 ===")\n'
'print(df.head(10))\n'
'print()\n'
'\n'
'# 정렬 (날짜순)\n'
'df["date"] = pd.to_datetime(df["date"])\n'
'df = df.sort_values(["category", "date"]).reset_index(drop=True)\n'
'\n'
'# 1) 전체 누적합\n'
'df["cum_sales"] = df.groupby("category")["sales"].cumsum()\n'
'print("=== 카테고리별 누적 매출 ===")\n'
'print(df[["date", "category", "sales", "cum_sales"]].head(10))\n'
'print()\n'
'\n'
'# 2) 3일 이동평균\n'
'df["ma3"] = df.groupby("category")["sales"].transform(\n'
'    lambda x: x.rolling(3, min_periods=1).mean()\n'
')\n'
'print("=== 3일 이동평균 ===")\n'
'print(df[["date", "category", "sales", "ma3"]].head(10))\n'
'print()\n'
'\n'
'# 3) shift (전일값)\n'
'df["prev_sales"] = df.groupby("category")["sales"].shift(1)\n'
'df["sales_diff"] = df["sales"] - df["prev_sales"]\n'
'print("=== 전일 대비 차이 ===")\n'
'print(df[["date", "category", "sales", "prev_sales", "sales_diff"]].head(10))\n'
'\n'
'# 4) pct_change\n'
'df["sales_pct"] = df.groupby("category")["sales"].pct_change()\n'
'print("\\n=== 변화율 ===")\n'
'print(df[["date", "category", "sales", "sales_pct"]].head(10))\n'
))

cells.append(md(
"""### 연습 문제 12
**t1_ratio_cumsum_mid.csv** 를 이용하여:
1. 날짜(date) 를 datetime 으로 변환하고, category + date 순으로 정렬하시오
2. 카테고리(category)별로 sales 의 **3일 이동평균(rolling mean)** 을 구하시오
3. 카테고리별 **누적 매출(cumsum)** 을 구하시오
4. 누적 매출이 **처음으로 1000을 초과** 하는 날짜를 카테고리별로 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_ratio_cumsum_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_ratio_cumsum_mid.csv")

# 1) 정렬
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values(['category', 'date']).reset_index(drop=True)

# 2) 3일 이동평균
df['ma3'] = df.groupby('category')['sales'].transform(
    lambda x: x.rolling(3, min_periods=1).mean()
)

# 3) 누적 매출
df['cum_sales'] = df.groupby('category')['sales'].cumsum()

# 4) 처음 1000 초과 날짜
over_1000 = df[df['cum_sales'] > 1000]
first_over = over_1000.groupby('category')['date'].first()
print(first_over)
```

**해설:** `rolling(3, min_periods=1)` 에서 `min_periods=1` 은 데이터가 3개 미만이어도 계산. 누적합 후 조건 필터 + `groupby().first()` 로 최초 날짜를 구함.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 13: 비율 계산
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-13"></a>
## Pattern 13: 비율 계산

| 패턴 | 설명 | 예시 |
|------|------|------|
| 비율 컬럼 | 두 컬럼 비율 | `df['ratio'] = df['A'] / df['B']` |
| 구성비 | 전체 대비 % | `df['pct'] = df['val'] / df['val'].sum() * 100` |
| 그룹 내 구성비 | 그룹 내 % | `df['val'] / df.groupby('grp')['val'].transform('sum')` |

**주의사항**
- 0으로 나누기 방지: `replace(0, np.nan)` 또는 `np.where`
- 소수점 처리: `round(n)` 잊지 말것
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_ratio_cumsum_mid.csv")\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) 반품률 계산\n'
'df["return_rate"] = df["returns"] / df["sales"]\n'
'print("=== 반품률 ===")\n'
'print(df[["date", "category", "sales", "returns", "return_rate"]].head(10))\n'
'print()\n'
'\n'
'# 2) 카테고리별 평균 반품률\n'
'cat_return = df.groupby("category")["return_rate"].mean()\n'
'print("=== 카테고리별 평균 반품률 ===")\n'
'print(cat_return.sort_values(ascending=False))\n'
'print("반품률 최고 카테고리:", cat_return.idxmax())\n'
'print()\n'
'\n'
'# 3) 구성비 계산\n'
'cat_sales = df.groupby("category")["sales"].sum()\n'
'cat_sales_pct = (cat_sales / cat_sales.sum() * 100).round(2)\n'
'print("=== 카테고리별 매출 구성비(%) ===")\n'
'print(cat_sales_pct)\n'
))

cells.append(md(
"""### 연습 문제 13
**t1_ratio_cumsum_mid.csv** 를 이용하여:
1. **반품률(return_rate)** = returns / sales 컬럼을 만드시오
2. **카테고리(category)별 평균 반품률** 을 구하시오
3. 평균 반품률이 **가장 높은 카테고리** 와 그 반품률(소수점 넷째자리 반올림)을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_ratio_cumsum_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_ratio_cumsum_mid.csv")

# 1) 반품률
df['return_rate'] = df['returns'] / df['sales']

# 2) 카테고리별 평균
cat_return = df.groupby('category')['return_rate'].mean()

# 3) 최고 카테고리
top_cat = cat_return.idxmax()
top_rate = round(cat_return.max(), 4)
print("최고 반품률 카테고리: {}, 반품률: {}".format(top_cat, top_rate))
```

**해설:** 비율 계산은 단순 나눗셈이지만, 시험에서는 이 비율을 groupby 로 집계하고 최대/최소를 구하는 복합 문제가 출제됨.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 14: 피벗 테이블
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-14"></a>
## Pattern 14: 피벗 테이블

| 파라미터 | 설명 | 예시 |
|----------|------|------|
| `values` | 집계할 값 | `'amount'` |
| `index` | 행 인덱스 | `'product'` |
| `columns` | 열 | `'month'` |
| `aggfunc` | 집계 함수 | `'sum'`, `'mean'`, `['sum','count']` |
| `fill_value` | NaN 대체값 | `0` |
| `margins` | 소계/합계 | `True` |

```python
pd.pivot_table(df, values='amount', index='product',
               columns='month', aggfunc='sum', fill_value=0)
```

**주의사항**
- `pivot_table` 은 중복 키 허용 (aggfunc 으로 집계)
- `pivot` 은 중복 키 에러 발생
- `margins=True` 추가 시 All 행/열 자동 생성
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_pivot_merge_hard.csv")\n'
'print("=== 데이터 확인 ===")\n'
'print(df.head())\n'
'print("행수:", len(df), ", 고유 제품:", df["product"].nunique())\n'
'print()\n'
'\n'
'# 날짜 변환 + 월 추출\n'
'df["order_date"] = pd.to_datetime(df["order_date"])\n'
'df["month"] = df["order_date"].dt.month\n'
'\n'
'# 1) 기본 피벗\n'
'pivot = pd.pivot_table(df, values="amount", index="product",\n'
'                       columns="month", aggfunc="sum", fill_value=0)\n'
'print("=== 제품 x 월 피벗 (매출 합) ===")\n'
'print(pivot)\n'
'print()\n'
'\n'
'# 2) margins 포함\n'
'pivot_m = pd.pivot_table(df, values="amount", index="product",\n'
'                         columns="month", aggfunc="sum",\n'
'                         fill_value=0, margins=True)\n'
'print("=== margins=True ===")\n'
'print(pivot_m)\n'
'print()\n'
'\n'
'# 3) 총매출 1위 제품\n'
'product_total = df.groupby("product")["amount"].sum()\n'
'print("총매출 1위:", product_total.idxmax(), "=", product_total.max())\n'
))

cells.append(md(
"""### 연습 문제 14
**t1_pivot_merge_hard.csv** 를 이용하여:
1. `order_date` 를 datetime 으로 변환하고 **월(month)** 을 추출하시오
2. **제품(product)** 을 행, **월(month)** 을 열로 하는 피벗 테이블을 만드시오 (values='amount', aggfunc='sum', fill_value=0)
3. 피벗 테이블에서 **총 매출(전체 월 합계)이 가장 높은 제품** 을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_pivot_merge_hard.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_pivot_merge_hard.csv")

# 1) 날짜 + 월
df['order_date'] = pd.to_datetime(df['order_date'])
df['month'] = df['order_date'].dt.month

# 2) 피벗 테이블
pivot = pd.pivot_table(df, values='amount', index='product',
                       columns='month', aggfunc='sum', fill_value=0)
print(pivot)

# 3) 총매출 1위 제품
pivot['total'] = pivot.sum(axis=1)
top_product = pivot['total'].idxmax()
print("총매출 1위 제품:", top_product)
```

**해설:** `pivot_table()` 에서 `fill_value=0` 은 데이터가 없는 셀을 0으로 채움. `sum(axis=1)` 로 행 방향 합계(각 제품의 총매출)를 구한 뒤 `idxmax()`.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 15: Melt & Stack/Unstack
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-15"></a>
## Pattern 15: Melt & Stack / Unstack

| 함수 | 설명 | 방향 |
|------|------|------|
| `pd.melt()` | wide -> long (열을 행으로) | 넓은 -> 긴 |
| `stack()` | 열 -> 행 (멀티인덱스) | 넓은 -> 긴 |
| `unstack()` | 행 -> 열 | 긴 -> 넓은 |

```python
# melt 기본 문법
pd.melt(df, id_vars=['id_col'], value_vars=['col1','col2'],
        var_name='variable', value_name='value')
```

**활용 장면**
- 여러 과목 점수 컬럼 -> 과목별 행으로 변환 후 집계
- 시계열 열(월별 컬럼) -> 하나의 열로 변환
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_quantile_standard_easy.csv")\n'
'print("=== 원본 (wide) ===")\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) melt: 과목 점수를 long format 으로\n'
'melted = pd.melt(df,\n'
'                 id_vars=["student_id", "class"],\n'
'                 value_vars=["math_score", "english_score", "science_score"],\n'
'                 var_name="subject",\n'
'                 value_name="score")\n'
'print("=== melt 결과 (long) ===")\n'
'print(melted.head(10))\n'
'print()\n'
'\n'
'# 2) 과목별 평균 점수\n'
'subject_avg = melted.groupby("subject")["score"].mean()\n'
'print("=== 과목별 평균 ===")\n'
'print(subject_avg)\n'
'print("최고 과목:", subject_avg.idxmax())\n'
'print()\n'
'\n'
'# 3) stack / unstack 예시\n'
'pivot_df = df.set_index("student_id")[["math_score", "english_score", "science_score"]]\n'
'stacked = pivot_df.head(3).stack()\n'
'print("=== stack 결과 ===")\n'
'print(stacked)\n'
'print()\n'
'\n'
'unstacked = stacked.unstack()\n'
'print("=== unstack 결과 (원복) ===")\n'
'print(unstacked)\n'
))

cells.append(md(
"""### 연습 문제 15
**t1_quantile_standard_easy.csv** 를 이용하여:
1. `pd.melt()` 로 math_score, english_score, science_score 를 long format 으로 변환하시오 (id_vars=['student_id', 'class'])
2. 변환 후 **과목(subject)별 평균 점수** 를 구하시오
3. 평균 점수가 **가장 높은 과목명** 을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_quantile_standard_easy.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_quantile_standard_easy.csv")

# 1) melt
melted = pd.melt(df,
                 id_vars=['student_id', 'class'],
                 value_vars=['math_score', 'english_score', 'science_score'],
                 var_name='subject', value_name='score')

# 2) 과목별 평균
subject_avg = melted.groupby('subject')['score'].mean()
print(subject_avg)

# 3) 최고 과목
print("최고 과목:", subject_avg.idxmax())
```

**해설:** `melt()` 는 wide -> long 변환의 핵심 함수. `id_vars` 는 유지할 열, `value_vars` 는 녹일 열. 변환 후 groupby 로 쉽게 집계 가능.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 16: 데이터 병합
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-16"></a>
## Pattern 16: 데이터 병합 (Merge & Concat)

| 함수 | 설명 | 예시 |
|------|------|------|
| `pd.merge()` | SQL JOIN | `pd.merge(df1, df2, on='key')` |
| `how` | 조인 방식 | `'inner'`, `'left'`, `'right'`, `'outer'` |
| `left_on/right_on` | 키 이름 다를 때 | `merge(df1, df2, left_on='a', right_on='b')` |
| `pd.concat()` | 행/열 방향 결합 | `pd.concat([df1, df2], axis=0)` |

**how 옵션**
- `inner` (기본): 양쪽 모두에 있는 키만
- `left`: 왼쪽 기준 (오른쪽 없으면 NaN)
- `right`: 오른쪽 기준
- `outer`: 양쪽 전체 (없으면 NaN)

**주의사항**
- 다중 키 병합: `on=['key1', 'key2']`
- 중복 키가 있으면 행이 **증가** 할 수 있음 (1:N 관계)
- `indicator=True` 로 매칭 결과 확인 가능
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'# 두 데이터 로드\n'
'orders = pd.read_csv("' + D + '/t1_pivot_merge_hard.csv")\n'
'customers = pd.read_csv("' + D + '/t1_pivot_merge_sub.csv")\n'
'\n'
'print("=== orders ===")\n'
'print(orders.head())\n'
'print("행수:", len(orders))\n'
'print()\n'
'print("=== customers ===")\n'
'print(customers.head())\n'
'print("행수:", len(customers))\n'
'print()\n'
'\n'
'# 1) inner join\n'
'inner = pd.merge(orders, customers, on="customer_id", how="inner")\n'
'print("=== inner join ===")\n'
'print(inner.head())\n'
'print("행수:", len(inner))\n'
'print()\n'
'\n'
'# 2) left join\n'
'left = pd.merge(orders, customers, on="customer_id", how="left")\n'
'print("=== left join ===")\n'
'print(left.head())\n'
'print("행수:", len(left))\n'
'print()\n'
'\n'
'# 3) indicator 로 매칭 확인\n'
'check = pd.merge(orders, customers, on="customer_id", how="outer", indicator=True)\n'
'print("=== 매칭 현황 ===")\n'
'print(check["_merge"].value_counts())\n'
'print()\n'
'\n'
'# 4) concat (행 방향)\n'
'df_top = orders.head(3)\n'
'df_bot = orders.tail(3)\n'
'combined = pd.concat([df_top, df_bot], axis=0, ignore_index=True)\n'
'print("=== concat 결과 ===")\n'
'print(combined)\n'
))

cells.append(md(
"""### 연습 문제 16
**t1_pivot_merge_hard.csv** 와 **t1_pivot_merge_sub.csv** 를 이용하여:
1. 두 데이터를 `customer_id` 기준으로 **left join** 하시오 (orders 기준)
2. 병합된 데이터에서 `membership_grade` 가 **'Gold'** 인 행만 필터링하시오
3. Gold 등급 고객의 **총 구매금액(amount 합)** 을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'orders = pd.read_csv("' + D + '/t1_pivot_merge_hard.csv")\n'
'customers = pd.read_csv("' + D + '/t1_pivot_merge_sub.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

orders = pd.read_csv("../data/synthetic/t1_pivot_merge_hard.csv")
customers = pd.read_csv("../data/synthetic/t1_pivot_merge_sub.csv")

# 1) left join
merged = pd.merge(orders, customers, on='customer_id', how='left')

# 2) Gold 필터
gold = merged[merged['membership_grade'] == 'Gold']

# 3) 총 구매금액
total = gold['amount'].sum()
print("Gold 등급 총 구매금액:", total)
```

**해설:** `merge(how='left')` 는 왼쪽(orders) 기준 병합. 매칭 안되는 고객은 NaN. 병합 후 조건 필터 + 집계는 시험 빈출 패턴.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 17: 중복 처리
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-17"></a>
## Pattern 17: 중복 처리

| 함수 | 설명 | 예시 |
|------|------|------|
| `duplicated()` | 중복 여부 | `df.duplicated(subset=['col1','col2'])` |
| `drop_duplicates()` | 중복 제거 | `df.drop_duplicates(subset=['col1'], keep='first')` |
| `value_counts()` | 빈도 수 | `df['col'].value_counts()` |

**keep 옵션**
- `'first'` (기본): 첫 번째 유지
- `'last'`: 마지막 유지
- `False`: 중복 모두 제거

**주의사항**
- `subset` 으로 특정 컬럼 기준 중복 판단 가능
- 중복 확인 후 특정 기준(최대값 등)으로 남기려면 `sort_values` + `drop_duplicates` 조합
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_pivot_merge_hard.csv")\n'
'print("=== 원본 행수:", len(df))\n'
'print()\n'
'\n'
'# 1) 중복 확인\n'
'dup_check = df.duplicated(subset=["customer_id", "product"])\n'
'print("중복 행수:", dup_check.sum())\n'
'print()\n'
'\n'
'# 2) 중복 데이터 확인\n'
'dups = df[df.duplicated(subset=["customer_id", "product"], keep=False)]\n'
'print("=== 중복 데이터 (전체) ===")\n'
'print(dups.sort_values(["customer_id", "product"]).head(10))\n'
'print()\n'
'\n'
'# 3) 단순 중복 제거 (첫번째 유지)\n'
'df_dedup = df.drop_duplicates(subset=["customer_id", "product"], keep="first")\n'
'print("중복 제거 후 행수:", len(df_dedup))\n'
'print()\n'
'\n'
'# 4) 최대 amount 만 유지 (정렬 후 첫번째 유지)\n'
'df_sorted = df.sort_values("amount", ascending=False)\n'
'df_max = df_sorted.drop_duplicates(subset=["customer_id", "product"], keep="first")\n'
'print("최대 amount 기준 중복 제거 후 행수:", len(df_max))\n'
'\n'
'# 5) value_counts\n'
'print("\\n=== 고객별 주문 건수 Top 5 ===")\n'
'print(df["customer_id"].value_counts().head())\n'
))

cells.append(md(
"""### 연습 문제 17
**t1_pivot_merge_hard.csv** 를 이용하여:
1. `customer_id` + `product` 조합의 **중복 건수** 를 확인하시오
2. 중복이 있을 경우, **amount 가 가장 큰 행만 유지** 하시오
3. 중복 제거 후 **전체 행수** 를 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_pivot_merge_hard.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_pivot_merge_hard.csv")

# 1) 중복 건수
dup_count = df.duplicated(subset=['customer_id', 'product']).sum()
print("중복 건수:", dup_count)

# 2) amount 최대 행만 유지
df = df.sort_values('amount', ascending=False)
df = df.drop_duplicates(subset=['customer_id', 'product'], keep='first')

# 3) 결과
print("중복 제거 후 행수:", len(df))
```

**해설:** `sort_values(ascending=False)` 로 amount 내림차순 정렬 후 `drop_duplicates(keep='first')` 하면 자연스럽게 최대값이 남음. 매우 실용적인 패턴.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 18: 인덱싱 심화
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-18"></a>
## Pattern 18: 인덱싱 심화 (loc, iloc)

| 함수 | 설명 | 예시 |
|------|------|------|
| `loc[행, 열]` | 라벨 기반 | `df.loc[0:5, 'col1':'col3']` |
| `iloc[행, 열]` | 정수 위치 기반 | `df.iloc[0:5, 0:3]` |
| `loc[조건, 열]` | 조건부 선택 | `df.loc[df['age']>30, 'name']` |
| `set_index()` | 인덱스 설정 | `df.set_index('id')` |
| `reset_index()` | 인덱스 리셋 | `df.reset_index()` |

**loc 으로 조건부 값 변경** (시험 빈출!)
```python
df.loc[df['age'] > 60, 'grade'] = 'Senior'
```

**주의사항**
- `loc` 은 라벨 기반이므로 슬라이싱 시 **끝 포함**
- `iloc` 은 정수 기반이므로 슬라이싱 시 **끝 미포함** (파이썬 기본)
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'df = df.dropna().reset_index(drop=True)\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) loc - 조건부 선택\n'
'print("=== loc 조건부 선택 ===")\n'
'result = df.loc[df["age"] >= 50, ["customer_id", "age", "purchase_amt"]]\n'
'print(result.head())\n'
'print()\n'
'\n'
'# 2) iloc - 위치 기반\n'
'print("=== iloc 위치 기반 ===")\n'
'print(df.iloc[0:3, 0:4])\n'
'print()\n'
'\n'
'# 3) loc 으로 값 변경\n'
'df_copy = df.copy()\n'
'df_copy.loc[df_copy["age"] >= 50, "grade"] = "VIP"\n'
'print("=== 조건부 값 변경 후 ===")\n'
'print(df_copy[df_copy["grade"] == "VIP"][["customer_id", "age", "grade"]].head())\n'
'print()\n'
'\n'
'# 4) set_index / reset_index\n'
'df_indexed = df.set_index("customer_id")\n'
'print("=== set_index 후 ===")\n'
'print(df_indexed.head())\n'
'print()\n'
'\n'
'df_reset = df_indexed.reset_index()\n'
'print("=== reset_index 후 ===")\n'
'print(df_reset.head())\n'
))

cells.append(md(
"""### 연습 문제 18
**t1_missing_groupby_easy.csv** 를 이용하여:
1. 결측치를 제거하고 인덱스를 리셋하시오
2. `age` 가 **60 이상** 인 행의 `grade` 를 **'VIP'** 로 변경하시오 (loc 사용)
3. `grade` 가 'VIP' 인 고객의 **평균 구매금액** 을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_missing_groupby_easy.csv")

# 1) 결측 제거 + 인덱스 리셋
df = df.dropna().reset_index(drop=True)

# 2) 조건부 값 변경
df.loc[df['age'] >= 60, 'grade'] = 'VIP'

# 3) VIP 평균 구매금액
vip_mean = df[df['grade'] == 'VIP']['purchase_amt'].mean()
print("VIP 평균 구매금액:", round(vip_mean, 2))
```

**해설:** `df.loc[조건, 컬럼] = 값` 은 조건부 값 변경의 정석. `SettingWithCopyWarning` 을 피하려면 반드시 `loc` 사용.
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 19: 인코딩
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-19"></a>
## Pattern 19: 인코딩 (범주형 변환)

| 함수 | 설명 | 예시 |
|------|------|------|
| `map(dict)` | 딕셔너리 매핑 | `df['col'].map({'M':1, 'F':0})` |
| `replace(dict)` | 값 치환 | `df['col'].replace({'old':'new'})` |
| `pd.get_dummies()` | 원핫 인코딩 | `pd.get_dummies(df, columns=['col'])` |
| `pd.factorize()` | 정수 인코딩 | `df['col'].factorize()` |
| `astype('category')` | 카테고리 타입 변환 | `df['col'].astype('category')` |

**주의사항**
- `get_dummies()` 의 `drop_first=True` 로 다중공선성 방지
- `map()` 은 매칭 안되면 NaN, `replace()` 는 원래값 유지
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'df = df.dropna().reset_index(drop=True)\n'
'print(df.head())\n'
'print()\n'
'\n'
'# 1) map - 이진 인코딩\n'
'df["gender_code"] = df["gender"].map({"M": 1, "F": 0})\n'
'print("=== gender 인코딩 ===")\n'
'print(df[["gender", "gender_code"]].head())\n'
'print()\n'
'\n'
'# 2) replace\n'
'df["grade_num"] = df["grade"].replace({"Bronze": 1, "Silver": 2, "Gold": 3})\n'
'print("=== grade 인코딩 ===")\n'
'print(df[["grade", "grade_num"]].head(10))\n'
'print()\n'
'\n'
'# 3) get_dummies (원핫 인코딩)\n'
'df_onehot = pd.get_dummies(df[["customer_id", "region"]], columns=["region"])\n'
'print("=== region 원핫 인코딩 ===")\n'
'print(df_onehot.head())\n'
'print()\n'
'\n'
'# 4) get_dummies - drop_first\n'
'df_onehot2 = pd.get_dummies(df[["customer_id", "region"]], columns=["region"], drop_first=True)\n'
'print("=== drop_first=True ===")\n'
'print(df_onehot2.head())\n'
'\n'
'# 5) factorize\n'
'codes, uniques = pd.factorize(df["region"])\n'
'df["region_code"] = codes\n'
'print("\\n=== factorize ===")\n'
'print("uniques:", uniques.tolist())\n'
'print(df[["region", "region_code"]].drop_duplicates())\n'
))

cells.append(md(
"""### 연습 문제 19
**t1_missing_groupby_easy.csv** 를 이용하여:
1. 결측치를 제거하시오
2. `gender` 를 **M=1, F=0** 으로 변환하시오 (map 사용)
3. `region` 을 **원핫 인코딩** 하시오 (get_dummies, drop_first=True)
4. 인코딩된 데이터프레임의 **컬럼 목록** 을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_missing_groupby_easy.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_missing_groupby_easy.csv")

# 1) 결측 제거
df = df.dropna().reset_index(drop=True)

# 2) gender 인코딩
df['gender'] = df['gender'].map({'M': 1, 'F': 0})

# 3) region 원핫 인코딩
df = pd.get_dummies(df, columns=['region'], drop_first=True)

# 4) 컬럼 목록
print(df.columns.tolist())
```

**해설:** `map()` 은 이진 변환에, `get_dummies()` 는 다범주 원핫 인코딩에 사용. `drop_first=True` 는 기준 범주를 제거하여 다중공선성 방지 (회귀분석 시 필수).
</details>
"""))

# ────────────────────────────────────────────────────────────────
# Pattern 20: 복합 실전 문제
# ────────────────────────────────────────────────────────────────
cells.append(md(
"""<a id="pattern-20"></a>
## Pattern 20: 복합 실전 문제

실제 시험에서는 2~3개 패턴이 조합되어 출제됩니다.
아래 3개의 실전 문제로 종합 연습합니다.

---

### 실전 문제 A: Merge + Groupby + 이상치
**t1_pivot_merge_hard.csv** 와 **t1_pivot_merge_sub.csv** 를 이용하여:
1. 두 데이터를 `customer_id` 기준으로 **left join** 하시오
2. `amount` 에 대해 **IQR 방법** 으로 이상치를 제거하시오
3. 이상치 제거 후, **지역(region)별 + 멤버십등급(membership_grade)별** 평균 구매금액을 구하시오
4. 평균 구매금액이 가장 높은 **(지역, 등급)** 조합을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'orders = pd.read_csv("' + D + '/t1_pivot_merge_hard.csv")\n'
'customers = pd.read_csv("' + D + '/t1_pivot_merge_sub.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

orders = pd.read_csv("../data/synthetic/t1_pivot_merge_hard.csv")
customers = pd.read_csv("../data/synthetic/t1_pivot_merge_sub.csv")

# 1) left join
df = pd.merge(orders, customers, on='customer_id', how='left')

# 2) IQR 이상치 제거
Q1 = df['amount'].quantile(0.25)
Q3 = df['amount'].quantile(0.75)
IQR = Q3 - Q1
df = df[(df['amount'] >= Q1 - 1.5*IQR) & (df['amount'] <= Q3 + 1.5*IQR)]

# 3) 지역 + 등급별 평균
result = df.groupby(['region', 'membership_grade'])['amount'].mean()

# 4) 최고 조합
print(result)
print()
print("최고 조합:", result.idxmax(), "평균:", round(result.max(), 2))
```

**해설:** merge -> 이상치 제거 -> groupby 집계의 3단계 파이프라인. 시험에서 자주 보이는 복합 패턴. `idxmax()` 로 멀티인덱스 튜플을 바로 얻을 수 있음.
</details>
"""))

cells.append(md(
"""---
### 실전 문제 B: Groupby + Rank + Filter
**t1_outlier_filter_mid.csv** 를 이용하여:
1. 부서(department)별 **평균 급여** 를 구하시오
2. 평균 급여 기준으로 **부서 순위** 를 매기시오 (내림차순, 1등이 최고 급여)
3. 순위가 **상위 3개** 인 부서의 직원들만 필터링하시오
4. 필터링된 직원들의 **평균 성과점수(performance_score)** 를 소수점 둘째자리로 반올림하여 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_outlier_filter_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_outlier_filter_mid.csv")

# 1) 부서별 평균 급여
dept_avg = df.groupby('department')['salary'].mean()

# 2) 순위
dept_avg_rank = dept_avg.rank(ascending=False, method='min')

# 3) 상위 3개 부서
top3_depts = dept_avg_rank[dept_avg_rank <= 3].index.tolist()
print("상위 3개 부서:", top3_depts)

# 4) 해당 부서 직원 필터 후 평균 성과점수
filtered = df[df['department'].isin(top3_depts)]
result = round(filtered['performance_score'].mean(), 2)
print("평균 성과점수:", result)
```

**해설:** groupby 집계 -> rank -> isin 필터의 조합. 부서 단위 집계 후 다시 원본으로 돌아가 필터링하는 패턴은 시험에서 빈출.
</details>
"""))

cells.append(md(
"""---
### 실전 문제 C: 날짜 + Rolling + Cumsum
**t1_ratio_cumsum_mid.csv** 를 이용하여:
1. `date` 를 datetime 으로 변환하고 날짜순 정렬하시오
2. 카테고리별 **sales 의 7일 이동평균** 을 구하여 `ma7` 컬럼을 만드시오
3. 카테고리별 **sales 누적합** 을 구하여 `cum_sales` 컬럼을 만드시오
4. 전체 데이터에서 `ma7` 이 가장 높은 행의 **(date, category, ma7)** 을 출력하시오
"""))

cells.append(code(
'import pandas as pd\n'
'import numpy as np\n'
'\n'
'df = pd.read_csv("' + D + '/t1_ratio_cumsum_mid.csv")\n'
'\n'
'# YOUR CODE HERE\n'
))

cells.append(md(
"""<details><summary>정답 보기</summary>

```python
import pandas as pd
import numpy as np

df = pd.read_csv("../data/synthetic/t1_ratio_cumsum_mid.csv")

# 1) 날짜 변환 + 정렬
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values(['category', 'date']).reset_index(drop=True)

# 2) 7일 이동평균
df['ma7'] = df.groupby('category')['sales'].transform(
    lambda x: x.rolling(7, min_periods=1).mean()
)

# 3) 누적합
df['cum_sales'] = df.groupby('category')['sales'].cumsum()

# 4) ma7 최대 행
idx = df['ma7'].idxmax()
row = df.loc[idx]
print("date: {}, category: {}, ma7: {}".format(row['date'], row['category'], round(row['ma7'], 2)))
```

**해설:** 날짜 변환 -> 정렬 -> groupby + transform(rolling) -> cumsum 의 4단계 파이프라인. `rolling(7, min_periods=1)` 으로 데이터 부족 시에도 계산 가능. `idxmax()` 로 최대값 행 인덱스를 얻음.
</details>
"""))

# ================================================================
# FINAL: 마무리 정리
# ================================================================
cells.append(md(
"""---
# 마무리: 시험 핵심 체크리스트

## 가장 자주 출제되는 패턴 (우선 순위)
1. **결측치 처리 + Groupby 집계** (거의 매회 출제)
2. **조건 필터링 + 집계 + 정렬** (거의 매회 출제)
3. **IQR 이상치 제거** (2회 중 1회)
4. **피벗 테이블** (2회 중 1회)
5. **Merge (병합) + 집계** (2~3회 중 1회)
6. **분위수 / 표준화** (2~3회 중 1회)

## 시험 꿀팁
- 결과 출력 시 **print()** 필수 (변수명만 적으면 채점 안됨)
- 소수점 처리: **round(값, n)** 문제에서 요구하는 자리수 확인
- `idxmax()` / `idxmin()` 으로 최대/최소 인덱스 추출
- `nlargest(n, col)` / `nsmallest(n, col)` 으로 상위/하위 추출
- 시험에서 `import` 는 보통 제공되지만, 직접 쓸 줄도 알아야 함
- **시간 관리**: 3문제 x 8분 + 검토 1분 = 25분

## 자주 실수하는 포인트
- 복합 조건 필터 시 **괄호 누락**: `(조건1) & (조건2)`
- `sort_values` 에서 **ascending 방향** 확인
- `groupby` 후 **reset_index()** 누락
- 문자열 메서드에서 **na=False** 누락
- 0 나누기 에러 방지 안함
"""))

# ================================================================
# BUILD & SAVE
# ================================================================
nb = notebook(cells)
script_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.dirname(script_dir)
out_path = os.path.join(project_dir, "notebooks", "T1-데이터전처리.ipynb")

save(out_path, nb)
print("[OK] Notebook saved: {}".format(out_path))
print("     Total cells: {}".format(len(cells)))
