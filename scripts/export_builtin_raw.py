# -*- coding: utf-8 -*-
"""
sklearn 내장 데이터셋을 CSV로 내보내는 스크립트
- breast_cancer, diabetes 데이터셋 대상
"""

import pandas as pd
from sklearn.datasets import load_breast_cancer, load_diabetes


def export_dataset(loader, file_path, dataset_name):
    """데이터셋을 로드하여 CSV로 저장하고 요약 정보를 출력한다."""
    data = loader()
    df = pd.DataFrame(data.data, columns=data.feature_names)
    df["target"] = data.target

    df.to_csv(file_path, index=False, encoding="utf-8")

    # 요약 출력
    print(f"=== {dataset_name} ===")
    print(f"  저장 경로: {file_path}")
    print(f"  shape: {df.shape}")
    print(f"  컬럼 수: {df.shape[1]}")
    print(f"  결측치 수: {df.isnull().sum().sum()}")
    print()


if __name__ == "__main__":
    export_dataset(
        load_breast_cancer,
        "data/builtin/breast_cancer_raw.csv",
        "Breast Cancer",
    )
    export_dataset(
        load_diabetes,
        "data/builtin/diabetes_raw.csv",
        "Diabetes",
    )
    print("완료: builtin 데이터셋 CSV 내보내기 완료")
