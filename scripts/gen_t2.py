"""
gen_t2.py
=========
빅데이터분석기사 실기 유형 2 (분류 / 회귀) 종합 노트북 생성기

생성 파일:
  - notebooks/T2-분류모델링.ipynb
  - notebooks/T2-회귀모델링.ipynb
"""

import json
import os

# ─────────────────────────────────────────────
# Helper Functions
# ─────────────────────────────────────────────

def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": [text]}


def code(text):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [text],
    }


def notebook(cells):
    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "version": "3.9.0"},
        },
        "cells": cells,
    }


def save(path, nb):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)
    print(f"[OK] {path}  ({len(nb['cells'])} cells)")


# =============================================================
#  T2-분류모델링.ipynb
# =============================================================

def build_classification_notebook():
    cells = []

    # ── Title ──────────────────────────────────────────────
    cells.append(md(
        "# 빅데이터분석기사 실기 - 유형 2 분류 완전정복\n\n"
        "| 항목 | 내용 |\n|---|---|\n"
        "| 문항 | 1문제 x 40점 |\n"
        "| 시간 배분 | 약 40분 |\n"
        "| 핵심 | 전처리 -> 모델 학습 -> **predict_proba** -> CSV 저장 |\n\n"
        "---\n\n"
        "## 구성\n"
        "- **PART A** : 분류 SOP 9단계 (학습)\n"
        "- **PART B** : 실전 연습 4문제 (문제 + 정답 접기)\n"
        "- **PART C** : 함정 정리 (Trap Card)"
    ))

    # ==============================================================
    # PART A : 분류 SOP 9단계
    # ==============================================================
    cells.append(md("---\n# PART A : 분류 SOP 9단계\n\n"
                     "아래 9단계를 **순서대로** 실행하면 어떤 분류 문제든 풀 수 있습니다.\n"
                     "데이터: `breast_cancer_raw.csv` (569행, 30 피처 + target)"))

    # ── Step 1 ─────────────────────────────────────────────
    cells.append(md("## Step 1. 데이터 로드 & 확인\n\n"
                     "- shape, dtypes, head, describe, isnull().sum()\n"
                     "- **target 분포** 반드시 확인 (불균형 여부)"))

    cells.append(code(
        "import pandas as pd\n"
        "import numpy as np\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n\n"
        "print('=== shape ===')\n"
        "print(df.shape)\n"
        "print('\\n=== dtypes ===')\n"
        "print(df.dtypes)\n"
        "print('\\n=== head ===')\n"
        "print(df.head(3))\n"
        "print('\\n=== describe ===')\n"
        "print(df.describe())\n"
        "print('\\n=== 결측치 ===')\n"
        "print(df.isnull().sum().sum(), '개')\n"
        "print('\\n=== target 분포 ===')\n"
        "print(df['target'].value_counts())\n"
        "print(df['target'].value_counts(normalize=True))"
    ))

    # ── Step 2 ─────────────────────────────────────────────
    cells.append(md("## Step 2. 전처리 - 불필요 컬럼 제거\n\n"
                     "- ID, 날짜, 비수치 범주형 등 모델에 넣으면 안 되는 컬럼 식별\n"
                     "- object 타입이 섞여 있으면 `pd.to_numeric(errors='coerce')`로 변환\n"
                     "- 깨끗한 원본에는 불필요 컬럼이 없으므로, dirty 데이터 예시도 함께 확인"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n\n"
        "# 깨끗한 데이터: 불필요 컬럼 없음\n"
        "print('컬럼 목록:', list(df.columns))\n"
        "print('object 타입 컬럼:', df.select_dtypes(include='object').columns.tolist())\n\n"
        "# ---- dirty 데이터 예시 ----\n"
        "df_dirty = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n"
        "print('\\n[dirty] shape:', df_dirty.shape)\n"
        "print('[dirty] 컬럼:', list(df_dirty.columns))\n"
        "print('[dirty] object 컬럼:', df_dirty.select_dtypes(include='object').columns.tolist())\n\n"
        "# 제거 대상: sample_id, radius_group, measurement_date\n"
        "drop_cols = ['sample_id', 'radius_group', 'measurement_date']\n"
        "df_dirty.drop(columns=[c for c in drop_cols if c in df_dirty.columns], inplace=True)\n\n"
        "# object -> numeric 변환\n"
        "for col in df_dirty.select_dtypes(include='object').columns:\n"
        "    df_dirty[col] = pd.to_numeric(df_dirty[col], errors='coerce')\n\n"
        "print('\\n[dirty] 변환 후 dtypes:')\n"
        "print(df_dirty.dtypes)"
    ))

    # ── Step 3 ─────────────────────────────────────────────
    cells.append(md("## Step 3. X/y 분리 & train/test 분할\n\n"
                     "- **분류에서는 반드시 `stratify=y`** (클래스 비율 유지)\n"
                     "- `random_state=42`, `test_size=0.3` (시험 조건 따르기)\n"
                     "- 시험에서 test_size가 주어지지 않으면 0.2~0.3 사용"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y  # 분류: stratify 필수!\n"
        ")\n\n"
        "print('X_train:', X_train.shape)\n"
        "print('X_test :', X_test.shape)\n"
        "print('y_train 분포:')\n"
        "print(y_train.value_counts(normalize=True))\n"
        "print('y_test 분포:')\n"
        "print(y_test.value_counts(normalize=True))"
    ))

    # ── Step 4 ─────────────────────────────────────────────
    cells.append(md("## Step 4. 결측치 처리\n\n"
                     "- **train 데이터의 중앙값(median)** 으로 train/test 모두 채우기\n"
                     "- 주의: test의 통계값으로 채우면 **Data Leakage** 발생\n"
                     "- 평균(mean)도 가능하지만 이상치에 강건한 중앙값 추천"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y\n"
        ")\n\n"
        "# 결측치 확인\n"
        "print('train 결측:', X_train.isnull().sum().sum())\n"
        "print('test  결측:', X_test.isnull().sum().sum())\n\n"
        "# train 중앙값 계산 -> train/test 모두 적용\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)   # train의 median 사용!\n\n"
        "print('\\n처리 후 train 결측:', X_train.isnull().sum().sum())\n"
        "print('처리 후 test  결측:', X_test.isnull().sum().sum())"
    ))

    # ── Step 5 ─────────────────────────────────────────────
    cells.append(md("## Step 5. 인코딩 (범주형 처리)\n\n"
                     "- 범주형(object) 컬럼이 있으면 **원-핫 인코딩** 적용\n"
                     "- `pd.get_dummies()` 사용 후, train/test 컬럼 일치 필수\n"
                     "- `reindex(columns=..., fill_value=0)` 패턴 암기\n"
                     "- breast_cancer_raw.csv는 모두 수치형이므로 패스 가능"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n\n"
        "# === 인코딩이 필요한 경우 패턴 ===\n"
        "# (예시용 가상 데이터)\n"
        "train_ex = pd.DataFrame({'color': ['red','blue','green','red'], 'size': [1,2,3,4]})\n"
        "test_ex  = pd.DataFrame({'color': ['blue','yellow'], 'size': [5,6]})\n\n"
        "# 원-핫 인코딩\n"
        "train_encoded = pd.get_dummies(train_ex)\n"
        "test_encoded  = pd.get_dummies(test_ex)\n\n"
        "# 컬럼 일치시키기 (train 기준)\n"
        "test_encoded = test_encoded.reindex(columns=train_encoded.columns, fill_value=0)\n\n"
        "print('train 컬럼:', list(train_encoded.columns))\n"
        "print('test  컬럼:', list(test_encoded.columns))\n"
        "print('\\ntrain:')\n"
        "print(train_encoded)\n"
        "print('\\ntest:')\n"
        "print(test_encoded)"
    ))

    # ── Step 6 ─────────────────────────────────────────────
    cells.append(md("## Step 6. 스케일링 (선택)\n\n"
                     "| 모델 | 스케일링 필요 |\n|---|---|\n"
                     "| RandomForest, GBM, DecisionTree | X (불필요) |\n"
                     "| LogisticRegression, SVM, KNN | O (필수) |\n\n"
                     "- `StandardScaler` : 평균=0, 표준편차=1로 변환\n"
                     "- **fit은 train에만**, transform은 train/test 모두"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.preprocessing import StandardScaler\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y\n"
        ")\n\n"
        "scaler = StandardScaler()\n"
        "X_train_scaled = pd.DataFrame(\n"
        "    scaler.fit_transform(X_train),       # fit + transform\n"
        "    columns=X_train.columns\n"
        ")\n"
        "X_test_scaled = pd.DataFrame(\n"
        "    scaler.transform(X_test),             # transform만!\n"
        "    columns=X_test.columns\n"
        ")\n\n"
        "print('train mean (approx 0):', X_train_scaled.mean().mean())\n"
        "print('train std  (approx 1):', X_train_scaled.std().mean())\n"
        "print('test  mean:', X_test_scaled.mean().mean())\n"
        "print('test  std :', X_test_scaled.std().mean())"
    ))

    # ── Step 7 ─────────────────────────────────────────────
    cells.append(md("## Step 7. 모델 학습\n\n"
                     "### 추천 모델 (안전 순서)\n"
                     "1. **RandomForestClassifier** - 기본, 가장 안전\n"
                     "2. **GradientBoostingClassifier** - 성능 좋음\n"
                     "3. **LogisticRegression** - 스케일링 필수\n"
                     "4. **DecisionTreeClassifier** - 단순\n"
                     "5. **KNeighborsClassifier** - 스케일링 필수\n"
                     "6. **XGBClassifier** - 설치 여부 확인 필요\n\n"
                     "- 불균형 데이터: `class_weight='balanced'` 사용\n"
                     "- 시험에서는 RF나 GBM 하나만 써도 충분"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\n"
        "from sklearn.linear_model import LogisticRegression\n"
        "from sklearn.tree import DecisionTreeClassifier\n"
        "from sklearn.neighbors import KNeighborsClassifier\n"
        "from sklearn.preprocessing import StandardScaler\n"
        "from sklearn.metrics import roc_auc_score\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y\n"
        ")\n\n"
        "# 결측치 처리\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)\n\n"
        "# 스케일링 (LR, KNN용)\n"
        "scaler = StandardScaler()\n"
        "X_tr_sc = pd.DataFrame(scaler.fit_transform(X_train), columns=X_train.columns)\n"
        "X_te_sc = pd.DataFrame(scaler.transform(X_test), columns=X_test.columns)\n\n"
        "models = {\n"
        "    'RandomForest': RandomForestClassifier(n_estimators=200, random_state=42),\n"
        "    'GradientBoosting': GradientBoostingClassifier(n_estimators=200, random_state=42),\n"
        "    'LogisticRegression': LogisticRegression(max_iter=1000, random_state=42),\n"
        "    'DecisionTree': DecisionTreeClassifier(random_state=42),\n"
        "    'KNN': KNeighborsClassifier(),\n"
        "}\n\n"
        "# XGBoost (설치 여부 확인)\n"
        "try:\n"
        "    from xgboost import XGBClassifier\n"
        "    models['XGBoost'] = XGBClassifier(\n"
        "        n_estimators=200, eval_metric='logloss',\n"
        "        use_label_encoder=False, random_state=42\n"
        "    )\n"
        "except ImportError:\n"
        "    print('XGBoost 미설치 - 건너뜀')\n\n"
        "print(f'{\"모델\":<22} {\"AUC\":>8}')\n"
        "print('-' * 32)\n"
        "for name, model in models.items():\n"
        "    # LR, KNN은 스케일링 데이터 사용\n"
        "    if name in ['LogisticRegression', 'KNN']:\n"
        "        model.fit(X_tr_sc, y_train)\n"
        "        proba = model.predict_proba(X_te_sc)[:, 1]\n"
        "    else:\n"
        "        model.fit(X_train, y_train)\n"
        "        proba = model.predict_proba(X_test)[:, 1]\n"
        "    auc = roc_auc_score(y_test, proba)\n"
        "    print(f'{name:<22} {auc:.4f}')"
    ))

    # ── Step 8 ─────────────────────────────────────────────
    cells.append(md("## Step 8. 예측 & 저장\n\n"
                     "- **분류에서 ROC AUC 제출 시: `predict_proba()[:,1]` 사용** (0~1 확률)\n"
                     "- `predict()`는 0/1 클래스 -> AUC 계산 불가!\n"
                     "- 저장 형식: `pd.DataFrame({'target': pred}).to_csv('result.csv', index=False)`\n"
                     "- **index=False 필수!**"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier\n"
        "from sklearn.metrics import roc_auc_score\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y\n"
        ")\n\n"
        "model = RandomForestClassifier(n_estimators=200, random_state=42)\n"
        "model.fit(X_train, y_train)\n\n"
        "# 핵심: predict_proba (확률값)\n"
        "pred_proba = model.predict_proba(X_test)[:, 1]   # 클래스 1의 확률\n"
        "pred_class = model.predict(X_test)                # 0 or 1\n\n"
        "print('predict_proba 예시:', pred_proba[:5])\n"
        "print('predict       예시:', pred_class[:5])\n"
        "print('\\nAUC (proba):', roc_auc_score(y_test, pred_proba))\n"
        "print('AUC (class):', roc_auc_score(y_test, pred_class), '<-- 낮음! 사용금지')\n\n"
        "# CSV 저장\n"
        "result = pd.DataFrame({'target': pred_proba})\n"
        "result.to_csv('./result_cls_step8.csv', index=False)\n"
        "print('\\n저장 완료:', result.shape)\n"
        "print(result.head())"
    ))

    # ── Step 9 ─────────────────────────────────────────────
    cells.append(md("## Step 9. 평가 & 검증\n\n"
                     "- **ROC AUC** : 제출용 핵심 지표\n"
                     "- Accuracy, F1, Precision, Recall : 이해용\n"
                     "- Confusion Matrix : 시각적 확인\n"
                     "- Feature Importances : 모델 해석\n\n"
                     "### 제출 전 체크리스트\n"
                     "1. shape이 맞는가? (행 수 = test 데이터 행 수)\n"
                     "2. 컬럼명이 맞는가? (target)\n"
                     "3. 값 범위가 [0, 1]인가? (확률값)"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier\n"
        "from sklearn.metrics import (\n"
        "    roc_auc_score, accuracy_score, f1_score,\n"
        "    precision_score, recall_score, confusion_matrix\n"
        ")\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y\n"
        ")\n\n"
        "model = RandomForestClassifier(n_estimators=200, random_state=42)\n"
        "model.fit(X_train, y_train)\n\n"
        "pred_proba = model.predict_proba(X_test)[:, 1]\n"
        "pred_class = model.predict(X_test)\n\n"
        "print('=== 평가 지표 ===')\n"
        "print(f'ROC AUC  : {roc_auc_score(y_test, pred_proba):.4f}')\n"
        "print(f'Accuracy : {accuracy_score(y_test, pred_class):.4f}')\n"
        "print(f'F1 Score : {f1_score(y_test, pred_class):.4f}')\n"
        "print(f'Precision: {precision_score(y_test, pred_class):.4f}')\n"
        "print(f'Recall   : {recall_score(y_test, pred_class):.4f}')\n\n"
        "print('\\n=== Confusion Matrix ===')\n"
        "cm = confusion_matrix(y_test, pred_class)\n"
        "print(cm)\n"
        "print(f'  TN={cm[0,0]}, FP={cm[0,1]}')\n"
        "print(f'  FN={cm[1,0]}, TP={cm[1,1]}')\n\n"
        "print('\\n=== Feature Importances (Top 10) ===')\n"
        "fi = pd.Series(model.feature_importances_, index=X_train.columns)\n"
        "fi_top = fi.sort_values(ascending=False).head(10)\n"
        "print(fi_top)\n\n"
        "# 제출 전 체크\n"
        "result = pd.read_csv('./result_cls_step8.csv')\n"
        "print('\\n=== 제출 전 체크 ===')\n"
        "print('shape:', result.shape)\n"
        "print('columns:', list(result.columns))\n"
        "print('min:', result['target'].min())\n"
        "print('max:', result['target'].max())"
    ))

    # ==============================================================
    # PART B : 실전 연습
    # ==============================================================
    cells.append(md("---\n# PART B : 실전 연습 (4문제)\n\n"
                     "각 문제는 **문제 -> 빈 코드셀 -> 정답(접기)** 구성입니다.\n"
                     "반드시 스스로 풀어본 후 정답을 확인하세요."))

    # ── Q1 (기본) ──────────────────────────────────────────
    cells.append(md("## Q1. [기본] breast_cancer_raw.csv 분류\n\n"
                     "### 문제\n"
                     "1. `breast_cancer_raw.csv`를 로드하세요.\n"
                     "2. target 컬럼을 y로, 나머지를 X로 분리하세요.\n"
                     "3. train/test 분할 (test_size=0.3, random_state=42, **stratify=y**)\n"
                     "4. RandomForestClassifier(n_estimators=100, random_state=42)로 학습\n"
                     "5. test 데이터에 대해 predict_proba로 예측\n"
                     "6. ROC AUC 출력\n"
                     "7. 결과를 `result_cls01.csv`로 저장 (컬럼명: target)"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier\n"
        "from sklearn.metrics import roc_auc_score\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n\n"
        "# YOUR CODE HERE\n"
    ))

    cells.append(md(
        "<details><summary>정답 보기</summary>\n\n"
        "```python\n"
        "import pandas as pd\n"
        "import numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier\n"
        "from sklearn.metrics import roc_auc_score\n\n"
        "df = pd.read_csv('../data/builtin/breast_cancer_raw.csv')\n\n"
        "# 1) X/y 분리\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n\n"
        "# 2) 분할 (stratify 필수!)\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y\n"
        ")\n\n"
        "# 3) 모델 학습\n"
        "model = RandomForestClassifier(n_estimators=100, random_state=42)\n"
        "model.fit(X_train, y_train)\n\n"
        "# 4) 예측 (predict_proba!)\n"
        "pred = model.predict_proba(X_test)[:, 1]\n\n"
        "# 5) AUC 출력\n"
        "print('AUC:', roc_auc_score(y_test, pred))\n\n"
        "# 6) 저장\n"
        "result = pd.DataFrame({'target': pred})\n"
        "result.to_csv('./result_cls01.csv', index=False)\n"
        "print('shape:', result.shape)\n"
        "```\n\n"
        "**해설**\n"
        "- 깨끗한 데이터이므로 전처리 불필요\n"
        "- `stratify=y`로 클래스 비율 유지\n"
        "- `predict_proba()[:,1]`로 확률값 추출 (AUC 평가용)\n"
        "- `index=False` 빠뜨리면 감점\n\n"
        "</details>"
    ))

    # ── Q2 (중급) ──────────────────────────────────────────
    cells.append(md("## Q2. [중급] breast_cancer_dirty 전처리 + 분류\n\n"
                     "### 문제\n"
                     "1. `t2_breast_cancer_dirty_v1.csv`를 로드하세요.\n"
                     "2. 불필요 컬럼(sample_id, radius_group, measurement_date) 제거\n"
                     "3. object 타입 컬럼을 pd.to_numeric(errors='coerce')로 변환\n"
                     "4. target 분리 후 train/test 분할 (test_size=0.3, random_state=42, stratify=y)\n"
                     "5. train 중앙값으로 결측치 처리 (train/test 모두)\n"
                     "6. RandomForestClassifier(n_estimators=200, random_state=42)로 학습\n"
                     "7. ROC AUC 출력 및 `result_cls02.csv` 저장"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier\n"
        "from sklearn.metrics import roc_auc_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n"
        "print('shape:', df.shape)\n"
        "print('columns:', list(df.columns))\n\n"
        "# YOUR CODE HERE\n"
    ))

    cells.append(md(
        "<details><summary>정답 보기</summary>\n\n"
        "```python\n"
        "import pandas as pd\n"
        "import numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier\n"
        "from sklearn.metrics import roc_auc_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n\n"
        "# 1) 불필요 컬럼 제거\n"
        "drop_cols = ['sample_id', 'radius_group', 'measurement_date']\n"
        "df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)\n\n"
        "# 2) object -> numeric 변환\n"
        "for col in df.select_dtypes(include='object').columns:\n"
        "    df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
        "# 3) X/y 분리\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n\n"
        "# 4) 분할\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y\n"
        ")\n\n"
        "# 5) 결측치 처리 (train median)\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)\n\n"
        "# 6) 모델 학습\n"
        "model = RandomForestClassifier(n_estimators=200, random_state=42)\n"
        "model.fit(X_train, y_train)\n\n"
        "# 7) 예측 & AUC\n"
        "pred = model.predict_proba(X_test)[:, 1]\n"
        "print('AUC:', roc_auc_score(y_test, pred))\n\n"
        "# 8) 저장\n"
        "result = pd.DataFrame({'target': pred})\n"
        "result.to_csv('./result_cls02.csv', index=False)\n"
        "print('shape:', result.shape)\n"
        "```\n\n"
        "**해설**\n"
        "- dirty 데이터 3종 세트: (1) 불필요 컬럼 제거 (2) 타입 변환 (3) 결측치 처리\n"
        "- `pd.to_numeric(errors='coerce')`는 변환 불가한 값을 NaN으로 만듦\n"
        "- 결측치는 반드시 train 통계로 채울 것 (Data Leakage 방지)\n\n"
        "</details>"
    ))

    # ── Q3 (심화) ──────────────────────────────────────────
    cells.append(md("## Q3. [심화] 다중 모델 비교 & 최고 모델 선택\n\n"
                     "### 문제\n"
                     "1. `t2_breast_cancer_dirty_v1.csv` 로드 및 전처리 (Q2와 동일)\n"
                     "2. 3가지 모델로 학습:\n"
                     "   - RandomForestClassifier(n_estimators=200, random_state=42)\n"
                     "   - GradientBoostingClassifier(n_estimators=200, random_state=42)\n"
                     "   - LogisticRegression(max_iter=1000, random_state=42) -- **스케일링 필수!**\n"
                     "3. 각 모델의 ROC AUC 출력\n"
                     "4. AUC가 가장 높은 모델의 예측을 `result_cls03.csv`로 저장"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\n"
        "from sklearn.linear_model import LogisticRegression\n"
        "from sklearn.preprocessing import StandardScaler\n"
        "from sklearn.metrics import roc_auc_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n\n"
        "# YOUR CODE HERE\n"
    ))

    cells.append(md(
        "<details><summary>정답 보기</summary>\n\n"
        "```python\n"
        "import pandas as pd\n"
        "import numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\n"
        "from sklearn.linear_model import LogisticRegression\n"
        "from sklearn.preprocessing import StandardScaler\n"
        "from sklearn.metrics import roc_auc_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n\n"
        "# 전처리\n"
        "drop_cols = ['sample_id', 'radius_group', 'measurement_date']\n"
        "df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)\n"
        "for col in df.select_dtypes(include='object').columns:\n"
        "    df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y\n"
        ")\n\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)\n\n"
        "# 스케일링 (LR용)\n"
        "scaler = StandardScaler()\n"
        "X_tr_sc = pd.DataFrame(scaler.fit_transform(X_train), columns=X_train.columns)\n"
        "X_te_sc = pd.DataFrame(scaler.transform(X_test), columns=X_test.columns)\n\n"
        "# 모델 학습 & 비교\n"
        "results = {}\n\n"
        "# RF\n"
        "rf = RandomForestClassifier(n_estimators=200, random_state=42)\n"
        "rf.fit(X_train, y_train)\n"
        "results['RF'] = {'model': rf, 'pred': rf.predict_proba(X_test)[:, 1]}\n\n"
        "# GBM\n"
        "gbm = GradientBoostingClassifier(n_estimators=200, random_state=42)\n"
        "gbm.fit(X_train, y_train)\n"
        "results['GBM'] = {'model': gbm, 'pred': gbm.predict_proba(X_test)[:, 1]}\n\n"
        "# LR (스케일링 데이터)\n"
        "lr = LogisticRegression(max_iter=1000, random_state=42)\n"
        "lr.fit(X_tr_sc, y_train)\n"
        "results['LR'] = {'model': lr, 'pred': lr.predict_proba(X_te_sc)[:, 1]}\n\n"
        "# AUC 비교\n"
        "best_name, best_auc = None, 0\n"
        "for name, r in results.items():\n"
        "    auc = roc_auc_score(y_test, r['pred'])\n"
        "    print(f'{name}: AUC = {auc:.4f}')\n"
        "    if auc > best_auc:\n"
        "        best_name, best_auc = name, auc\n\n"
        "print(f'\\n최고 모델: {best_name} (AUC={best_auc:.4f})')\n\n"
        "# 최고 모델로 저장\n"
        "best_pred = results[best_name]['pred']\n"
        "pd.DataFrame({'target': best_pred}).to_csv('./result_cls03.csv', index=False)\n"
        "print('저장 완료')\n"
        "```\n\n"
        "**해설**\n"
        "- LogisticRegression은 **반드시 스케일링** 후 사용 (안 하면 성능 급락 또는 수렴 실패)\n"
        "- RF, GBM은 스케일링 불필요 (트리 기반)\n"
        "- 실전에서는 가장 AUC 높은 모델을 선택하여 제출\n\n"
        "</details>"
    ))

    # ── Q4 (심화) ──────────────────────────────────────────
    cells.append(md("## Q4. [심화] 피처 중요도 Top5 + 임계값 비교\n\n"
                     "### 문제\n"
                     "1. `t2_breast_cancer_dirty_v1.csv` 로드 및 전처리\n"
                     "2. RandomForest로 학습 후 feature_importances_ 상위 5개 피처 확인\n"
                     "3. 상위 5개 피처만 사용하여 **재학습**\n"
                     "4. predict_proba 결과에 임계값 0.5(기본)와 0.3을 적용하여 각각의 F1 Score 비교\n"
                     "5. 확률값(predict_proba) 기준 AUC 출력\n"
                     "6. `result_cls04.csv` 저장"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier\n"
        "from sklearn.metrics import roc_auc_score, f1_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n\n"
        "# YOUR CODE HERE\n"
    ))

    cells.append(md(
        "<details><summary>정답 보기</summary>\n\n"
        "```python\n"
        "import pandas as pd\n"
        "import numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestClassifier\n"
        "from sklearn.metrics import roc_auc_score, f1_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_breast_cancer_dirty_v1.csv')\n\n"
        "# 전처리\n"
        "drop_cols = ['sample_id', 'radius_group', 'measurement_date']\n"
        "df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)\n"
        "for col in df.select_dtypes(include='object').columns:\n"
        "    df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42, stratify=y\n"
        ")\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)\n\n"
        "# 1) 전체 피처로 학습 -> 피처 중요도\n"
        "rf_full = RandomForestClassifier(n_estimators=200, random_state=42)\n"
        "rf_full.fit(X_train, y_train)\n\n"
        "fi = pd.Series(rf_full.feature_importances_, index=X_train.columns)\n"
        "top5 = fi.sort_values(ascending=False).head(5).index.tolist()\n"
        "print('Top 5 피처:', top5)\n\n"
        "# 2) Top5 피처만으로 재학습\n"
        "rf_top5 = RandomForestClassifier(n_estimators=200, random_state=42)\n"
        "rf_top5.fit(X_train[top5], y_train)\n"
        "pred = rf_top5.predict_proba(X_test[top5])[:, 1]\n\n"
        "# 3) 임계값 비교\n"
        "pred_05 = (pred >= 0.5).astype(int)\n"
        "pred_03 = (pred >= 0.3).astype(int)\n\n"
        "print(f'임계값 0.5 -> F1: {f1_score(y_test, pred_05):.4f}')\n"
        "print(f'임계값 0.3 -> F1: {f1_score(y_test, pred_03):.4f}')\n\n"
        "# 4) AUC (확률값 기준)\n"
        "print(f'AUC: {roc_auc_score(y_test, pred):.4f}')\n\n"
        "# 5) 저장 (확률값)\n"
        "pd.DataFrame({'target': pred}).to_csv('./result_cls04.csv', index=False)\n"
        "print('저장 완료')\n"
        "```\n\n"
        "**해설**\n"
        "- feature_importances_ 로 중요 피처를 선별하면 노이즈 감소 효과\n"
        "- 임계값(threshold)을 낮추면 Recall 증가, Precision 감소\n"
        "- 시험에서는 확률값 그대로 제출 (임계값 적용 X)\n"
        "- AUC는 임계값과 무관 (확률 기반 지표)\n\n"
        "</details>"
    ))

    # ==============================================================
    # PART C : 함정 정리
    # ==============================================================
    cells.append(md("---\n# PART C : 분류 함정 정리 (Trap Card)\n\n"
                     "시험에서 자주 실수하는 포인트를 정리합니다."))

    cells.append(md(
        "### 1. predict vs predict_proba 혼동\n"
        "- `predict()` : 0 또는 1 (클래스 라벨)\n"
        "- `predict_proba()[:,1]` : 0.0~1.0 (확률값)\n"
        "- **ROC AUC 제출 시 반드시 predict_proba 사용!**\n"
        "- predict로 AUC 계산하면 점수 급락\n\n"
        "### 2. stratify 빠뜨림\n"
        "- 분류에서 `train_test_split(..., stratify=y)` 필수\n"
        "- 빠뜨리면 클래스 비율이 깨져 성능 불안정\n\n"
        "### 3. Data Leakage (데이터 누수)\n"
        "- 결측치 처리: **train의 median/mean** 으로 train+test 모두 채우기\n"
        "- 스케일링: **train에 fit** -> train+test transform\n"
        "- test 통계를 사용하면 미래 정보 유출!\n\n"
        "### 4. to_csv에서 index=False 누락\n"
        "- `df.to_csv('result.csv', index=False)` 필수\n"
        "- 빠뜨리면 Unnamed 컬럼 추가되어 채점 오류\n\n"
        "### 5. 컬럼명 불일치\n"
        "- 문제에서 요구하는 컬럼명 정확히 사용 (예: 'target', 'pred')\n"
        "- 대소문자 주의\n\n"
        "### 6. object 타입 수치 변환 안 함\n"
        "- dirty 데이터에서 object 타입 컬럼에 숫자가 섞여 있음\n"
        "- `pd.to_numeric(col, errors='coerce')`로 변환 필수\n"
        "- 안 하면 모델 학습 시 오류 발생\n\n"
        "### 7. 불필요 컬럼 제거 안 함\n"
        "- ID, 날짜 등 무의미한 컬럼은 제거\n"
        "- 넣으면 모델 성능 저하 + 오류 가능\n\n"
        "### 8. class_weight 미사용 (불균형 데이터)\n"
        "- target 비율이 극단적이면 `class_weight='balanced'` 사용 고려\n"
        "- 단, breast_cancer는 비교적 균형 -> 불필요"
    ))

    cells.append(md("---\n**이 노트북을 3번 이상 반복하면 분류 문제는 완벽합니다!**"))

    return cells


# =============================================================
#  T2-회귀모델링.ipynb
# =============================================================

def build_regression_notebook():
    cells = []

    # ── Title ──────────────────────────────────────────────
    cells.append(md(
        "# 빅데이터분석기사 실기 - 유형 2 회귀 완전정복\n\n"
        "| 항목 | 내용 |\n|---|---|\n"
        "| 문항 | 1문제 x 40점 |\n"
        "| 시간 배분 | 약 40분 |\n"
        "| 핵심 | 전처리 -> 모델 학습 -> **predict** -> CSV 저장 |\n\n"
        "---\n\n"
        "## 구성\n"
        "- **PART A** : 회귀 SOP 9단계 (학습)\n"
        "- **PART B** : 실전 연습 4문제 (문제 + 정답 접기)\n"
        "- **PART C** : 함정 정리 (Trap Card)"
    ))

    # ==============================================================
    # PART A : 회귀 SOP 9단계
    # ==============================================================
    cells.append(md("---\n# PART A : 회귀 SOP 9단계\n\n"
                     "아래 9단계를 **순서대로** 실행하면 어떤 회귀 문제든 풀 수 있습니다.\n"
                     "데이터: `diabetes_raw.csv` (442행, 10 피처 + target)"))

    # ── Step 1 ─────────────────────────────────────────────
    cells.append(md("## Step 1. 데이터 로드 & 확인\n\n"
                     "- shape, dtypes, head, describe, isnull().sum()\n"
                     "- **target 분포** 확인 (연속형 -> 히스토그램, 평균/중앙값)"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n\n"
        "print('=== shape ===')\n"
        "print(df.shape)\n"
        "print('\\n=== dtypes ===')\n"
        "print(df.dtypes)\n"
        "print('\\n=== head ===')\n"
        "print(df.head(3))\n"
        "print('\\n=== describe ===')\n"
        "print(df.describe())\n"
        "print('\\n=== 결측치 ===')\n"
        "print(df.isnull().sum().sum(), '개')\n"
        "print('\\n=== target 통계 ===')\n"
        "print(f'mean: {df[\"target\"].mean():.2f}')\n"
        "print(f'median: {df[\"target\"].median():.2f}')\n"
        "print(f'min: {df[\"target\"].min()}, max: {df[\"target\"].max()}')"
    ))

    # ── Step 2 ─────────────────────────────────────────────
    cells.append(md("## Step 2. 전처리 - 불필요 컬럼 제거\n\n"
                     "- ID, 날짜, 비수치 범주형 컬럼 식별 및 제거\n"
                     "- pd.to_numeric(errors='coerce') for 타입 혼합"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n\n"
        "# 깨끗한 데이터: 불필요 컬럼 없음\n"
        "print('컬럼 목록:', list(df.columns))\n"
        "print('object 타입 컬럼:', df.select_dtypes(include='object').columns.tolist())\n\n"
        "# ---- dirty 데이터 예시 ----\n"
        "df_dirty = pd.read_csv('../data/synthetic/t2_diabetes_dirty_v1.csv')\n"
        "print('\\n[dirty] shape:', df_dirty.shape)\n"
        "print('[dirty] 컬럼:', list(df_dirty.columns))\n"
        "print('[dirty] object 컬럼:', df_dirty.select_dtypes(include='object').columns.tolist())\n\n"
        "# 제거 대상: patient_id, bmi_group, visit_date\n"
        "drop_cols = ['patient_id', 'bmi_group', 'visit_date']\n"
        "df_dirty.drop(columns=[c for c in drop_cols if c in df_dirty.columns], inplace=True)\n\n"
        "# object -> numeric 변환\n"
        "for col in df_dirty.select_dtypes(include='object').columns:\n"
        "    df_dirty[col] = pd.to_numeric(df_dirty[col], errors='coerce')\n\n"
        "print('\\n[dirty] 변환 후 dtypes:')\n"
        "print(df_dirty.dtypes)"
    ))

    # ── Step 3 ─────────────────────────────────────────────
    cells.append(md("## Step 3. X/y 분리 & train/test 분할\n\n"
                     "- **회귀에서는 stratify 사용하지 않음** (연속형이므로)\n"
                     "- `random_state=42`, `test_size=0.3`"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42   # 회귀: stratify 없음!\n"
        ")\n\n"
        "print('X_train:', X_train.shape)\n"
        "print('X_test :', X_test.shape)\n"
        "print('y_train mean:', y_train.mean())\n"
        "print('y_test  mean:', y_test.mean())"
    ))

    # ── Step 4 ─────────────────────────────────────────────
    cells.append(md("## Step 4. 결측치 처리\n\n"
                     "- **train 데이터의 중앙값(median)** 으로 train/test 모두 채우기\n"
                     "- Data Leakage 방지 원칙은 분류와 동일"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "# 결측치 확인\n"
        "print('train 결측:', X_train.isnull().sum().sum())\n"
        "print('test  결측:', X_test.isnull().sum().sum())\n\n"
        "# train 중앙값 -> 모두 적용\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)\n\n"
        "print('\\n처리 후 train 결측:', X_train.isnull().sum().sum())\n"
        "print('처리 후 test  결측:', X_test.isnull().sum().sum())"
    ))

    # ── Step 5 ─────────────────────────────────────────────
    cells.append(md("## Step 5. 인코딩 (범주형 처리)\n\n"
                     "- 분류와 동일한 패턴\n"
                     "- `pd.get_dummies()` + `reindex(columns=..., fill_value=0)`\n"
                     "- diabetes 데이터는 모두 수치형이므로 패스 가능"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n\n"
        "# === 인코딩이 필요한 경우 패턴 (분류와 동일) ===\n"
        "train_ex = pd.DataFrame({'color': ['red','blue','green','red'], 'val': [1,2,3,4]})\n"
        "test_ex  = pd.DataFrame({'color': ['blue','yellow'], 'val': [5,6]})\n\n"
        "train_encoded = pd.get_dummies(train_ex)\n"
        "test_encoded  = pd.get_dummies(test_ex)\n\n"
        "# 컬럼 일치 (train 기준)\n"
        "test_encoded = test_encoded.reindex(columns=train_encoded.columns, fill_value=0)\n\n"
        "print('train 컬럼:', list(train_encoded.columns))\n"
        "print('test  컬럼:', list(test_encoded.columns))"
    ))

    # ── Step 6 ─────────────────────────────────────────────
    cells.append(md("## Step 6. 스케일링 (선택)\n\n"
                     "| 모델 | 스케일링 필요 |\n|---|---|\n"
                     "| RandomForest, GBM, DecisionTree | X (불필요) |\n"
                     "| LinearRegression, Ridge, Lasso, SVR, KNN | O (필수/권장) |\n\n"
                     "- `StandardScaler` : fit on train, transform on both"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.preprocessing import StandardScaler\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "scaler = StandardScaler()\n"
        "X_train_scaled = pd.DataFrame(\n"
        "    scaler.fit_transform(X_train),\n"
        "    columns=X_train.columns\n"
        ")\n"
        "X_test_scaled = pd.DataFrame(\n"
        "    scaler.transform(X_test),\n"
        "    columns=X_test.columns\n"
        ")\n\n"
        "print('train mean (approx 0):', X_train_scaled.mean().mean())\n"
        "print('train std  (approx 1):', X_train_scaled.std().mean())"
    ))

    # ── Step 7 ─────────────────────────────────────────────
    cells.append(md("## Step 7. 모델 학습\n\n"
                     "### 추천 모델 (안전 순서)\n"
                     "1. **RandomForestRegressor** - 기본, 가장 안전\n"
                     "2. **GradientBoostingRegressor** - 성능 좋음\n"
                     "3. **LinearRegression** - 가장 단순 (스케일링 권장)\n"
                     "4. **Ridge** - L2 규제 (스케일링 필수)\n"
                     "5. **Lasso** - L1 규제 (스케일링 필수)\n"
                     "6. **XGBRegressor** - 설치 여부 확인 필요\n\n"
                     "- 시험에서는 RF나 GBM 하나만 써도 충분"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor\n"
        "from sklearn.linear_model import LinearRegression, Ridge, Lasso\n"
        "from sklearn.preprocessing import StandardScaler\n"
        "from sklearn.metrics import mean_squared_error, r2_score\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "# 결측치 처리\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)\n\n"
        "# 스케일링 (LR, Ridge, Lasso용)\n"
        "scaler = StandardScaler()\n"
        "X_tr_sc = pd.DataFrame(scaler.fit_transform(X_train), columns=X_train.columns)\n"
        "X_te_sc = pd.DataFrame(scaler.transform(X_test), columns=X_test.columns)\n\n"
        "models = {\n"
        "    'RandomForest': (RandomForestRegressor(n_estimators=200, random_state=42), False),\n"
        "    'GradientBoosting': (GradientBoostingRegressor(n_estimators=200, random_state=42), False),\n"
        "    'LinearRegression': (LinearRegression(), True),\n"
        "    'Ridge': (Ridge(alpha=1.0, random_state=42), True),\n"
        "    'Lasso': (Lasso(alpha=1.0, random_state=42), True),\n"
        "}\n\n"
        "# XGBoost\n"
        "try:\n"
        "    from xgboost import XGBRegressor\n"
        "    models['XGBoost'] = (XGBRegressor(n_estimators=200, random_state=42), False)\n"
        "except ImportError:\n"
        "    print('XGBoost 미설치 - 건너뜀')\n\n"
        "print(f'{\"모델\":<22} {\"RMSE\":>10} {\"R2\":>10}')\n"
        "print('-' * 44)\n"
        "for name, (model, use_scaled) in models.items():\n"
        "    if use_scaled:\n"
        "        model.fit(X_tr_sc, y_train)\n"
        "        pred = model.predict(X_te_sc)\n"
        "    else:\n"
        "        model.fit(X_train, y_train)\n"
        "        pred = model.predict(X_test)\n"
        "    rmse = np.sqrt(mean_squared_error(y_test, pred))\n"
        "    r2 = r2_score(y_test, pred)\n"
        "    print(f'{name:<22} {rmse:>10.4f} {r2:>10.4f}')"
    ))

    # ── Step 8 ─────────────────────────────────────────────
    cells.append(md("## Step 8. 예측 & 저장\n\n"
                     "- **회귀에서는 `predict()` 사용** (NOT predict_proba!)\n"
                     "- predict()가 연속값을 바로 반환\n"
                     "- 저장 형식: `pd.DataFrame({'target': pred}).to_csv('result.csv', index=False)`"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestRegressor\n"
        "from sklearn.metrics import mean_squared_error\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "model = RandomForestRegressor(n_estimators=200, random_state=42)\n"
        "model.fit(X_train, y_train)\n\n"
        "# 회귀: predict() 사용\n"
        "pred = model.predict(X_test)\n\n"
        "print('예측값 예시:', pred[:5])\n"
        "print('실제값 예시:', y_test.values[:5])\n"
        "print(f'RMSE: {np.sqrt(mean_squared_error(y_test, pred)):.4f}')\n\n"
        "# CSV 저장\n"
        "result = pd.DataFrame({'target': pred})\n"
        "result.to_csv('./result_reg_step8.csv', index=False)\n"
        "print('\\n저장 완료:', result.shape)\n"
        "print(result.head())"
    ))

    # ── Step 9 ─────────────────────────────────────────────
    cells.append(md("## Step 9. 평가 & 검증\n\n"
                     "### 회귀 평가 지표\n"
                     "- **RMSE** : `np.sqrt(mean_squared_error(y_true, y_pred))` (낮을수록 좋음)\n"
                     "- **MAE** : `mean_absolute_error(y_true, y_pred)` (낮을수록 좋음)\n"
                     "- **R2** : `r2_score(y_true, y_pred)` (1에 가까울수록 좋음)\n"
                     "- **MAPE** : 평균 절대 백분율 오차\n\n"
                     "### 제출 전 체크리스트\n"
                     "1. shape이 맞는가?\n"
                     "2. 컬럼명이 맞는가?\n"
                     "3. 값이 연속형인가? (0/1이 아닌 실수값)"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestRegressor\n"
        "from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "model = RandomForestRegressor(n_estimators=200, random_state=42)\n"
        "model.fit(X_train, y_train)\n"
        "pred = model.predict(X_test)\n\n"
        "# 평가 지표\n"
        "rmse = np.sqrt(mean_squared_error(y_test, pred))\n"
        "mae  = mean_absolute_error(y_test, pred)\n"
        "r2   = r2_score(y_test, pred)\n"
        "# MAPE (0 방지)\n"
        "mape = np.mean(np.abs((y_test - pred) / (y_test + 1e-8))) * 100\n\n"
        "print('=== 회귀 평가 지표 ===')\n"
        "print(f'RMSE : {rmse:.4f}')\n"
        "print(f'MAE  : {mae:.4f}')\n"
        "print(f'R2   : {r2:.4f}')\n"
        "print(f'MAPE : {mape:.2f}%')\n\n"
        "# Feature Importances\n"
        "print('\\n=== Feature Importances (Top 10) ===')\n"
        "fi = pd.Series(model.feature_importances_, index=X_train.columns)\n"
        "fi_top = fi.sort_values(ascending=False).head(10)\n"
        "print(fi_top)\n\n"
        "# 제출 전 체크\n"
        "result = pd.read_csv('./result_reg_step8.csv')\n"
        "print('\\n=== 제출 전 체크 ===')\n"
        "print('shape:', result.shape)\n"
        "print('columns:', list(result.columns))\n"
        "print('min:', result['target'].min())\n"
        "print('max:', result['target'].max())\n"
        "print('mean:', result['target'].mean())"
    ))

    # ==============================================================
    # PART B : 실전 연습
    # ==============================================================
    cells.append(md("---\n# PART B : 실전 연습 (4문제)\n\n"
                     "각 문제는 **문제 -> 빈 코드셀 -> 정답(접기)** 구성입니다."))

    # ── Q1 (기본) ──────────────────────────────────────────
    cells.append(md("## Q1. [기본] diabetes_raw.csv 회귀\n\n"
                     "### 문제\n"
                     "1. `diabetes_raw.csv`를 로드하세요.\n"
                     "2. target 컬럼을 y로, 나머지를 X로 분리하세요.\n"
                     "3. train/test 분할 (test_size=0.3, random_state=42, **stratify 없음**)\n"
                     "4. RandomForestRegressor(n_estimators=100, random_state=42)로 학습\n"
                     "5. test 데이터에 대해 predict로 예측\n"
                     "6. RMSE 출력\n"
                     "7. 결과를 `result_reg01.csv`로 저장 (컬럼명: target)"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestRegressor\n"
        "from sklearn.metrics import mean_squared_error\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n\n"
        "# YOUR CODE HERE\n"
    ))

    cells.append(md(
        "<details><summary>정답 보기</summary>\n\n"
        "```python\n"
        "import pandas as pd\n"
        "import numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestRegressor\n"
        "from sklearn.metrics import mean_squared_error\n\n"
        "df = pd.read_csv('../data/builtin/diabetes_raw.csv')\n\n"
        "# 1) X/y 분리\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n\n"
        "# 2) 분할 (회귀: stratify 없음!)\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "# 3) 모델 학습\n"
        "model = RandomForestRegressor(n_estimators=100, random_state=42)\n"
        "model.fit(X_train, y_train)\n\n"
        "# 4) 예측 (predict!)\n"
        "pred = model.predict(X_test)\n\n"
        "# 5) RMSE 출력\n"
        "rmse = np.sqrt(mean_squared_error(y_test, pred))\n"
        "print(f'RMSE: {rmse:.4f}')\n\n"
        "# 6) 저장\n"
        "result = pd.DataFrame({'target': pred})\n"
        "result.to_csv('./result_reg01.csv', index=False)\n"
        "print('shape:', result.shape)\n"
        "```\n\n"
        "**해설**\n"
        "- 회귀는 stratify 사용하지 않음 (연속형 target)\n"
        "- `predict()` 사용 (NOT predict_proba)\n"
        "- RMSE = `np.sqrt(mean_squared_error(...))`\n\n"
        "</details>"
    ))

    # ── Q2 (중급) ──────────────────────────────────────────
    cells.append(md("## Q2. [중급] diabetes_dirty 전처리 + 회귀\n\n"
                     "### 문제\n"
                     "1. `t2_diabetes_dirty_v1.csv`를 로드하세요.\n"
                     "2. 불필요 컬럼(patient_id, bmi_group, visit_date) 제거\n"
                     "3. object 타입 컬럼을 pd.to_numeric(errors='coerce')로 변환\n"
                     "4. target 분리 후 train/test 분할 (test_size=0.3, random_state=42)\n"
                     "5. train 중앙값으로 결측치 처리 (train/test 모두)\n"
                     "6. RandomForestRegressor(n_estimators=200, random_state=42)로 학습\n"
                     "7. RMSE 출력 및 `result_reg02.csv` 저장"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestRegressor\n"
        "from sklearn.metrics import mean_squared_error\n\n"
        "df = pd.read_csv('../data/synthetic/t2_diabetes_dirty_v1.csv')\n"
        "print('shape:', df.shape)\n"
        "print('columns:', list(df.columns))\n\n"
        "# YOUR CODE HERE\n"
    ))

    cells.append(md(
        "<details><summary>정답 보기</summary>\n\n"
        "```python\n"
        "import pandas as pd\n"
        "import numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestRegressor\n"
        "from sklearn.metrics import mean_squared_error\n\n"
        "df = pd.read_csv('../data/synthetic/t2_diabetes_dirty_v1.csv')\n\n"
        "# 1) 불필요 컬럼 제거\n"
        "drop_cols = ['patient_id', 'bmi_group', 'visit_date']\n"
        "df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)\n\n"
        "# 2) object -> numeric\n"
        "for col in df.select_dtypes(include='object').columns:\n"
        "    df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
        "# 3) X/y 분리\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n\n"
        "# 4) 분할 (회귀: stratify 없음)\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "# 5) 결측치 처리\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)\n\n"
        "# 6) 모델 학습\n"
        "model = RandomForestRegressor(n_estimators=200, random_state=42)\n"
        "model.fit(X_train, y_train)\n\n"
        "# 7) 예측 & RMSE\n"
        "pred = model.predict(X_test)\n"
        "rmse = np.sqrt(mean_squared_error(y_test, pred))\n"
        "print(f'RMSE: {rmse:.4f}')\n\n"
        "# 8) 저장\n"
        "pd.DataFrame({'target': pred}).to_csv('./result_reg02.csv', index=False)\n"
        "print('저장 완료')\n"
        "```\n\n"
        "**해설**\n"
        "- dirty 데이터 처리 3종 세트: 컬럼 제거 -> 타입 변환 -> 결측치 처리\n"
        "- 회귀에서 stratify 쓰면 오류 발생 (연속형은 층화추출 불가)\n"
        "- train median으로 test까지 채우는 것이 핵심\n\n"
        "</details>"
    ))

    # ── Q3 (심화) ──────────────────────────────────────────
    cells.append(md("## Q3. [심화] 다중 모델 비교 (RF, GBM, LR, Ridge)\n\n"
                     "### 문제\n"
                     "1. `t2_diabetes_dirty_v1.csv` 로드 및 전처리 (Q2와 동일)\n"
                     "2. 4가지 모델로 학습:\n"
                     "   - RandomForestRegressor(n_estimators=200, random_state=42)\n"
                     "   - GradientBoostingRegressor(n_estimators=200, random_state=42)\n"
                     "   - LinearRegression() -- **스케일링 권장**\n"
                     "   - Ridge(alpha=1.0, random_state=42) -- **스케일링 필수**\n"
                     "3. 각 모델의 RMSE, R2 출력\n"
                     "4. RMSE가 가장 낮은 모델의 예측을 `result_reg03.csv`로 저장"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor\n"
        "from sklearn.linear_model import LinearRegression, Ridge\n"
        "from sklearn.preprocessing import StandardScaler\n"
        "from sklearn.metrics import mean_squared_error, r2_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_diabetes_dirty_v1.csv')\n\n"
        "# YOUR CODE HERE\n"
    ))

    cells.append(md(
        "<details><summary>정답 보기</summary>\n\n"
        "```python\n"
        "import pandas as pd\n"
        "import numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor\n"
        "from sklearn.linear_model import LinearRegression, Ridge\n"
        "from sklearn.preprocessing import StandardScaler\n"
        "from sklearn.metrics import mean_squared_error, r2_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_diabetes_dirty_v1.csv')\n\n"
        "# 전처리\n"
        "drop_cols = ['patient_id', 'bmi_group', 'visit_date']\n"
        "df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)\n"
        "for col in df.select_dtypes(include='object').columns:\n"
        "    df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)\n\n"
        "# 스케일링 (LR, Ridge용)\n"
        "scaler = StandardScaler()\n"
        "X_tr_sc = pd.DataFrame(scaler.fit_transform(X_train), columns=X_train.columns)\n"
        "X_te_sc = pd.DataFrame(scaler.transform(X_test), columns=X_test.columns)\n\n"
        "# 모델 학습 & 비교\n"
        "models = {\n"
        "    'RF': (RandomForestRegressor(n_estimators=200, random_state=42), False),\n"
        "    'GBM': (GradientBoostingRegressor(n_estimators=200, random_state=42), False),\n"
        "    'LR': (LinearRegression(), True),\n"
        "    'Ridge': (Ridge(alpha=1.0, random_state=42), True),\n"
        "}\n\n"
        "results = {}\n"
        "best_name, best_rmse = None, float('inf')\n\n"
        "for name, (model, use_scaled) in models.items():\n"
        "    if use_scaled:\n"
        "        model.fit(X_tr_sc, y_train)\n"
        "        pred = model.predict(X_te_sc)\n"
        "    else:\n"
        "        model.fit(X_train, y_train)\n"
        "        pred = model.predict(X_test)\n"
        "    rmse = np.sqrt(mean_squared_error(y_test, pred))\n"
        "    r2 = r2_score(y_test, pred)\n"
        "    results[name] = pred\n"
        "    print(f'{name:<8} RMSE={rmse:.4f}  R2={r2:.4f}')\n"
        "    if rmse < best_rmse:\n"
        "        best_name, best_rmse = name, rmse\n\n"
        "print(f'\\n최고 모델: {best_name} (RMSE={best_rmse:.4f})')\n\n"
        "pd.DataFrame({'target': results[best_name]}).to_csv('./result_reg03.csv', index=False)\n"
        "print('저장 완료')\n"
        "```\n\n"
        "**해설**\n"
        "- LinearRegression, Ridge는 스케일링된 데이터 사용\n"
        "- RF, GBM은 원본 데이터 사용 (트리 기반)\n"
        "- RMSE가 낮을수록 좋은 모델\n"
        "- 실전에서는 GBM이 대체로 가장 좋은 성능\n\n"
        "</details>"
    ))

    # ── Q4 (심화) ──────────────────────────────────────────
    cells.append(md("## Q4. [심화] 하이퍼파라미터 비교\n\n"
                     "### 문제\n"
                     "1. `t2_diabetes_dirty_v1.csv` 로드 및 전처리\n"
                     "2. GradientBoostingRegressor를 3가지 설정으로 학습:\n"
                     "   - A: n_estimators=100, learning_rate=0.1, max_depth=3\n"
                     "   - B: n_estimators=200, learning_rate=0.05, max_depth=4\n"
                     "   - C: n_estimators=300, learning_rate=0.01, max_depth=5\n"
                     "3. 각 설정의 RMSE, MAE, R2 출력\n"
                     "4. 최고 성능 설정으로 `result_reg04.csv` 저장"))

    cells.append(code(
        "import pandas as pd\nimport numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import GradientBoostingRegressor\n"
        "from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_diabetes_dirty_v1.csv')\n\n"
        "# YOUR CODE HERE\n"
    ))

    cells.append(md(
        "<details><summary>정답 보기</summary>\n\n"
        "```python\n"
        "import pandas as pd\n"
        "import numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.ensemble import GradientBoostingRegressor\n"
        "from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score\n\n"
        "df = pd.read_csv('../data/synthetic/t2_diabetes_dirty_v1.csv')\n\n"
        "# 전처리\n"
        "drop_cols = ['patient_id', 'bmi_group', 'visit_date']\n"
        "df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)\n"
        "for col in df.select_dtypes(include='object').columns:\n"
        "    df[col] = pd.to_numeric(df[col], errors='coerce')\n\n"
        "X = df.drop(columns=['target'])\n"
        "y = df['target']\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "medians = X_train.median()\n"
        "X_train = X_train.fillna(medians)\n"
        "X_test  = X_test.fillna(medians)\n\n"
        "# 하이퍼파라미터 설정 3가지\n"
        "configs = {\n"
        "    'A (100, 0.1, d3)': {'n_estimators': 100, 'learning_rate': 0.1, 'max_depth': 3},\n"
        "    'B (200, 0.05, d4)': {'n_estimators': 200, 'learning_rate': 0.05, 'max_depth': 4},\n"
        "    'C (300, 0.01, d5)': {'n_estimators': 300, 'learning_rate': 0.01, 'max_depth': 5},\n"
        "}\n\n"
        "results = {}\n"
        "best_name, best_rmse = None, float('inf')\n\n"
        "for name, params in configs.items():\n"
        "    model = GradientBoostingRegressor(random_state=42, **params)\n"
        "    model.fit(X_train, y_train)\n"
        "    pred = model.predict(X_test)\n\n"
        "    rmse = np.sqrt(mean_squared_error(y_test, pred))\n"
        "    mae = mean_absolute_error(y_test, pred)\n"
        "    r2 = r2_score(y_test, pred)\n"
        "    results[name] = pred\n\n"
        "    print(f'{name}  RMSE={rmse:.4f}  MAE={mae:.4f}  R2={r2:.4f}')\n"
        "    if rmse < best_rmse:\n"
        "        best_name, best_rmse = name, rmse\n\n"
        "print(f'\\n최고 설정: {best_name} (RMSE={best_rmse:.4f})')\n\n"
        "pd.DataFrame({'target': results[best_name]}).to_csv('./result_reg04.csv', index=False)\n"
        "print('저장 완료')\n"
        "```\n\n"
        "**해설**\n"
        "- learning_rate가 낮으면 n_estimators를 높여야 성능 유지\n"
        "- max_depth가 높으면 과적합 위험 증가\n"
        "- 시험에서는 기본값(n_estimators=200, random_state=42)만으로도 충분\n"
        "- 하이퍼파라미터 튜닝은 시간이 남을 때만 시도\n\n"
        "</details>"
    ))

    # ==============================================================
    # PART C : 함정 정리
    # ==============================================================
    cells.append(md("---\n# PART C : 회귀 함정 정리 (Trap Card)\n\n"
                     "시험에서 자주 실수하는 포인트를 정리합니다."))

    cells.append(md(
        "### 1. predict_proba 사용 (회귀에서 금지!)\n"
        "- 회귀 모델에는 predict_proba가 **없음**\n"
        "- 회귀는 `model.predict(X_test)` 사용\n"
        "- 분류와 혼동하지 말 것!\n\n"
        "### 2. stratify 사용 (회귀에서 금지!)\n"
        "- `train_test_split(..., stratify=y)` -> 회귀에서 **오류 발생**\n"
        "- 연속형 target은 층화추출 불가\n"
        "- 분류만 stratify 사용!\n\n"
        "### 3. Data Leakage\n"
        "- 결측치: train median으로 train+test 모두 처리\n"
        "- 스케일링: train에 fit -> train+test transform\n"
        "- 분류와 동일한 원칙\n\n"
        "### 4. RMSE 계산 실수\n"
        "- `np.sqrt(mean_squared_error(y_test, pred))` 사용\n"
        "- `root_mean_squared_error`는 sklearn 버전에 따라 없을 수 있음\n"
        "- `mean_squared_error`의 결과에 `np.sqrt` 적용이 가장 안전\n\n"
        "### 5. to_csv에서 index=False 누락\n"
        "- 분류와 동일 - 반드시 `index=False`\n\n"
        "### 6. object 타입 수치 변환 안 함\n"
        "- dirty 데이터에서 object 타입을 변환하지 않으면 모델 오류\n"
        "- `pd.to_numeric(col, errors='coerce')` 필수\n\n"
        "### 7. 불필요 컬럼 제거 안 함\n"
        "- ID, 날짜, 범주형 그룹 컬럼 등은 제거\n\n"
        "### 8. 음수 R2\n"
        "- R2가 음수라면 모델이 평균보다 못한 것\n"
        "- 전처리 오류 의심 -> 데이터 재확인\n\n"
        "### 9. 분류/회귀 혼동 요약\n\n"
        "| 항목 | 분류 | 회귀 |\n|---|---|---|\n"
        "| stratify | O (필수) | X (사용금지) |\n"
        "| 예측 | predict_proba()[:,1] | predict() |\n"
        "| 주요 지표 | ROC AUC | RMSE |\n"
        "| 모델 | Classifier | Regressor |"
    ))

    cells.append(md("---\n**이 노트북을 3번 이상 반복하면 회귀 문제는 완벽합니다!**"))

    return cells


# =============================================================
# Main
# =============================================================

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(script_dir)
    nb_dir = os.path.join(base_dir, "notebooks")
    os.makedirs(nb_dir, exist_ok=True)

    # 분류 노트북
    cls_cells = build_classification_notebook()
    cls_path = os.path.join(nb_dir, "T2-분류모델링.ipynb")
    save(cls_path, notebook(cls_cells))

    # 회귀 노트북
    reg_cells = build_regression_notebook()
    reg_path = os.path.join(nb_dir, "T2-회귀모델링.ipynb")
    save(reg_path, notebook(reg_cells))

    print("\n=== 완료 ===")
    print(f"분류: {cls_path}")
    print(f"회귀: {reg_path}")
