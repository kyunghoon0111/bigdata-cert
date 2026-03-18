# -*- coding: utf-8 -*-
"""
3유형(통계 가설검정) 연습용 소형 CSV 4개를 생성한다.
  1) t3_ttest_independent_v1.csv — 독립표본 t-test
  2) t3_ttest_paired_v1.csv      — 대응표본 t-test
  3) t3_chi_square_v1.csv        — 카이제곱 독립성 검정
  4) t3_anova_v1.csv             — 일원분산분석 (ANOVA)

생성 후 scipy로 검정을 실행하여 p-value를 확인한다.
"""

import numpy as np
import pandas as pd
from scipy import stats

SEED = 42
np.random.seed(SEED)

OUTPUT_DIR = "data/synthetic"


# ================================================================
# 파일 1: t3_ttest_independent_v1.csv (100행)
# 의도된 검정 결과: 독립표본 t-test → 귀무가설 기각 (유의한 차이)
# ================================================================
def make_ttest_independent():
    rng = np.random.RandomState(SEED)

    # 그룹A: 평균 65, 그룹B: 평균 72 → 유의한 차이 발생
    score_a = rng.normal(loc=65, scale=8, size=50).round(1)
    score_b = rng.normal(loc=72, scale=8, size=50).round(1)

    df = pd.DataFrame({
        "group": ["A"] * 50 + ["B"] * 50,
        "score": np.concatenate([score_a, score_b]),
    })
    return df, score_a, score_b


# ================================================================
# 파일 2: t3_ttest_paired_v1.csv (50행)
# 의도된 검정 결과: 대응표본 t-test → 귀무가설 기각 (유의한 변화)
# ================================================================
def make_ttest_paired():
    rng = np.random.RandomState(SEED)

    # before 점수 생성 후, after = before + 양의 효과(평균 5점 상승)
    before = rng.normal(loc=50, scale=10, size=50).round(1)
    effect = rng.normal(loc=5, scale=3, size=50)  # 평균 5점 상승
    after = (before + effect).round(1)

    df = pd.DataFrame({
        "subject_id": [f"S{i+1:03d}" for i in range(50)],
        "before": before,
        "after": after,
    })
    return df, before, after


# ================================================================
# 파일 3: t3_chi_square_v1.csv (200행)
# 의도된 검정 결과: 카이제곱 독립성 검정 → 귀무가설 기각 (연관성 있음)
# ================================================================
def make_chi_square():
    rng = np.random.RandomState(SEED)
    n = 200

    # 성별에 따라 선호도 분포를 다르게 설정하여 연관성 부여
    # M: A선호 높음, F: C선호 높음
    genders = []
    preferences = []

    for _ in range(100):  # 남성 100명
        genders.append("M")
        preferences.append(rng.choice(["A", "B", "C"], p=[0.5, 0.3, 0.2]))

    for _ in range(100):  # 여성 100명
        genders.append("F")
        preferences.append(rng.choice(["A", "B", "C"], p=[0.2, 0.3, 0.5]))

    df = pd.DataFrame({
        "gender": genders,
        "preference": preferences,
    })
    return df


# ================================================================
# 파일 4: t3_anova_v1.csv (120행)
# 의도된 검정 결과: 일원분산분석 → 귀무가설 기각 (그룹 간 차이 있음)
# ================================================================
def make_anova():
    rng = np.random.RandomState(SEED)

    # 그룹A, B는 평균 50 / 그룹C만 평균 58 → C만 다름
    val_a = rng.normal(loc=50, scale=6, size=40).round(1)
    val_b = rng.normal(loc=50, scale=6, size=40).round(1)
    val_c = rng.normal(loc=58, scale=6, size=40).round(1)

    df = pd.DataFrame({
        "group": ["A"] * 40 + ["B"] * 40 + ["C"] * 40,
        "value": np.concatenate([val_a, val_b, val_c]),
    })
    return df, val_a, val_b, val_c


# ================================================================
# 검정 실행 및 결과 출력
# ================================================================
def print_test_result(test_name, stat_name, stat_val, p_val, alpha=0.05):
    """검정 결과를 포맷팅하여 출력한다."""
    decision = "기각 (유의함)" if p_val < alpha else "채택 (유의하지 않음)"
    print(f"  검정: {test_name}")
    print(f"  {stat_name} = {stat_val:.4f}")
    print(f"  p-value = {p_val:.6f}")
    print(f"  유의수준 α = {alpha}")
    print(f"  귀무가설: {decision}")


if __name__ == "__main__":
    # ── 파일 1: 독립표본 t-test ──
    df1, score_a, score_b = make_ttest_independent()
    path1 = f"{OUTPUT_DIR}/t3_ttest_independent_v1.csv"
    df1.to_csv(path1, index=False, encoding="utf-8")

    print("=" * 60)
    print(f"  t3_ttest_independent_v1.csv  (shape: {df1.shape})")
    print("=" * 60)
    t_stat, p_val = stats.ttest_ind(score_a, score_b)
    print_test_result("독립표본 t-test (ttest_ind)", "t-statistic", t_stat, p_val)
    print(f"  -> 저장 완료: {path1}\n")

    # ── 파일 2: 대응표본 t-test ──
    df2, before, after = make_ttest_paired()
    path2 = f"{OUTPUT_DIR}/t3_ttest_paired_v1.csv"
    df2.to_csv(path2, index=False, encoding="utf-8")

    print("=" * 60)
    print(f"  t3_ttest_paired_v1.csv  (shape: {df2.shape})")
    print("=" * 60)
    t_stat, p_val = stats.ttest_rel(before, after)
    print_test_result("대응표본 t-test (ttest_rel)", "t-statistic", t_stat, p_val)
    print(f"  -> 저장 완료: {path2}\n")

    # ── 파일 3: 카이제곱 독립성 검정 ──
    df3 = make_chi_square()
    path3 = f"{OUTPUT_DIR}/t3_chi_square_v1.csv"
    df3.to_csv(path3, index=False, encoding="utf-8")

    print("=" * 60)
    print(f"  t3_chi_square_v1.csv  (shape: {df3.shape})")
    print("=" * 60)
    contingency = pd.crosstab(df3["gender"], df3["preference"])
    print(f"\n  [교차표]")
    print(contingency.to_string().replace("\n", "\n  "))
    chi2, p_val, dof, _ = stats.chi2_contingency(contingency)
    print()
    print_test_result("카이제곱 독립성 검정 (chi2_contingency)", "chi2-statistic", chi2, p_val)
    print(f"  자유도(dof) = {dof}")
    print(f"  -> 저장 완료: {path3}\n")

    # ── 파일 4: 일원분산분석 ──
    df4, val_a, val_b, val_c = make_anova()
    path4 = f"{OUTPUT_DIR}/t3_anova_v1.csv"
    df4.to_csv(path4, index=False, encoding="utf-8")

    print("=" * 60)
    print(f"  t3_anova_v1.csv  (shape: {df4.shape})")
    print("=" * 60)
    f_stat, p_val = stats.f_oneway(val_a, val_b, val_c)
    print_test_result("일원분산분석 (f_oneway)", "F-statistic", f_stat, p_val)
    print(f"  -> 저장 완료: {path4}\n")

    print("=" * 60)
    print("  전체 완료: t3_*.csv 4개 생성")
    print("=" * 60)
