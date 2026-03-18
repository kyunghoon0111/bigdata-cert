# -*- coding: utf-8 -*-
"""
breast_cancer_raw.csv를 읽어 8가지 오염 규칙을 적용한 dirty 데이터를 생성한다.
오염 적용 순서: ID추가 → 컬럼명변경 → 범주형생성 → 날짜추가 → 결측치 → 이상치 → object변환 → 콤마문자열
"""

import numpy as np
import pandas as pd

SEED = 42
np.random.seed(SEED)

# ── 원본 로드 ──
raw = pd.read_csv("data/builtin/breast_cancer_raw.csv")
print(f"원본 shape: {raw.shape}")
print(f"원본 dtypes:\n{raw.dtypes.value_counts()}\n")

df = raw.copy()

# ========================================================
# 1) ID 컬럼 추가 — 무의미한 고유값 컬럼
# ========================================================
df.insert(0, "sample_id", [f"ID_{i+1:04d}" for i in range(len(df))])

# ========================================================
# 2) 컬럼명 혼동 — 약어 + 대소문자 불일치
# ========================================================
df.rename(columns={
    "mean radius": "mean_rad",
    "mean texture": "MeanTex",
}, inplace=True)

# ========================================================
# 3) 범주형 컬럼 생성 — mean_rad를 구간화하여 radius_group 추가
# ========================================================
bins = [0, 12, 16, np.inf]
labels = ["small", "medium", "large"]
df["radius_group"] = pd.cut(df["mean_rad"], bins=bins, labels=labels)

# ========================================================
# 4) 날짜 컬럼 추가 — 포맷 혼재
# ========================================================
n = len(df)
dates = []
base_dates = pd.date_range("2024-01-01", periods=n, freq="D")

# 인덱스를 3그룹으로 나눔
indices = np.arange(n)
np.random.shuffle(indices)
# 약 10개는 '15-Jan-2024' 형식
group_c = indices[:10]
# 나머지를 절반씩 나눔
remaining = indices[10:]
half = len(remaining) // 2
group_a = remaining[:half]  # 'YYYY-MM-DD' 형식
group_b = remaining[half:]  # 'MM/DD/YYYY' 형식

date_col = [""] * n
for i in group_a:
    date_col[i] = base_dates[i].strftime("%Y-%m-%d")
for i in group_b:
    date_col[i] = base_dates[i].strftime("%m/%d/%Y")
for i in group_c:
    date_col[i] = base_dates[i].strftime("%d-%b-%Y")

df["measurement_date"] = date_col

# ========================================================
# 5) 결측치 삽입 — 전체 셀의 약 7%, 특정 컬럼에 집중
# ========================================================
# target, sample_id, radius_group, measurement_date는 오염 대상에서 제외
exclude_cols = ["target", "sample_id", "radius_group", "measurement_date"]
numeric_cols = [c for c in df.columns if c not in exclude_cols]

total_cells = len(df) * len(numeric_cols)
n_missing = int(total_cells * 0.07)

# 집중 컬럼 3개 선정: 각 컬럼당 약 15~20% 결측 (나머지는 랜덤 분배)
focus_cols = ["mean_rad", "MeanTex", "mean perimeter"]
focus_per_col = int(len(df) * 0.17)  # 컬럼당 약 17% → 97개
n_focus = focus_per_col * len(focus_cols)
n_rest = n_missing - n_focus

# 집중 컬럼에 결측치 삽입
for col in focus_cols:
    miss_idx = np.random.choice(df.index, size=focus_per_col, replace=False)
    df.loc[miss_idx, col] = np.nan

# 나머지 컬럼에 결측치 랜덤 삽입
rest_cols = [c for c in numeric_cols if c not in focus_cols]
for _ in range(n_rest):
    col = np.random.choice(rest_cols)
    row = np.random.randint(0, len(df))
    df.iloc[row, df.columns.get_loc(col)] = np.nan

# ========================================================
# 6) 이상치 삽입 — 수치형 2개 컬럼에 극단값 2~3개
# ========================================================
outlier_targets = ["mean area", "mean smoothness"]
for col in outlier_targets:
    col_mean = raw[col].mean()  # 원본 기준 통계
    col_std = raw[col].std()
    extreme_val = col_mean + 5 * col_std
    # 3개 행에 극단값 삽입
    outlier_idx = np.random.choice(df.index, size=3, replace=False)
    for idx in outlier_idx:
        # 약간의 변동을 주어 동일값 반복 방지
        df.loc[idx, col] = extreme_val * np.random.uniform(0.95, 1.05)

# ========================================================
# 7) 숫자인데 object — 단위/기호 포함 문자열로 변환
# ========================================================
# 'mean concavity' 컬럼 대상, 12개 셀 변환
obj_col = "mean concavity"
suffixes = ["mm", "kg", "?", "~", "cm", " approx"]
obj_indices = np.random.choice(df.index, size=12, replace=False)

# 컬럼을 object로 변환 (문자열 혼합을 위해)
df[obj_col] = df[obj_col].astype(object)
for idx in obj_indices:
    val = df.loc[idx, obj_col]
    if pd.isna(val):
        continue
    suffix = np.random.choice(suffixes)
    if suffix == "~":
        df.loc[idx, obj_col] = f"~{val}"
    elif suffix == " approx":
        df.loc[idx, obj_col] = f"{val} approx"
    else:
        df.loc[idx, obj_col] = f"{val}{suffix}"

# ========================================================
# 8) 콤마 포함 숫자 문자열 — 값이 큰 셀에 콤마 삽입
# ========================================================
# 'mean area' 컬럼 대상 (값이 큰 컬럼)
comma_col = "mean area"
# NaN이 아니고 값이 큰 상위 8개 선택
valid_mask = df[comma_col].notna()
valid_series = df.loc[valid_mask, comma_col].astype(float)
top_indices = valid_series.nlargest(8).index

df[comma_col] = df[comma_col].astype(object)
for idx in top_indices:
    val = df.loc[idx, comma_col]
    # 숫자를 콤마 포함 문자열로 변환
    formatted = f"{float(val):,.1f}"
    df.loc[idx, comma_col] = formatted

# ========================================================
# 저장
# ========================================================
output_path = "data/synthetic/t2_breast_cancer_dirty_v1.csv"
df.to_csv(output_path, index=False, encoding="utf-8")

# ========================================================
# 오염 전후 비교 요약
# ========================================================
print("=" * 60)
print("오염 전후 비교 요약")
print("=" * 60)

print(f"\nshape 변화: {raw.shape} → {df.shape}")

print(f"\n[오염 후 dtypes별 개수]")
print(df.dtypes.value_counts())

print(f"\n[결측치 비율 상위 5개 컬럼]")
missing_ratio = df.isnull().mean().sort_values(ascending=False).head(5)
for col_name, ratio in missing_ratio.items():
    print(f"  {col_name}: {ratio:.2%}")

print(f"\n[object 타입 컬럼 목록]")
obj_cols = df.select_dtypes(include="object").columns.tolist()
for c in obj_cols:
    print(f"  - {c}")

# CSV 재로딩 검증: object 컬럼이 유지되는지 확인
print(f"\n[CSV 재로딩 검증]")
reloaded = pd.read_csv(output_path)
reloaded_obj = reloaded.select_dtypes(include="object").columns.tolist()
print(f"  재로딩 후 object 컬럼: {reloaded_obj}")
print(f"\n완료: {output_path} 생성됨")
