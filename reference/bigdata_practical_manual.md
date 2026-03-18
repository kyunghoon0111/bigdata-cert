# 빅데이터분석기사 실기 레퍼런스 매뉴얼

---

# 학습 노트북 안내

| 파일 | 내용 | 셀 수 | 연습문제 |
|------|------|-------|---------|
| `T1-데이터전처리.ipynb` | 20개 패턴 학습 + 즉시 연습 + 정답 토글 | 109 | 23문제 |
| `T2-분류모델링.ipynb` | 분류 SOP 9단계 + 실전 연습 | 36 | 4문제 |
| `T2-회귀모델링.ipynb` | 회귀 SOP 9단계 + 실전 연습 | 36 | 4문제 |
| `T3-통계검정.ipynb` | 12개 검정 학습 + 통합 연습 | 125 | 18문제 |

> 각 노트북은 **학습 → 예제 → 연습 → 정답(접기)** 올인원 구조.
> 모든 코드셀은 독립 실행 가능 (import + 데이터 로드 포함).

---

# Part 1. 시험 개요 & 시간배분

## 1-1. 유형별 문항 수 · 배점 · 시간

| 유형 | 문항 수 | 배점 | 권장 시간 | 난이도 |
|------|---------|------|-----------|--------|
| **1유형** (데이터 조작) | 3문항 | 각 10점 (30점) | 25분 | ★★☆ |
| **2유형** (모델링) | 1문항 | 40점 | 40분 | ★★★ |
| **3유형** (통계 가설검정) | 2문항 | 각 15점 (30점) | 25분 | ★☆☆ |
| **합계** | 6문항 | 100점 | 90분 | — |

## 1-2. 풀이 우선순위

```
추천 풀이 순서:  3유형 → 2유형 → 1유형

이유:
  3유형 — 코드 패턴이 고정적. 외운 대로 치면 끝. (15분 컷 가능)
  2유형 — 배점 최대(40점). SOP대로 차분히 진행.
  1유형 — 조건을 꼼꼼히 읽어야 해서 시간 여유가 있을 때 유리.
```

> **시간 부족 시 전략:** 2유형에서 전처리 80%만 해도 기본 점수는 나온다.
> 완벽한 전처리보다 **제출 파일 존재**가 중요하다.

## 1-3. 시험장 환경 제약

| 항목 | 상태 |
|------|------|
| 인터넷 검색 | **불가** |
| 자동완성 (IDE) | **제한적** (기본 Jupyter만 제공) |
| 외부 라이브러리 | pandas, numpy, sklearn, scipy, statsmodels만 확실 |
| 파일 업로드 | 불가 — 제공된 데이터만 사용 |
| 시험용 PC | 코드 에디터 없이 Jupyter Notebook |

> **핵심:** 함수 이름·파라미터를 **손에 익혀야** 한다. 자동완성에 의존하지 마라.

---

# Part 2. 상황별 코드 치트시트

## 2-1. 데이터 로드 & 확인

| 상황 | 코드 |
|------|------|
| CSV 로드 | `df = pd.read_csv('파일.csv')` |
| shape 확인 | `df.shape` |
| 타입 확인 | `df.dtypes` 또는 `df.info()` |
| 기초통계 | `df.describe()` (수치형), `df.describe(include='object')` (범주형) |
| 결측치 확인 | `df.isnull().sum()` |
| 고유값 확인 | `df['col'].nunique()`, `df['col'].value_counts()` |
| 상위 N행 | `df.head(N)` |

## 2-2. 인덱싱 — loc vs iloc

| 상황 | 사용 | 코드 |
|------|------|------|
| **라벨**(이름) 기반 | `loc` | `df.loc[0:5, 'col_a':'col_c']` — 끝 포함 |
| **정수**(위치) 기반 | `iloc` | `df.iloc[0:5, 0:3]` — 끝 미포함 |
| 조건 필터링 | `loc` | `df.loc[df['age'] > 30, 'name']` |
| 단일 셀 접근 | 둘 다 | `df.loc[idx, 'col']` 또는 `df.iloc[row, col]` |

> **실수 포인트:** `loc`는 양 끝 포함, `iloc`는 끝 미포함. 슬라이싱 범위가 다르다.

## 2-3. 결측치 처리

| 상황 | 코드 |
|------|------|
| 특정 컬럼 기준 행 제거 | `df.dropna(subset=['col'])` |
| 전체 결측 행 제거 | `df.dropna()` |
| 중앙값으로 대체 | `df['col'].fillna(df['col'].median())` |
| 평균으로 대체 | `df['col'].fillna(df['col'].mean())` |
| 최빈값으로 대체 | `df['col'].fillna(df['col'].mode()[0])` |
| 결측 비율 확인 | `df.isnull().mean()` |

> **실수 포인트:**
> - `dropna()`만 쓰면 모든 컬럼 기준으로 제거됨 → `subset` 지정 필수
> - `fillna()` vs `dropna()` — 문제 조건을 정확히 읽어라
> - 제거 전후 행 수 변화를 반드시 확인

## 2-4. 이상치 처리

| 상황 | 코드 |
|------|------|
| IQR 기반 이상치 제거 | 아래 참고 |
| 평균 ± N표준편차 기반 | `df[abs(df['col'] - mean) <= N * std]` |
| 특정 조건 제거 | `df = df[df['col'] >= 0]` |

```python
# IQR 이상치 제거 — 완전한 코드
Q1 = df['col'].quantile(0.25)
Q3 = df['col'].quantile(0.75)
IQR = Q3 - Q1
lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
df = df[(df['col'] >= lower) & (df['col'] <= upper)]
```

> **실수 포인트:**
> - IQR 기준인지, 문제에서 명시한 조건인지 구분
> - `.copy()` 사용하여 원본 보호
> - 음수값도 이상치에 해당할 수 있음

## 2-5. 타입 변환 & 문자열 처리

| 상황 | 코드 |
|------|------|
| 콤마 포함 숫자 변환 | `df['col'] = df['col'].str.replace(',', '').astype(float)` |
| 접미사 제거 (단위 등) | `df['col'] = df['col'].str.extract(r'([\d.]+)').astype(float)` |
| 문자열 앞뒤 공백 제거 | `df['col'] = df['col'].str.strip()` |
| object → float 변환 | `df['col'] = pd.to_numeric(df['col'], errors='coerce')` |
| 날짜 변환 | `df['date'] = pd.to_datetime(df['date'])` |
| 월 추출 | `df['month'] = df['date'].dt.month` |
| 분기 추출 | `df['quarter'] = df['date'].dt.quarter` |
| 요일 추출 | `df['dayofweek'] = df['date'].dt.dayofweek` (월=0~일=6) |

> **실수 포인트:**
> - `str.replace`는 원본을 바꾸지 않으므로 **재할당 필수**
> - `pd.to_numeric(errors='coerce')` — 변환 불가한 값은 NaN 처리
> - 날짜 포맷 혼재 시 `pd.to_datetime(format='mixed')` 사용

## 2-6. 범주형 인코딩

| 상황 | 코드 |
|------|------|
| 원-핫 인코딩 | `pd.get_dummies(df, columns=['col'])` |
| 라벨 인코딩 | `from sklearn.preprocessing import LabelEncoder` |
| 구간화 (등간격) | `pd.cut(df['col'], bins=[0,30,60,100], labels=['L','M','H'])` |
| 구간화 (등빈도) | `pd.qcut(df['col'], q=3, labels=['L','M','H'])` |
| train/test 컬럼 정렬 | `X_train, X_test = X_train.align(X_test, join='left', axis=1, fill_value=0)` |

> **실수 포인트:**
> - `pd.cut` (등간격) vs `pd.qcut` (등빈도) 혼동
> - `get_dummies` 후 train/test 컬럼 불일치 → `align()` 필수

## 2-7. 집계 & 정렬

| 상황 | 코드 |
|------|------|
| 그룹별 평균 | `df.groupby('grp')['val'].mean()` |
| 그룹별 복수 집계 | `df.groupby('grp')['val'].agg(['mean','sum','count'])` |
| 내림차순 정렬 | `result.sort_values(ascending=False)` |
| 1위 추출 | `result.sort_values(ascending=False).iloc[0]` |
| 상위 N개 | `df.nlargest(N, 'col')` |
| 하위 N개 | `df.nsmallest(N, 'col')` |
| 그룹별 상위 N개 | `df.groupby('grp').apply(lambda x: x.nlargest(N, 'col'))` |

> **실수 포인트:**
> - `ascending=False` (내림차순) vs `True` (오름차순) 혼동
> - `nlargest` ≠ `sort_values().head()` → 동점 처리 방식이 다를 수 있음

## 2-8. 조건 필터링

| 상황 | 코드 |
|------|------|
| 단일 조건 | `df[df['col'] > 10]` |
| AND 조건 | `df[(df['A'] >= 10) & (df['B'] == 'X')]` |
| OR 조건 | `df[(df['A'] >= 10) | (df['B'] == 'X')]` |
| NOT 조건 | `df[~(df['col'] == 'X')]` |
| 포함 여부 | `df[df['col'].isin(['A', 'B'])]` |

> **실수 포인트:** 조건 여러 개 결합 시 각 조건을 `( )` 괄호로 감싸야 함

## 2-9. 파생변수

| 상황 | 코드 |
|------|------|
| 산술 파생변수 | `df['profit'] = df['revenue'] - df['cost']` |
| 조건 파생변수 | `df['flag'] = np.where(df['val'] > th, 1, 0)` |
| 구간화 파생변수 | `df['grade'] = pd.cut(df['score'], bins=..., labels=...)` |

> **실수 포인트:** 0으로 나누기 가능성 확인

## 2-10. 병합

| 상황 | 사용 | 코드 |
|------|------|------|
| 키 기반 병합 | `merge` | `pd.merge(df1, df2, on='key', how='inner')` |
| 행 방향 연결 | `concat` | `pd.concat([df1, df2], axis=0, ignore_index=True)` |
| 열 방향 연결 | `concat` | `pd.concat([df1, df2], axis=1)` |

**merge의 how 옵션:**

| how | 설명 |
|-----|------|
| `inner` | 양쪽 모두 있는 키만 |
| `left` | 왼쪽 기준 (오른쪽에 없으면 NaN) |
| `outer` | 양쪽 합집합 (없는 쪽 NaN) |

> **실수 포인트:**
> - 키 컬럼 타입이 양쪽에서 일치해야 함 (int vs str 불일치 주의)
> - 병합 후 행 수가 예상과 다르면 중복 키 확인

## 2-11. apply vs map vs applymap

| 메서드 | 대상 | 용도 |
|--------|------|------|
| `apply` | Series / DataFrame | 행·열 단위 함수 적용 |
| `map` | Series 전용 | 값 단위 매핑 (dict 또는 함수) |
| `applymap` | DataFrame 전용 | 셀 단위 함수 적용 (deprecated → `map` 권장) |

```python
# apply — 행 단위 사용 예
df['sum'] = df.apply(lambda row: row['a'] + row['b'], axis=1)

# map — 값 매핑 예
df['grade_num'] = df['grade'].map({'A': 3, 'B': 2, 'C': 1})
```

## 2-12. 스케일링

| 상황 | 코드 |
|------|------|
| StandardScaler (평균0, 표준편차1) | `from sklearn.preprocessing import StandardScaler` |
| MinMaxScaler (0~1) | `from sklearn.preprocessing import MinMaxScaler` |

```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)   # train: fit + transform
X_test_scaled  = scaler.transform(X_test)         # test:  transform만!
```

> **실수 포인트:** test에 `fit_transform` 쓰면 데이터 누수 발생!

## 2-13. 사분위수 · 표준화 · 정규화 (직접 계산)

**언제 쓰는가:** 1유형에서 "Q1, IQR을 구하시오", "z-score", "min-max 정규화" 직접 계산 요구 시

```python
# 사분위수 · IQR
Q1 = df['col'].quantile(0.25)
Q3 = df['col'].quantile(0.75)
IQR = Q3 - Q1

# 표준화 (z-score) — 직접 계산
z = (df['col'] - df['col'].mean()) / df['col'].std()

# 정규화 (min-max) — 직접 계산
norm = (df['col'] - df['col'].min()) / (df['col'].max() - df['col'].min())
```

> **실수 포인트:**
> - `quantile(0.25)` — 0~1 범위 소수 입력 (25가 아님)
> - `std()` 기본값은 `ddof=1` (표본 표준편차). 모표준편차가 필요하면 `std(ddof=0)`
> - min-max에서 max = min이면 0으로 나누기 에러 발생
> - 표준화 결과: 범위 제한 없음 / 정규화 결과: 반드시 0~1

## 2-14. 누적합 · 피벗테이블

**언제 쓰는가:** "누적 매출", "~별 × ~별 집계표"

```python
# 누적합
df['cumsum'] = df['val'].cumsum()                     # 단순 누적합
df['cum'] = df.groupby('grp')['val'].cumsum()         # 그룹별 누적합

# 피벗테이블
pivot = pd.pivot_table(df, values='val', index='행', columns='열', aggfunc='sum')
```

> **실수 포인트:**
> - `cumsum()` 전에 날짜/순서 **정렬 필수**
> - `pivot_table`의 `aggfunc` 기본값은 `'mean'` — 합계면 `'sum'` 명시
> - `pd.pivot_table` (집계 가능) vs `df.pivot` (중복 불가) 혼동

## 2-15. statsmodels 회귀분석 (OLS · Logit)

**언제 쓰는가:** 3유형에서 "회귀분석", "회귀계수", "오즈비" 키워드

```python
import statsmodels.api as sm

# === OLS (다중회귀) — 종속변수가 연속형 ===
X = sm.add_constant(df[['x1', 'x2', 'x3']])    # 상수항 추가 필수!
model = sm.OLS(df['y'], X).fit()
print(model.summary())

# 회귀계수·p-value 추출
print(model.params)      # 회귀계수
print(model.pvalues)     # P>|t|
print(model.rsquared)    # R²

# === Logit (로지스틱) — 종속변수가 이진형(0/1) ===
X = sm.add_constant(df[['x1', 'x2']])
model = sm.Logit(df['y'], X).fit(disp=0)
print(model.summary())

# 오즈비 계산
import numpy as np
odds_ratio = np.exp(model.params)     # exp(회귀계수)
print(model.pvalues)                  # P>|z|
```

> **실수 포인트:**
> - `sm.add_constant` 빼먹으면 절편 없는 모델 → R² 비정상
> - OLS는 `P>|t|`, Logit은 `P>|z|` — 둘 다 p-value 역할
> - Logit coef는 로그 오즈 → 반드시 `np.exp(coef)`로 오즈비 변환
> - 3유형에서는 반드시 statsmodels 사용 (sklearn은 p-value 미제공)

## 2-16. 오분류표 (Confusion Matrix)

**언제 쓰는가:** 3유형 Logit 결과 해석, 2유형 분류 모델 평가

```python
from sklearn.metrics import confusion_matrix

pred_class = (model.predict(X) >= 0.5).astype(int)    # 확률 → 0/1
cm = confusion_matrix(y, pred_class)

tn, fp, fn, tp = cm.ravel()
accuracy    = (tp + tn) / (tp + tn + fp + fn)
sensitivity = tp / (tp + fn)    # 민감도 = 재현율 (Recall)
specificity = tn / (tn + fp)    # 특이도
```

> **실수 포인트:** `confusion_matrix`의 **행 = 실제값**, **열 = 예측값** (sklearn 기준)

## 2-17. 상관분석

**언제 쓰는가:** "두 변수의 상관관계", "상관계수를 구하시오"

```python
from scipy.stats import pearsonr, spearmanr

# 피어슨 (정규분포 가정)
r, p_value = pearsonr(df['x'], df['y'])

# 스피어만 (비모수, 순위 기반)
r, p_value = spearmanr(df['x'], df['y'])
```

| |r| 범위 | 해석 |
|-----------|------|
| 0.7 이상 | 강한 상관 |
| 0.4 ~ 0.7 | 중간 상관 |
| 0.4 미만 | 약한 상관 |

> **실수 포인트:**
> - 상관 ≠ 인과
> - 정규분포 가정 충족 → `pearsonr`, 비정규 → `spearmanr`
> - `pearsonr` 반환: `(r, p_value)` 2개

## 2-18. 정규성 · 등분산 검정

**언제 쓰는가:** "정규성을 확인한 후 적절한 검정을 수행하시오"

```python
from scipy import stats

# 정규성 검정 (Shapiro-Wilk)
stat, p = stats.shapiro(data)
# H0: 정규분포를 따른다 → p > 0.05 → 정규, p < 0.05 → 비정규

# 등분산 검정 (Levene)
stat, p = stats.levene(group_a, group_b)
# H0: 분산이 같다 → p > 0.05 → 등분산, p < 0.05 → 이분산 → equal_var=False

# 등분산 결과를 t-test에 반영
t, p = stats.ttest_ind(a, b, equal_var=True)     # 등분산
t, p = stats.ttest_ind(a, b, equal_var=False)    # 이분산 (Welch)
```

> **실수 포인트:**
> - 정규성 H0 = "정규분포를 따른다" → p > 0.05이면 정규! (방향 주의)
> - shapiro는 **그룹별로 각각** 수행 (전체 데이터에 하면 의미 없음)
> - 비정규이면 levene 불필요 → 바로 비모수로 전환

## 2-19. 비모수 검정

**언제 쓰는가:** 정규성 불만족 시 t-test/ANOVA 대신 사용

```python
from scipy import stats

# 독립 두 그룹 (ttest_ind 대체)
u_stat, p = stats.mannwhitneyu(a, b, alternative='two-sided')

# 대응 전후 비교 (ttest_rel 대체)
w_stat, p = stats.wilcoxon(before, after)

# 세 그룹 이상 (f_oneway 대체)
h_stat, p = stats.kruskal(a, b, c)

# 단일표본 t-test (기준값과 비교)
t_stat, p = stats.ttest_1samp(data, popmean=50)
```

> **실수 포인트:**
> - 비모수는 "분포 차이"를 검정 — "평균 차이"가 아님
> - `mannwhitneyu`에 `alternative='two-sided'` 명시 권장
> - `wilcoxon`은 대응(전후), `mannwhitneyu`는 독립(두 그룹) — 혼동 금지
> - 세 그룹에 `mannwhitneyu` 사용 금지 → `kruskal` 사용

## 2-20. 분류 평가지표 5종

**언제 쓰는가:** 2유형 분류 모델 성능 평가

```python
from sklearn.metrics import (
    roc_auc_score, accuracy_score, f1_score,
    precision_score, recall_score
)

pred_proba = model.predict_proba(X_test)[:, 1]    # 확률값
pred       = model.predict(X_test)                 # 0/1 클래스

auc  = roc_auc_score(y_test, pred_proba)    # ← predict_proba 사용!
acc  = accuracy_score(y_test, pred)          # ← predict 사용!
f1   = f1_score(y_test, pred)
prec = precision_score(y_test, pred)
rec  = recall_score(y_test, pred)
```

| 지표 | 입력 | 핵심 |
|------|------|------|
| **ROC AUC** | `predict_proba[:, 1]` | 이진분류 기본 지표 |
| **Accuracy** | `predict` | 균형 데이터에서만 의미 |
| **F1** | `predict` | 불균형 데이터 → `average='binary'` (기본) |
| **Precision** | `predict` | TP / (TP + FP) — "예측 1 중 맞춘 비율" |
| **Recall** | `predict` | TP / (TP + FN) — "실제 1 중 맞춘 비율" |

> **실수 포인트:** `roc_auc_score`에 `predict` (0/1)를 넣으면 AUC가 비정상적으로 낮음

## 2-21. 회귀 평가지표 4종

**언제 쓰는가:** 2유형 회귀 모델 성능 평가

```python
from sklearn.metrics import (
    root_mean_squared_error, mean_absolute_error,
    mean_squared_error, r2_score
)

pred = model.predict(X_test)    # ← predict 사용! (predict_proba 아님)

rmse = root_mean_squared_error(y_test, pred)    # RMSE (기본 지표)
mae  = mean_absolute_error(y_test, pred)        # MAE
mse  = mean_squared_error(y_test, pred)         # MSE
r2   = r2_score(y_test, pred)                   # R²

# MAPE (직접 계산, y에 0이 없을 때만)
mape = np.mean(np.abs((y_test - pred) / y_test)) * 100
```

| 지표 | 함수 | 주의점 |
|------|------|--------|
| **RMSE** | `root_mean_squared_error` | 단위가 y와 같음. **시험 기본 지표** |
| **MAE** | `mean_absolute_error` | 이상치에 덜 민감 |
| **MSE** | `mean_squared_error` | 단위가 y². RMSE와 혼동 금지 |
| **R²** | `r2_score` | 음수 가능 (모델이 평균보다 못함) |

> **실수 포인트:**
> - RMSE ≠ MSE — `root_mean_squared_error`와 `mean_squared_error` 혼동
> - 회귀인데 `predict_proba` 쓰면 `AttributeError`
> - R² < 0이면 전처리/모델 문제 → 재확인

---

# Part 3. 유형별 SOP + 핵심 코드 + 검산 포인트

## 3-1. 2유형 분류 SOP (T2-CLS)

### SOP 9단계

```
1. 데이터 로드 & 구조 확인     df.shape / df.info() / df.dtypes
2. 타깃 확인 & train/test 분리  train_test_split(stratify=y)
3. 결측치 처리                  fillna(median) — train 기준!
4. 범주형 인코딩                get_dummies → align
5. 스케일링 (필요시)            RF는 불필요 / 로지스틱·SVM은 필수
6. 모델 학습                    RandomForestClassifier(n_estimators=100, random_state=42)
7. 예측                        ★ predict_proba(X_test)[:, 1]
8. 결과 저장                    pd.DataFrame({'target': pred}).to_csv('result.csv', index=False)
9. 검산                        shape·컬럼명·값범위 확인
```

### 핵심 코드 (복사용)

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score

# 1. 로드
df = pd.read_csv('data.csv')

# 2. 분리
X = df.drop(columns=['target'])
y = df['target']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. 결측치
X_train = X_train.fillna(X_train.median())
X_test  = X_test.fillna(X_train.median())    # train의 중앙값!

# 4. 범주형 인코딩
cat_cols = X_train.select_dtypes(include='object').columns.tolist()
X_train = pd.get_dummies(X_train, columns=cat_cols)
X_test  = pd.get_dummies(X_test, columns=cat_cols)
X_train, X_test = X_train.align(X_test, join='left', axis=1, fill_value=0)

# 6. 학습
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 7. 예측 — predict_proba!
pred_proba = model.predict_proba(X_test)[:, 1]

# 8. 저장
result = pd.DataFrame({'target': pred_proba})
result.to_csv('result.csv', index=False)

# 9. 검산
auc = roc_auc_score(y_test, pred_proba)
print(f'ROC AUC: {auc:.4f}')
```

### 다중모델 비교 전략 (T2-CLS-02)

```
[1순위] RandomForestClassifier       ← 기본 필살기, 스케일링 불필요
[2순위] GradientBoostingClassifier   ← 성능 극대화, 느림
[3순위] XGBClassifier                ← 시험장 설치 여부 확인 필수
[참고]  LogisticRegression           ← 스케일링 필수, max_iter=1000

전략: RF로 먼저 result.csv 확보 → 시간 남으면 GBM/XGB로 교체 시도
```

```python
# 다중모델 비교 코드 — 딕셔너리 루프
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression

models = {
    'RF':  RandomForestClassifier(n_estimators=100, random_state=42),
    'GBM': GradientBoostingClassifier(n_estimators=100, random_state=42),
    'LR':  LogisticRegression(max_iter=1000, random_state=42),
}

for name, model in models.items():
    X_tr = X_train_scaled if name == 'LR' else X_train    # LR만 스케일링
    X_te = X_test_scaled  if name == 'LR' else X_test
    model.fit(X_tr, y_train)
    proba = model.predict_proba(X_te)[:, 1]
    print(f'{name}: AUC={roc_auc_score(y_test, proba):.4f}')
```

### 검산 체크리스트

- [ ] target 컬럼 제대로 분리했는가
- [ ] train/test 전처리 일관성 (train 기준으로 test 처리)
- [ ] 범주형 처리 누락 없는가
- [ ] **predict가 아니라 predict_proba를 썼는가**
- [ ] 결과 shape 확인
- [ ] 제출 컬럼명 맞는가
- [ ] index=False 적용했는가
- [ ] LR에는 스케일링된 데이터를 넣었는가
- [ ] roc_auc는 predict_proba, 나머지 지표는 predict를 사용했는가

---

## 3-2. 2유형 회귀 SOP (T2-REG)

### SOP 9단계

```
1. 데이터 로드 & 구조 확인     df.shape / df.info() / df.dtypes
2. 타깃 확인 & train/test 분리  train_test_split (stratify 없음!)
3. 결측치 처리                  fillna(median) — train 기준!
4. 범주형 인코딩                get_dummies → align
5. 스케일링 (필요시)            RF는 불필요 / Ridge·Lasso·SVR은 필수
6. 모델 학습                    RandomForestRegressor(n_estimators=100, random_state=42)
7. 예측                        ★ predict(X_test)  — predict_proba 아님!
8. 결과 저장                    pd.DataFrame({'target': pred}).to_csv('result.csv', index=False)
9. 검산                        shape·컬럼명·값범위 확인
```

### 분류 vs 회귀 비교

| 항목 | 분류 (CLS) | 회귀 (REG) |
|------|-----------|-----------|
| 예측 함수 | `predict_proba(X)[:, 1]` | `predict(X)` |
| 평가지표 | ROC AUC | RMSE |
| split stratify | `stratify=y` | 없음 |
| 모델 | RandomForest**Classifier** | RandomForest**Regressor** |
| 결과값 범위 | 0~1 (확률) | 연속형 (음수 가능) |

### 핵심 코드 (복사용)

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error

# 1. 로드
df = pd.read_csv('data.csv')

# 2. 분리 — stratify 없음
X = df.drop(columns=['target'])
y = df['target']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. 결측치
X_train = X_train.fillna(X_train.median())
X_test  = X_test.fillna(X_train.median())

# 4. 범주형 인코딩
cat_cols = X_train.select_dtypes(include='object').columns.tolist()
X_train = pd.get_dummies(X_train, columns=cat_cols)
X_test  = pd.get_dummies(X_test, columns=cat_cols)
X_train, X_test = X_train.align(X_test, join='left', axis=1, fill_value=0)

# 6. 학습
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 7. 예측 — predict!
predictions = model.predict(X_test)

# 8. 저장
result = pd.DataFrame({'target': predictions})
result.to_csv('result.csv', index=False)

# 9. 검산
rmse = root_mean_squared_error(y_test, predictions)
print(f'RMSE: {rmse:.4f}')
```

### 다중모델 비교 전략 (T2-REG-02)

```
[1순위] RandomForestRegressor        ← 기본 필살기
[2순위] GradientBoostingRegressor    ← 성능 극대화
[3순위] XGBRegressor                 ← 시험장 설치 여부 확인
[참고]  LinearRegression             ← random_state 없음, 스케일링 권장
```

> **회귀에서 stratify=y 사용 → `ValueError` 발생!** 연속형 타깃에 stratify 불가.

---

## 3-3. 1유형 패턴 카드 14선 요약

### 기본 8패턴 (T1-PATTERNS)

### 패턴 1. 결측치 처리 후 집계

| 항목 | 내용 |
|------|------|
| **언제** | "결측치를 제거(또는 대체)한 후 ~별 평균/합계를 구하시오" |
| **핵심 코드** | `df.dropna(subset=['col'])` → `df.groupby('grp')['val'].mean()` |
| **실수** | `dropna()`만 쓰면 모든 컬럼 기준 제거됨 → `subset` 지정 |

### 패턴 2. 이상치 제거 후 계산

| 항목 | 내용 |
|------|------|
| **언제** | "이상치를 제거한 후 ~을 구하시오" |
| **핵심 코드** | IQR 계산 → `df[(df['col'] >= lower) & (df['col'] <= upper)]` |
| **실수** | IQR 기준인지 문제 명시 조건인지 구분, 음수값도 이상치 |

### 패턴 3. 조건 필터링 후 값 추출

| 항목 | 내용 |
|------|------|
| **언제** | "~인 행에서 ~값을 구하시오" |
| **핵심 코드** | `df[(df['A'] >= 10) & (df['B'] == 'X')]['val'].sum()` |
| **실수** | 조건마다 `( )` 괄호 필수, 문자열 대소문자·공백 확인 |

### 패턴 4. groupby + agg + 정렬

| 항목 | 내용 |
|------|------|
| **언제** | "~별 ~을 구하고 ~기준 정렬하시오" |
| **핵심 코드** | `df.groupby('grp')['val'].agg(['mean','sum'])` → `sort_values(ascending=False)` |
| **실수** | ascending 방향, `.iloc[0]`으로 1위 추출 |

### 패턴 5. 상위/하위 N개 추출

| 항목 | 내용 |
|------|------|
| **언제** | "~상위 N개", "~하위 N명" |
| **핵심 코드** | `df.nlargest(N, 'col')` / `df.nsmallest(N, 'col')` |
| **실수** | 그룹별 상위 N개는 `groupby().apply(lambda x: x.nlargest(N, 'col'))` |

### 패턴 6. 파생변수 생성 후 계산

| 항목 | 내용 |
|------|------|
| **언제** | "새로운 컬럼을 만들어서 ~을 구하시오" |
| **핵심 코드** | `df['new'] = df['a'] - df['b']` / `pd.cut()` / `np.where()` |
| **실수** | `cut` vs `qcut`, 0으로 나누기 |

### 패턴 7. 날짜/문자열 처리

| 항목 | 내용 |
|------|------|
| **언제** | "~월별 집계", "~요일별", "문자열에서 ~추출" |
| **핵심 코드** | `pd.to_datetime()` → `dt.month` / `dt.quarter` / `dt.dayofweek` |
| **실수** | `dt` 접근자는 datetime 타입에서만 사용 가능, `str.replace` 재할당 필수 |

### 패턴 8. 병합 후 계산

| 항목 | 내용 |
|------|------|
| **언제** | "두 데이터를 합쳐서 ~을 구하시오" |
| **핵심 코드** | `pd.merge(df1, df2, on='key', how='inner')` |
| **실수** | `how` 조건 확인, 키 타입 일치, 병합 후 행 수 확인 |

### 보강 6패턴 (T1-PATTERNS-02)

### 패턴 9. 사분위수 · IQR 계산

| 항목 | 내용 |
|------|------|
| **언제** | "Q1, Q3를 구하시오", "IQR을 구하시오" |
| **핵심 코드** | `Q1 = df['col'].quantile(0.25)` / `IQR = Q3 - Q1` |
| **실수** | `quantile(25)` ← 틀림. 0~1 범위 소수 사용 |

### 패턴 10. 표준화 (z-score) 직접 계산

| 항목 | 내용 |
|------|------|
| **언제** | "z-score를 구하시오", "표준화 점수" |
| **핵심 코드** | `z = (df['col'] - df['col'].mean()) / df['col'].std()` |
| **실수** | `std(ddof=1)` 기본 (표본), `ddof=0` 요구 시 명시. sklearn 없이 직접 계산 |

### 패턴 11. 정규화 (min-max) 직접 계산

| 항목 | 내용 |
|------|------|
| **언제** | "0~1 범위로 변환", "min-max 정규화" |
| **핵심 코드** | `norm = (df['col'] - df['col'].min()) / (df['col'].max() - df['col'].min())` |
| **실수** | max = min이면 에러, 결과 반드시 0~1 확인, 표준화와 혼동 |

### 패턴 12. 비율 계산 + 조건 필터

| 항목 | 내용 |
|------|------|
| **언제** | "비율을 구하시오", "반환율이 ~이상인 행" |
| **핵심 코드** | `df['ratio'] = df['A'] / df['B']` → `df[df['ratio'] >= 0.5]` |
| **실수** | 분모 0 확인, 비율 100% 초과 가능성, 퍼센트 변환 여부 |

### 패턴 13. 누적합 (cumsum)

| 항목 | 내용 |
|------|------|
| **언제** | "누적 매출", "날짜별 누적합" |
| **핵심 코드** | `df['cum'] = df['val'].cumsum()` / 그룹별: `df.groupby('grp')['val'].cumsum()` |
| **실수** | 정렬 선행 필수, 마지막 값 = 전체 합계인지 검산 |

### 패턴 14. 피벗테이블 + merge

| 항목 | 내용 |
|------|------|
| **언제** | "~별 × ~별 집계표", "두 데이터를 합쳐서" |
| **핵심 코드** | `pd.pivot_table(df, values=, index=, columns=, aggfunc='sum')` + `pd.merge()` |
| **실수** | aggfunc 기본 mean, merge 후 NaN 처리, how 조건 |

---

## 3-4. 3유형 검정 선택 완전판 플로우차트

```
문제를 읽고 비교 대상을 파악한다
│
├─ 두 집단 평균 비교
│   │
│   ├─ 같은 대상의 전후 비교 (대응표본)
│   │   └─ ttest_rel
│   │
│   └─ 서로 다른 두 그룹 비교 (독립표본)
│       │
│       ├─ [문제에서 정규성 검정 요구 시]
│       │   │
│       │   ├─ 정규성 검정 (shapiro) — 각 그룹별로 수행
│       │   │   │
│       │   │   ├─ 두 그룹 모두 정규 (p > 0.05)
│       │   │   │   │
│       │   │   │   ├─ 등분산 검정 (levene)
│       │   │   │   │   ├─ 등분산 (p > 0.05) → ttest_ind(equal_var=True)
│       │   │   │   │   └─ 이분산 (p < 0.05) → ttest_ind(equal_var=False)
│       │   │   │   │
│       │   │   │   └─ 등분산 언급 없으면 → ttest_ind (기본)
│       │   │   │
│       │   │   └─ 하나라도 비정규 (p < 0.05)
│       │   │       └─ mannwhitneyu (비모수)
│       │   │
│       │   └─ [대응표본에서 정규성 요구 시]
│       │       ├─ 전후 차이(diff)에 shapiro
│       │       ├─ 정규 → ttest_rel
│       │       └─ 비정규 → wilcoxon
│       │
│       └─ [정규성 언급 없으면] → ttest_ind (기본)
│
├─ 세 집단 이상 평균 비교
│   ├─ 정규성 만족 → f_oneway (ANOVA)
│   └─ 정규성 불만족 → kruskal (Kruskal-Wallis)
│
├─ 1그룹 vs 모평균 비교 → ttest_1samp
│
├─ 범주형 × 범주형 → chi2_contingency (카이제곱)
│
├─ 회귀분석
│   ├─ 종속변수가 연속형 → sm.OLS
│   └─ 종속변수가 이진형(0/1) → sm.Logit
│
└─ 두 변수의 관계(방향·강도) → pearsonr / spearmanr
```

> **핵심 원칙:** 문제에서 "정규성 검정을 수행하시오"라고 명시한 경우에만 shapiro → 비모수 흐름을 따른다. 명시하지 않으면 바로 t-test 또는 ANOVA 사용.

## 3-5. 3유형 회귀분석 SOP (OLS · Logit)

### OLS (다중회귀) SOP

```
1. 데이터 로드 & 변수 확인
2. X(독립변수), y(종속변수) 분리
3. sm.add_constant(X) — 상수항 추가 ★ 빼먹으면 안 됨
4. model = sm.OLS(y, X).fit()
5. model.summary() 확인
6. 결과 추출:
   - model.params['변수']    → 회귀계수
   - model.pvalues['변수']   → p-value (P>|t|)
   - model.rsquared          → R²
7. 해석: p < 0.05 → "유의", coef 부호 → 양의/음의 영향
```

### Logit (로지스틱 회귀) SOP

```
1. 데이터 로드 & y가 0/1인지 확인 ★
2. X, y 분리 → sm.add_constant(X)
3. model = sm.Logit(y, X).fit(disp=0)
4. 결과 추출:
   - model.params['변수']        → 회귀계수 (로그 오즈)
   - np.exp(model.params['변수']) → 오즈비 ★ 반드시 변환
   - model.pvalues['변수']        → p-value (P>|z|)
5. 오분류표 (선택): confusion_matrix(y, (model.predict(X) >= 0.5).astype(int))
6. 해석: 오즈비 > 1 → 확률 증가 / < 1 → 확률 감소
```

## 3-6. 3유형 검정별 함수 매핑 완전 요약표

| 상황 | 정규 O (모수) | 정규 X (비모수) |
|------|-------------|----------------|
| 1그룹 vs 모평균 | `ttest_1samp` | — |
| 2그룹 독립 | `ttest_ind` | `mannwhitneyu` |
| 2그룹 대응 (전후) | `ttest_rel` | `wilcoxon` |
| 3그룹 이상 | `f_oneway` | `kruskal` |
| 범주형 독립성 | `chi2_contingency` | — |
| 연속형 관계 | `pearsonr` | `spearmanr` |
| 회귀 (종속=연속) | `sm.OLS` | — |
| 회귀 (종속=이진) | `sm.Logit` | — |

### 사전 검정 함수

| 검정 | 함수 | H0 | p > 0.05 | p < 0.05 |
|------|------|-----|----------|----------|
| 정규성 | `shapiro` | 정규분포를 따른다 | 정규 (모수 검정) | 비정규 (비모수 전환) |
| 등분산 | `levene` | 분산이 같다 | `equal_var=True` | `equal_var=False` (Welch) |

### 검정별 귀무가설 완전 요약

| 검정 | H0 (귀무가설) | 기각 시 해석 |
|------|-------------|-------------|
| 독립표본 t-test | 두 그룹 평균이 같다 | 유의한 차이가 있다 |
| 대응표본 t-test | 전후 차이 평균이 0이다 | 유의한 변화가 있다 |
| 단일표본 t-test | 표본 평균 = 모평균 | 모평균과 유의한 차이가 있다 |
| 카이제곱 검정 | 두 변수는 독립이다 | 유의한 연관성이 있다 |
| ANOVA | 모든 그룹 평균이 같다 | 적어도 하나가 다르다 |
| Mann-Whitney U | 두 그룹 분포가 같다 | 분포에 유의한 차이가 있다 |
| Wilcoxon | 전후 차이 중앙값 = 0 | 유의한 변화가 있다 |
| Kruskal-Wallis | 모든 그룹 분포가 같다 | 적어도 하나가 다르다 |
| OLS 회귀 | 회귀계수 = 0 | 해당 변수가 유의한 영향 |
| Logit 회귀 | 회귀계수 = 0 | 해당 변수가 유의한 영향 (오즈비 해석) |
| 상관분석 | 상관계수 = 0 | 유의한 상관관계가 있다 |

> **핵심:** p < α → 기각(유의함) / p ≥ α → 채택(유의하지 않음)

### 해석 문장 템플릿 (시험용 암기)

```
검정통계량: ○○○○
p-value: ○○○○
유의수준 0.05에서 p-value(○○○○)가 0.05보다 [작으므로/크므로]
귀무가설을 [기각/채택]한다.
→ [해석 문장]
```

---

# Part 4. 함정카드 & 제출 체크리스트

## 4-1. dirty 오염 유형 8가지 대응법

### 함정 1. 결측치 (전체의 5~10%, 특정 컬럼 집중)

| 탐지 | 대응 |
|------|------|
| `df.isnull().sum()` | `fillna(median)` 또는 `dropna(subset=)` |

> train의 통계로 test도 처리해야 한다. 전체 데이터에서 처리하면 **데이터 누수**.

### 함정 2. 이상치 (극단값 2~3개)

| 탐지 | 대응 |
|------|------|
| `df.describe()` — min/max 확인 | IQR 기반 또는 조건 기반 제거 |

### 함정 3. 범주형 생성 (연속형 → 구간화 컬럼)

| 탐지 | 대응 |
|------|------|
| `df.dtypes` — category/object 확인 | `get_dummies()` 또는 모델 투입 전 제거 |

> 원본 연속형 컬럼과 파생 범주형이 **동시에** 있을 수 있다. 둘 다 넣으면 다중공선성.

### 함정 4. ID 컬럼 (무의미한 고유값)

| 탐지 | 대응 |
|------|------|
| `df.nunique()` — 고유값 수 ≈ 행 수 | `df.drop(columns=['id_col'])` |

> ID를 피처로 넣으면 과적합. **반드시 제거.**

### 함정 5. 컬럼명 혼동 (약어, 대소문자 불일치)

| 탐지 | 대응 |
|------|------|
| `df.columns.tolist()` | 필요 시 `df.rename(columns={...})` |

> `mean_rad`, `MeanTex` 같은 이름이 섞여 있다. 에러 발생 시 컬럼명 먼저 확인.

### 함정 6. 숫자인데 object (단위/기호 포함)

| 탐지 | 대응 |
|------|------|
| `df.select_dtypes(include='object')` | `pd.to_numeric(errors='coerce')` 또는 `str.extract(r'([\d.]+)')` |

> `"12.5kg"`, `"~12.5"`, `"12.5?"` 같은 값은 `astype(float)` 직접 호출하면 에러.

### 함정 7. 콤마 포함 숫자 문자열

| 탐지 | 대응 |
|------|------|
| `df['col'].dtype == object` + 값 확인 | `df['col'].str.replace(',', '').astype(float)` |

> `"1,200"` 같은 값. 콤마 제거 후 float 변환 **순서** 지켜야 함.

### 함정 8. 날짜 포맷 혼재

| 탐지 | 대응 |
|------|------|
| `df['date'].head(20)` — 포맷 육안 확인 | `pd.to_datetime(df['date'], format='mixed')` |

> `2024-01-01`, `01/01/2024`, `15-Jan-2024`가 섞여 있을 수 있다.

---

## 4-2. 통계/모델링 함정카드

### 함정 9. OLS에서 add_constant 빼먹기

| 증상 | 대응 |
|------|------|
| R²가 비정상적으로 높거나 회귀계수가 이상함 | 반드시 `X = sm.add_constant(X)` 추가 |

> 상수항(절편)이 없으면 회귀선이 원점을 지나가게 되어 결과 왜곡.

### 함정 10. Logit 오즈비 해석 방향 혼동

| 증상 | 대응 |
|------|------|
| coef를 그대로 "영향력"으로 해석 | coef는 로그 오즈 → `np.exp(coef)`로 **오즈비 변환 필수** |

> 오즈비 1.07 → "7% 증가", 오즈비 0.85 → "15% 감소". 1 기준으로 해석.

### 함정 11. shapiro 안 하고 바로 t-test

| 증상 | 대응 |
|------|------|
| 문제에서 "정규성 확인 후"라고 했는데 shapiro 생략 | 문제 지시에 따라 shapiro → 비모수 전환 흐름 수행 |

> 문제에서 명시하지 않으면 바로 t-test 사용해도 됨. **문제 조건을 정확히 읽어라.**

### 함정 12. equal_var 파라미터 무시

| 증상 | 대응 |
|------|------|
| levene 결과가 이분산인데 `ttest_ind()` 기본값 사용 | `ttest_ind(a, b, equal_var=False)` 명시 (Welch t-test) |

> levene p < 0.05 → 이분산 → `equal_var=False`. 등분산이면 기본값(`True`) 사용.

### 함정 13. f1_score average 파라미터 혼동

| 상황 | 올바른 설정 |
|------|------------|
| 이진분류 | `f1_score(y, pred)` — 기본 `average='binary'` |
| 다중클래스 + 균형 | `f1_score(y, pred, average='macro')` |
| 다중클래스 + 불균형 | `f1_score(y, pred, average='weighted')` |

> 시험에서 이진분류면 기본값으로 충분. 다중클래스면 문제에서 지정해줄 가능성 높음.

### 함정 14. roc_auc_score에 predict 결과 넣기

| 증상 | 대응 |
|------|------|
| AUC가 0.5 근처로 비정상적으로 낮음 | `roc_auc_score(y, model.predict_proba(X)[:, 1])` — **predict_proba 사용** |

> 0/1 클래스값을 넣으면 AUC 계산이 제대로 안 됨. 반드시 확률값을 넣어라.

---

## 4-3. 2유형 dirty 데이터 전처리 순서

```
1. df.shape, df.info(), df.dtypes 로 전체 파악
2. ID 컬럼 제거  →  nunique ≈ len(df) 인 컬럼
3. target 분리  →  X, y
4. train/test split
5. object 타입 점검  →  숫자+단위? 콤마? 날짜?
   5a. 콤마 제거: str.replace(',', '').astype(float)
   5b. 단위 제거: pd.to_numeric(errors='coerce')
   5c. 날짜: pd.to_datetime() → 피처로 쓸지 제거할지 판단
6. 범주형 인코딩  →  get_dummies + align
7. 결측치 처리  →  fillna(train.median())
8. 모델 학습 → 예측 → 저장
```

---

## 4-4. 제출 전 5분 체크리스트

```
□ 1. result.csv 파일이 존재하는가?
□ 2. result.csv를 pd.read_csv로 다시 읽어봤는가?
□ 3. shape가 (test행 수, 1) 인가?
□ 4. 컬럼명이 문제에서 요구한 이름과 일치하는가?
□ 5. index=False로 저장했는가? (불필요한 0,1,2... 컬럼 없는가)
□ 6. 값 범위가 합리적인가?
     - 분류: 0~1 사이 확률값
     - 회귀: 음수나 극단값 없는지
□ 7. NaN이 포함되어 있지 않은가?
     → result.isnull().sum() 으로 확인
```

---

# Part 5. 시험직전 압축 1장

## pandas 필수 코드 10선

```python
# 1. 로드 & 확인
df = pd.read_csv('data.csv')
df.shape; df.info(); df.dtypes; df.isnull().sum()

# 2. 결측치
df.dropna(subset=['col'])
df.fillna(df.median())

# 3. 이상치 (IQR)
Q1, Q3 = df['col'].quantile(0.25), df['col'].quantile(0.75)
IQR = Q3 - Q1
df = df[(df['col'] >= Q1-1.5*IQR) & (df['col'] <= Q3+1.5*IQR)]

# 4. 타입 변환
df['col'] = df['col'].str.replace(',', '').astype(float)
df['col'] = pd.to_numeric(df['col'], errors='coerce')

# 5. 범주형
pd.get_dummies(df, columns=['col'])

# 6. 집계
df.groupby('grp')['val'].agg(['mean','sum','count'])

# 7. 정렬
df.sort_values('col', ascending=False)

# 8. 필터
df[(df['A'] > 10) & (df['B'] == 'X')]

# 9. 날짜
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month

# 10. 저장
result.to_csv('result.csv', index=False)
```

## 1유형 보강 코드 6선

```python
# 11. 사분위수 · IQR
Q1 = df['col'].quantile(0.25)
Q3 = df['col'].quantile(0.75)
IQR = Q3 - Q1

# 12. 표준화 (z-score) — 직접 계산
z = (df['col'] - df['col'].mean()) / df['col'].std()

# 13. 정규화 (min-max) — 직접 계산
norm = (df['col'] - df['col'].min()) / (df['col'].max() - df['col'].min())

# 14. 비율 계산
df['ratio'] = df['A'] / df['B']

# 15. 누적합
df['cum'] = df.groupby('grp')['val'].cumsum()

# 16. 피벗테이블
pd.pivot_table(df, values='val', index='행', columns='열', aggfunc='sum')
```

## sklearn 필수 흐름 2가지

```python
# === 분류 ===
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
pred = model.predict_proba(X_test)[:, 1]    # ← 확률!

# === 회귀 ===
from sklearn.ensemble import RandomForestRegressor

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
pred = model.predict(X_test)                 # ← 값!
```

## 평가지표 구분 (분류 5종 + 회귀 4종)

```python
# === 분류 평가지표 ===
from sklearn.metrics import roc_auc_score, accuracy_score, f1_score, precision_score, recall_score

roc_auc_score(y, pred_proba)     # ← predict_proba 사용!
accuracy_score(y, pred)           # ← predict 사용!
f1_score(y, pred)
precision_score(y, pred)
recall_score(y, pred)

# === 회귀 평가지표 ===
from sklearn.metrics import root_mean_squared_error, mean_absolute_error, mean_squared_error, r2_score

root_mean_squared_error(y, pred)  # RMSE (기본)
mean_absolute_error(y, pred)      # MAE
mean_squared_error(y, pred)       # MSE (RMSE와 혼동 금지)
r2_score(y, pred)                 # R² (음수 가능)
```

## statsmodels 필수 코드 (OLS · Logit 최소 코드)

```python
import statsmodels.api as sm
import numpy as np

# === OLS (종속변수 = 연속형) ===
X = sm.add_constant(df[['x1', 'x2']])    # ★ 상수항 추가 필수
model = sm.OLS(df['y'], X).fit()
print(model.params)       # 회귀계수
print(model.pvalues)      # p-value
print(model.rsquared)     # R²

# === Logit (종속변수 = 0/1) ===
X = sm.add_constant(df[['x1', 'x2']])
model = sm.Logit(df['y'], X).fit(disp=0)
print(np.exp(model.params))   # ★ 오즈비 = exp(회귀계수)
print(model.pvalues)           # p-value
```

## 검정 선택 1줄 요약표

| 상황 | 함수 | 비모수 대체 |
|------|------|------------|
| 1그룹 vs 기준값 | `ttest_1samp` | — |
| 독립 2그룹 | `ttest_ind` | `mannwhitneyu` |
| 대응 전후 | `ttest_rel` | `wilcoxon` |
| 3그룹 이상 | `f_oneway` | `kruskal` |
| 범주 × 범주 | `chi2_contingency` | — |
| 상관관계 | `pearsonr` | `spearmanr` |
| 회귀 (연속) | `sm.OLS` | — |
| 회귀 (이진) | `sm.Logit` | — |
| 정규성 확인 | `shapiro` | — |
| 등분산 확인 | `levene` | — |

## 통계 해석 3줄 공식

```python
from scipy import stats

# 1. 검정 실행 (택 1)
t_stat, p_value = stats.ttest_ind(a, b)       # 독립표본
t_stat, p_value = stats.ttest_rel(a, b)       # 대응표본
t_stat, p_value = stats.ttest_1samp(a, 50)    # 단일표본
chi2, p_value, dof, exp = stats.chi2_contingency(ct)  # 카이제곱
f_stat, p_value = stats.f_oneway(a, b, c)     # ANOVA
u_stat, p_value = stats.mannwhitneyu(a, b, alternative='two-sided')  # 비모수 2그룹
w_stat, p_value = stats.wilcoxon(a, b)        # 비모수 대응
h_stat, p_value = stats.kruskal(a, b, c)      # 비모수 3그룹

# 2. 해석 (복사해서 값만 바꿔라)
print(f'검정통계량: {stat:.4f}')
print(f'p-value: {p_value:.4f}')
# p < 0.05 → "귀무가설 기각" / p >= 0.05 → "귀무가설 채택"
```

## 제출 최종 확인

```python
# 이 코드를 제출 직전에 반드시 실행하라
result = pd.read_csv('result.csv')
print('shape:', result.shape)
print('columns:', result.columns.tolist())
print('null:', result.isnull().sum().sum())
print('head:\n', result.head())
```

---

> **마지막 한 마디:** 완벽한 전처리보다 **제출 파일의 존재**가 중요하다.
> 시간이 부족하면 전처리를 줄이고 기본 모델이라도 돌려서 반드시 `result.csv`를 만들어라.
