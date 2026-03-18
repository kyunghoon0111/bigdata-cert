# -*- coding: utf-8 -*-
"""
1유형 연습용 소형 CSV 3개를 생성한다.
  1) t1_missing_groupby_easy.csv  — 결측치 + groupby
  2) t1_outlier_filter_mid.csv    — 이상치 + 필터링
  3) t1_groupby_sort_mid.csv      — groupby + 정렬 + 불일치 함정
"""

import numpy as np
import pandas as pd

SEED = 42
np.random.seed(SEED)

OUTPUT_DIR = "data/synthetic"


# ================================================================
# 파일 1: t1_missing_groupby_easy.csv (200행)
# 출제 의도: "결측치 제거 후 region별 purchase_amt 평균"
# ================================================================
def make_missing_groupby():
    n = 200
    rng = np.random.RandomState(SEED)

    customer_id = [f"C{i+1:04d}" for i in range(n)]
    gender = rng.choice(["M", "F"], size=n)
    age = rng.randint(20, 65, size=n).astype(float)
    region = rng.choice(["서울", "부산", "대구", "인천"], size=n)
    purchase_amt = rng.uniform(5000, 200000, size=n).round(0)
    grade = rng.choice(["A", "B", "C"], size=n)

    # 함정: age에 결측치 15개
    age_miss_idx = rng.choice(n, size=15, replace=False)
    age[age_miss_idx] = np.nan

    # 함정: purchase_amt에 결측치 10개
    amt_miss_idx = rng.choice(n, size=10, replace=False)
    purchase_amt[amt_miss_idx] = np.nan

    df = pd.DataFrame({
        "customer_id": customer_id,
        "gender": gender,
        "age": age,
        "region": region,
        "purchase_amt": purchase_amt,
        "grade": grade,
    })
    return df


# ================================================================
# 파일 2: t1_outlier_filter_mid.csv (150행)
# 출제 의도: "이상치 제거 후 department별 salary 상위 3명"
# ================================================================
def make_outlier_filter():
    n = 150
    rng = np.random.RandomState(SEED + 1)

    employee_id = [f"E{i+1:04d}" for i in range(n)]
    departments = ["영업", "개발", "인사", "마케팅", "재무"]
    department = rng.choice(departments, size=n)
    salary = rng.normal(loc=5000, scale=1000, size=n).round(0)
    salary = np.clip(salary, 2500, 8000)  # 현실적 범위로 클리핑
    years_exp = rng.randint(1, 25, size=n).astype(float)
    performance_score = rng.uniform(1.0, 5.0, size=n).round(1)

    # 함정: salary에 이상치 3개 (평균의 약 10배)
    salary_mean = salary.mean()
    outlier_idx = rng.choice(n, size=3, replace=False)
    for idx in outlier_idx:
        salary[idx] = round(salary_mean * 10 * rng.uniform(0.95, 1.05))

    # 함정: years_exp에 음수값 2개
    neg_idx = rng.choice(n, size=2, replace=False)
    years_exp[neg_idx] = rng.choice([-3, -5], size=2).astype(float)

    df = pd.DataFrame({
        "employee_id": employee_id,
        "department": department,
        "salary": salary,
        "years_exp": years_exp,
        "performance_score": performance_score,
    })
    return df


# ================================================================
# 파일 3: t1_groupby_sort_mid.csv (250행)
# 출제 의도: "product_category별 total_price 합계 기준 내림차순 정렬 후 1위 카테고리"
# ================================================================
def make_groupby_sort():
    n = 250
    rng = np.random.RandomState(SEED + 2)

    order_id = [f"ORD{i+1:05d}" for i in range(n)]
    categories = ["전자", "식품", "의류", "가구"]
    product_category = rng.choice(categories, size=n)

    # 날짜 생성
    base = pd.Timestamp("2024-01-01")
    order_date = [
        (base + pd.Timedelta(days=int(d))).strftime("%Y-%m-%d")
        for d in rng.randint(0, 365, size=n)
    ]

    quantity = rng.randint(1, 20, size=n)
    unit_price = rng.choice([5000, 10000, 15000, 20000, 30000, 50000], size=n)
    total_price = (quantity * unit_price).astype(float)

    # 함정: total_price 일부(20개)가 quantity * unit_price와 불일치
    tamper_idx = rng.choice(n, size=20, replace=False)
    for idx in tamper_idx:
        # 원래 값에 ±10~50% 오차를 적용
        noise = rng.uniform(0.5, 1.5)
        total_price[idx] = round(quantity[idx] * unit_price[idx] * noise)

    df = pd.DataFrame({
        "order_id": order_id,
        "product_category": product_category,
        "order_date": order_date,
        "quantity": quantity,
        "unit_price": unit_price,
        "total_price": total_price,
    })
    return df


# ================================================================
# 메인: 생성 + 저장 + 요약 출력
# ================================================================
def print_summary(name, df):
    """생성된 DataFrame의 shape, dtypes, 결측치 요약을 출력한다."""
    print("=" * 60)
    print(f"  {name}")
    print("=" * 60)
    print(f"  shape: {df.shape}")
    print(f"\n  [dtypes]")
    for col in df.columns:
        print(f"    {col}: {df[col].dtype}")
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if len(missing) > 0:
        print(f"\n  [결측치]")
        for col, cnt in missing.items():
            print(f"    {col}: {cnt}개 ({cnt/len(df):.1%})")
    else:
        print(f"\n  [결측치] 없음")
    print()


if __name__ == "__main__":
    files = [
        ("t1_missing_groupby_easy.csv", make_missing_groupby),
        ("t1_outlier_filter_mid.csv", make_outlier_filter),
        ("t1_groupby_sort_mid.csv", make_groupby_sort),
    ]

    for filename, builder in files:
        df = builder()
        path = f"{OUTPUT_DIR}/{filename}"
        df.to_csv(path, index=False, encoding="utf-8")
        print_summary(filename, df)
        print(f"  → 저장 완료: {path}\n")
