# -*- coding: utf-8 -*-
"""
1유형 보강 연습용 소형 CSV 4개를 생성한다.
  1) t1_quantile_standard_easy.csv   — 사분위수 + 표준화 + 정규화
  2) t1_ratio_cumsum_mid.csv         — 비율 + 누적합
  3) t1_pivot_merge_hard.csv         — 피벗테이블 + merge (메인)
  4) t1_pivot_merge_sub.csv          — 피벗테이블 + merge (서브)
"""

import numpy as np
import pandas as pd

SEED = 42
np.random.seed(SEED)

OUTPUT_DIR = "data/synthetic"


# ================================================================
# 파일 1: t1_quantile_standard_easy.csv (200행)
# 출제 의도: 사분위수, IQR, z-score 표준화, min-max 정규화
# ================================================================
def make_quantile_standard():
    n = 200
    rng = np.random.RandomState(SEED)

    student_id = [f"S{i+1:04d}" for i in range(n)]
    class_name = rng.choice(["A", "B", "C", "D"], size=n)

    # 과목별 점수: 정규분포, 과목마다 평균·분산 다르게
    math_score = rng.normal(65, 15, size=n).round(1)
    math_score = np.clip(math_score, 0, 100)

    english_score = rng.normal(72, 12, size=n).round(1)
    english_score = np.clip(english_score, 0, 100)

    science_score = rng.normal(60, 18, size=n).round(1)
    science_score = np.clip(science_score, 0, 100)

    # 함정: math_score에 결측치 5개
    miss_idx = rng.choice(n, size=5, replace=False)
    math_score[miss_idx] = np.nan

    df = pd.DataFrame({
        "student_id": student_id,
        "math_score": math_score,
        "english_score": english_score,
        "science_score": science_score,
        "class": class_name,
    })
    return df


# ================================================================
# 파일 2: t1_ratio_cumsum_mid.csv (180행)
# 출제 의도: 반환율, 비율 계산+조건 필터, 누적합, 날짜별 누적 매출
# ================================================================
def make_ratio_cumsum():
    n = 180
    rng = np.random.RandomState(SEED + 1)

    # 날짜: 2024-01-01 ~ 2024-06-30 범위
    base = pd.Timestamp("2024-01-01")
    date = [(base + pd.Timedelta(days=int(d))).strftime("%Y-%m-%d")
            for d in sorted(rng.randint(0, 181, size=n))]

    category = rng.choice(["A", "B", "C"], size=n)

    # 매출: 카테고리별 단가 차이
    sales = np.zeros(n, dtype=int)
    for i in range(n):
        if category[i] == "A":
            sales[i] = rng.randint(100, 800)
        elif category[i] == "B":
            sales[i] = rng.randint(200, 1200)
        else:
            sales[i] = rng.randint(50, 500)

    # 반품: 보통 매출의 0~20%
    returns = np.zeros(n, dtype=int)
    for i in range(n):
        returns[i] = rng.randint(0, max(2, int(sales[i] * 0.2)))

    # 함정: returns가 sales보다 큰 행 4개 (비율 100% 초과)
    trap_idx = rng.choice(n, size=4, replace=False)
    for idx in trap_idx:
        returns[idx] = sales[idx] + rng.randint(10, 50)

    df = pd.DataFrame({
        "date": date,
        "category": category,
        "sales": sales,
        "returns": returns,
    })
    return df


# ================================================================
# 파일 3+4: t1_pivot_merge_hard.csv (300행) + t1_pivot_merge_sub.csv (50행)
# 출제 의도: 피벗테이블, merge 후 계산, merge 후 결측치 처리
# ================================================================
def make_pivot_merge():
    rng = np.random.RandomState(SEED + 2)

    # --- 서브 테이블: 고객 마스터 (50행) ---
    n_cust = 50
    sub_customer_ids = [f"CUST{i+1:03d}" for i in range(n_cust)]
    regions = rng.choice(["서울", "부산", "대구", "인천", "광주"], size=n_cust)
    grades = rng.choice(["Gold", "Silver", "Bronze"], size=n_cust,
                        p=[0.2, 0.3, 0.5])

    df_sub = pd.DataFrame({
        "customer_id": sub_customer_ids,
        "region": regions,
        "membership_grade": grades,
    })

    # --- 메인 테이블: 주문 (300행) ---
    n_order = 300
    order_id = [f"ORD{i+1:05d}" for i in range(n_order)]

    # 고객 ID: 서브 테이블에 있는 고객 중 선택 (295행)
    # 함정: 5행은 서브에 없는 고객 ID → merge 시 NaN 발생
    valid_customers = rng.choice(sub_customer_ids, size=n_order - 5)
    ghost_customers = [f"CUST{n_cust + j + 1:03d}" for j in range(5)]
    all_customers = np.concatenate([valid_customers, ghost_customers])
    rng.shuffle(all_customers)

    products = ["노트북", "마우스", "키보드", "모니터", "헤드셋"]
    product = rng.choice(products, size=n_order)

    # 금액: 제품별 가격대 다르게
    price_map = {"노트북": (800000, 2000000), "마우스": (10000, 80000),
                 "키보드": (30000, 150000), "모니터": (200000, 800000),
                 "헤드셋": (20000, 200000)}
    amount = np.array([
        rng.randint(*price_map[product[i]]) for i in range(n_order)
    ])

    # 날짜: 2024-01 ~ 2024-12
    base = pd.Timestamp("2024-01-01")
    order_date = [(base + pd.Timedelta(days=int(d))).strftime("%Y-%m-%d")
                  for d in rng.randint(0, 365, size=n_order)]

    df_main = pd.DataFrame({
        "order_id": order_id,
        "customer_id": all_customers,
        "product": product,
        "amount": amount,
        "order_date": order_date,
    })

    return df_main, df_sub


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
    # CSV 1: 사분위수 + 표준화
    df1 = make_quantile_standard()
    path1 = f"{OUTPUT_DIR}/t1_quantile_standard_easy.csv"
    df1.to_csv(path1, index=False, encoding="utf-8")
    print_summary("t1_quantile_standard_easy.csv", df1)
    print(f"  → 저장 완료: {path1}\n")

    # CSV 2: 비율 + 누적합
    df2 = make_ratio_cumsum()
    path2 = f"{OUTPUT_DIR}/t1_ratio_cumsum_mid.csv"
    df2.to_csv(path2, index=False, encoding="utf-8")
    print_summary("t1_ratio_cumsum_mid.csv", df2)
    print(f"  → 저장 완료: {path2}\n")

    # CSV 3+4: 피벗 + merge
    df_main, df_sub = make_pivot_merge()
    path3 = f"{OUTPUT_DIR}/t1_pivot_merge_hard.csv"
    path4 = f"{OUTPUT_DIR}/t1_pivot_merge_sub.csv"
    df_main.to_csv(path3, index=False, encoding="utf-8")
    df_sub.to_csv(path4, index=False, encoding="utf-8")
    print_summary("t1_pivot_merge_hard.csv", df_main)
    print_summary("t1_pivot_merge_sub.csv", df_sub)
    print(f"  → 저장 완료: {path3}")
    print(f"  → 저장 완료: {path4}\n")
