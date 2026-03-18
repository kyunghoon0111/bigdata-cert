# -*- coding: utf-8 -*-
"""
3유형 보강 연습용 소형 CSV 4개를 생성한다.
  1) t3_ols_regression_v1.csv      — OLS 회귀분석
  2) t3_logistic_v1.csv            — 로지스틱 회귀
  3) t3_correlation_v1.csv         — 상관분석 (pearsonr)
  4) t3_normality_nonparam_v1.csv  — 정규성·등분산·비모수 검정

생성 후 statsmodels / scipy로 분석을 실행하여 의도된 결과가 나오는지 검증한다.
"""

import numpy as np
import pandas as pd
from scipy import stats

SEED = 42
OUTPUT_DIR = "data/synthetic"


# ================================================================
# 파일 1: t3_ols_regression_v1.csv (100행)
# 설계: y = 2.5*x1 - 1.3*x2 + 0.8*x3 + noise
#   x1, x2 → 유의 (p < 0.05)
#   x3     → 비유의 (p > 0.05)
# 핵심: x3의 계수가 작고 noise가 크면 x3이 비유의하게 됨
# ================================================================
def make_ols_regression():
    rng = np.random.RandomState(SEED)

    x1 = rng.normal(10, 3, size=100)
    x2 = rng.normal(5, 2, size=100)
    x3 = rng.normal(8, 4, size=100)

    # noise를 크게 줘서 x3(계수 작음)이 비유의하게 만듦
    noise = rng.normal(0, 12, size=100)
    y = 2.5 * x1 - 1.3 * x2 + 0.2 * x3 + noise

    df = pd.DataFrame({
        "x1": x1.round(2),
        "x2": x2.round(2),
        "x3": x3.round(2),
        "y": y.round(2),
    })
    return df


# ================================================================
# 파일 2: t3_logistic_v1.csv (150행)
# 설계: age, income → purchased에 유의한 영향
#        gender     → purchased에 유의하지 않음
# ================================================================
def make_logistic():
    rng = np.random.RandomState(SEED)

    age = rng.randint(20, 60, size=150).astype(float)
    income = rng.normal(50000, 15000, size=150).round(0)
    gender = rng.choice([0, 1], size=150)

    # 로짓 모형: age와 income은 강한 효과, gender는 거의 없음
    z = (-6.0
         + 0.08 * age
         + 0.00005 * income
         + 0.01 * gender)  # gender 계수를 거의 0에 가깝게
    prob = 1 / (1 + np.exp(-z))
    purchased = (rng.random(150) < prob).astype(int)

    df = pd.DataFrame({
        "age": age.astype(int),
        "income": income.astype(int),
        "gender": gender,
        "purchased": purchased,
    })
    return df


# ================================================================
# 파일 3: t3_correlation_v1.csv (80행)
# 설계: study_hours <-> exam_score: 강한 양의 상관 (r > 0.7)
#        sleep_hours <-> exam_score: 약한 상관 (|r| < 0.3)
# ================================================================
def make_correlation():
    rng = np.random.RandomState(SEED)

    study_hours = rng.uniform(1, 10, size=80)

    # exam_score = study_hours * 8 + noise (강한 양의 상관)
    exam_score = study_hours * 8 + rng.normal(0, 5, size=80)
    exam_score = np.clip(exam_score, 0, 100).round(1)

    # sleep_hours: study_hours와 거의 독립적으로 생성
    sleep_hours = rng.uniform(4, 9, size=80).round(1)

    df = pd.DataFrame({
        "study_hours": study_hours.round(1),
        "sleep_hours": sleep_hours,
        "exam_score": exam_score,
    })
    return df


# ================================================================
# 파일 4: t3_normality_nonparam_v1.csv (100행)
# 설계: 그룹A — 정규분포 (shapiro p > 0.05)
#        그룹B — 비정규(지수분포 기반, 왜도 큼, shapiro p < 0.05)
#        두 그룹 중심 경향에 유의한 차이 있도록 설계
# ================================================================
def make_normality_nonparam():
    rng = np.random.RandomState(SEED)

    # 그룹A: 정규분포, 평균 50
    group_a = rng.normal(loc=50, scale=8, size=50).round(1)

    # 그룹B: 지수분포 기반 → 왜도 큼, 중심값을 높게 설정하여 차이 발생
    group_b = (rng.exponential(scale=10, size=50) + 55).round(1)

    df = pd.DataFrame({
        "group": ["A"] * 50 + ["B"] * 50,
        "value": np.concatenate([group_a, group_b]),
    })
    return df


# ================================================================
# 검증 및 실행
# ================================================================
if __name__ == "__main__":
    import statsmodels.api as sm

    # ── 파일 1: OLS 회귀분석 ──
    print("=" * 60)
    print("  파일 1: t3_ols_regression_v1.csv")
    print("=" * 60)

    df1 = make_ols_regression()
    path1 = f"{OUTPUT_DIR}/t3_ols_regression_v1.csv"
    df1.to_csv(path1, index=False, encoding="utf-8")
    print(f"  shape: {df1.shape}")

    X = sm.add_constant(df1[["x1", "x2", "x3"]])
    model = sm.OLS(df1["y"], X).fit()
    print(f"\n  R² = {model.rsquared:.4f}")
    print(f"  {'변수':<8} {'계수':>10} {'p-value':>10} {'유의여부':>8}")
    print(f"  {'-'*40}")
    for var in ["x1", "x2", "x3"]:
        coef = model.params[var]
        pval = model.pvalues[var]
        sig = "유의" if pval < 0.05 else "비유의"
        print(f"  {var:<8} {coef:>10.4f} {pval:>10.4f} {sig:>8}")

    # x3 비유의 확인
    assert model.pvalues["x3"] > 0.05, "x3이 유의하게 나옴 — 파라미터 조정 필요"
    assert model.pvalues["x1"] < 0.05, "x1이 비유의하게 나옴 — 파라미터 조정 필요"
    assert model.pvalues["x2"] < 0.05, "x2가 비유의하게 나옴 — 파라미터 조정 필요"
    print(f"\n  [OK] 검증 통과: x1, x2 유의 / x3 비유의")
    print(f"  → 저장 완료: {path1}\n")

    # ── 파일 2: 로지스틱 회귀 ──
    print("=" * 60)
    print("  파일 2: t3_logistic_v1.csv")
    print("=" * 60)

    df2 = make_logistic()
    path2 = f"{OUTPUT_DIR}/t3_logistic_v1.csv"
    df2.to_csv(path2, index=False, encoding="utf-8")
    print(f"  shape: {df2.shape}")
    print(f"  purchased 분포: {df2['purchased'].value_counts().to_dict()}")

    X = sm.add_constant(df2[["age", "income", "gender"]])
    logit_model = sm.Logit(df2["purchased"], X).fit(disp=0)
    print(f"\n  {'변수':<10} {'계수':>10} {'오즈비':>10} {'p-value':>10} {'유의여부':>8}")
    print(f"  {'-'*50}")
    for var in ["age", "income", "gender"]:
        coef = logit_model.params[var]
        odds = np.exp(coef)
        pval = logit_model.pvalues[var]
        sig = "유의" if pval < 0.05 else "비유의"
        print(f"  {var:<10} {coef:>10.4f} {odds:>10.4f} {pval:>10.4f} {sig:>8}")

    assert logit_model.pvalues["gender"] > 0.05, "gender가 유의하게 나옴 — 파라미터 조정 필요"
    assert logit_model.pvalues["age"] < 0.05, "age가 비유의하게 나옴 — 파라미터 조정 필요"
    assert logit_model.pvalues["income"] < 0.05, "income이 비유의하게 나옴 — 파라미터 조정 필요"
    print(f"\n  [OK] 검증 통과: age, income 유의 / gender 비유의")
    print(f"  → 저장 완료: {path2}\n")

    # ── 파일 3: 상관분석 ──
    print("=" * 60)
    print("  파일 3: t3_correlation_v1.csv")
    print("=" * 60)

    df3 = make_correlation()
    path3 = f"{OUTPUT_DIR}/t3_correlation_v1.csv"
    df3.to_csv(path3, index=False, encoding="utf-8")
    print(f"  shape: {df3.shape}")

    r1, p1 = stats.pearsonr(df3["study_hours"], df3["exam_score"])
    r2, p2 = stats.pearsonr(df3["sleep_hours"], df3["exam_score"])
    print(f"\n  study_hours <-> exam_score:  r = {r1:.4f},  p-value = {p1:.6f}")
    print(f"  sleep_hours <-> exam_score:  r = {r2:.4f},  p-value = {p2:.6f}")

    assert abs(r1) > 0.7, f"study↔exam 상관이 약함 (r={r1:.4f}) — 파라미터 조정 필요"
    assert abs(r2) < 0.3, f"sleep↔exam 상관이 강함 (r={r2:.4f}) — 파라미터 조정 필요"
    print(f"\n  [OK] 검증 통과: study<->exam 강한 양의 상관 / sleep<->exam 약한 상관")
    print(f"  → 저장 완료: {path3}\n")

    # ── 파일 4: 정규성·등분산·비모수 ──
    print("=" * 60)
    print("  파일 4: t3_normality_nonparam_v1.csv")
    print("=" * 60)

    df4 = make_normality_nonparam()
    path4 = f"{OUTPUT_DIR}/t3_normality_nonparam_v1.csv"
    df4.to_csv(path4, index=False, encoding="utf-8")
    print(f"  shape: {df4.shape}")

    group_a = df4[df4["group"] == "A"]["value"]
    group_b = df4[df4["group"] == "B"]["value"]

    # 정규성 검정 (Shapiro-Wilk)
    sha_a, sp_a = stats.shapiro(group_a)
    sha_b, sp_b = stats.shapiro(group_b)
    print(f"\n  [Shapiro-Wilk 정규성 검정]")
    print(f"  그룹A: W = {sha_a:.4f}, p-value = {sp_a:.4f}  → {'정규' if sp_a > 0.05 else '비정규'}")
    print(f"  그룹B: W = {sha_b:.4f}, p-value = {sp_b:.4f}  → {'정규' if sp_b > 0.05 else '비정규'}")

    # 등분산 검정 (Levene)
    lev_stat, lev_p = stats.levene(group_a, group_b)
    print(f"\n  [Levene 등분산 검정]")
    print(f"  statistic = {lev_stat:.4f}, p-value = {lev_p:.4f}")
    print(f"  → {'등분산' if lev_p > 0.05 else '이분산'}")

    # 비모수 검정 (Mann-Whitney U)
    u_stat, u_p = stats.mannwhitneyu(group_a, group_b, alternative="two-sided")
    print(f"\n  [Mann-Whitney U 검정]")
    print(f"  U-statistic = {u_stat:.4f}, p-value = {u_p:.6f}")
    decision = "기각 (유의한 차이)" if u_p < 0.05 else "채택 (유의하지 않음)"
    print(f"  귀무가설: {decision}")

    assert sp_a > 0.05, "그룹A가 비정규로 나옴 — 파라미터 조정 필요"
    assert sp_b < 0.05, "그룹B가 정규로 나옴 — 파라미터 조정 필요"
    assert u_p < 0.05, "두 그룹 차이가 비유의 — 파라미터 조정 필요"
    print(f"\n  [OK] 검증 통과: 그룹A 정규 / 그룹B 비정규 / Mann-Whitney 유의")
    print(f"  → 저장 완료: {path4}\n")

    # ── 전체 완료 ──
    print("=" * 60)
    print("  전체 완료: t3 보강 CSV 4개 생성")
    print("  - t3_ols_regression_v1.csv")
    print("  - t3_logistic_v1.csv")
    print("  - t3_correlation_v1.csv")
    print("  - t3_normality_nonparam_v1.csv")
    print("=" * 60)
