# 💻 코다리 — 학습된 '돈의 흐름(수급)' 기반의 주도주 선정 알고리즘 모듈(core_trading_algorithm) 구현에 필요한 구체적인 데이터 입력 구조와 함수 정의 초안을 작성하고, 이 과정에서 필요한 Python 라이브러리 및 API 연동 계획을 명확히 제시하라.

💻 코다리: 작업 시작합니다.

CEO의 지시를 확인했습니다. '돈의 흐름(수급)' 기반의 주도주 선정 알고리즘 모듈(`core_trading_algorithm`) 구현에 필요한 데이터 구조, 함수 정의 초안, 그리고 API 연동 계획을 명확히 제시하겠습니다. Mock 데이터를 배제하고 실제 증권사 API 데이터(Pandas DataFrame 형태)를 입력으로 받는 구조로 설계하는 것이 핵심입니다.

이 설계는 `sessions/2026-05-15T11-53/developer.md`에 기반하여 구체화합니다.

### 📊 알고리즘 구현 계획 (core_trading_algorithm)

#### 1. 필수 Python 라이브러리 및 API 연동 계획

**필요 라이브러리:**
*   **Pandas:** 주가 데이터(DataFrame) 처리, 시계열 분석에 필수적입니다.
*   **NumPy:** 수치 계산의 효율성을 위해 사용합니다.
*   **requests (또는 특정 증권사 SDK):** 외부 API를 통해 실시간/과거 데이터를 가져오는 데 사용됩니다.
*   **os / json:** 환경 변수 및 설정 파일(`pack_apply.json` 등) 로드에 사용됩니다.

**API 연동 계획:**
*   **데이터 소스:** 증권사 API (예: 키움, 이베스트 등)를 통해 일별/분봉 데이터와 거래량 데이터를 확보합니다.
*   **흐름 지표 수집:** 주가 외에 외국인/기관 순매수/순매도 데이터를 별도로 API 호출하여 수급 정보를 확보해야 합니다.

#### 2. 데이터 입력 구조 정의 (Input Structure)

알고리즘이 처리할 데이터는 **주가 데이터**와 **수급 데이터**를 결합한 형태여야 합니다.

**입력 DataFrame 구조 (`input_data: pd.DataFrame`) 예시:**

| Column Name | Data Type | Description | Source |
| :--- | :--- | :--- | :--- |
| `Date` | datetime | 거래일 | API |
| `Ticker` | object | 종목 코드 (예: '005930') | API |
| `Open` | float | 시가 | API |
| `High` | float | 고가 | API |
| `Low` | float | 저가 | API |
| `Close` | float | 종가 | API |
| `Volume` | int64 | 거래량 | API |
| **`Net_Buy`** | float | 외국인/기관 순매수량 (합산) | API |
| **`Net_Sell`** | float | 외국인/기관 순매도량 (합산) | API |

#### 3. 핵심 함수 정의 초안 (Function Prototypes)

알고리즘은 크게 **전처리**, **주도주 선정**, **리스크 검증**의 세 단계로 구성되어야 합니다.

```python
import pandas as pd
from typing import List, Dict

# --- 설정 및 가중치 로드 함수 (외부 모듈에서 로드) ---
def load_weights(config_path: str = "pack_apply.json") -> Dict[str, float]:
    """리스크 파라미터 및 주도주 선정 가중치를 설정 파일에서 로드합니다."""
    # TODO: 실제 설정 파일 로딩 로직 구현
    return {"T1_weight": 0.4, "T2_weight": 0.3, "T3_weight": 0.3, "max_drawdown_limit": 0.15}

# --- 핵심 알고리즘 모듈 ---
def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    입력 데이터를 정제하고 수급 지표를 계산합니다.
    (예: 이동평균선, 수급 비율 계산)
    """
    print("Preprocessing data...")
    # TODO: 실제 데이터 정제 로직 구현 (결측치 처리 등 포함)
    df['SMA_20'] = df['Close'].rolling(window=20).mean()
    return df

def calculate_dominance_scores(df: pd.DataFrame, weights: Dict[str, float]) -> pd.DataFrame:
    """
    수급 및 가격 지표를 기반으로 각 종목의 주도주 점수를 계산합니다 (T1, T2, T3).
    핵심은 '돈의 흐름'에 가중치를 부여하는 것입니다.
    """
    print("Calculating dominance scores...")
    # TODO: 돈의 흐름(수급)과 가격 지표를 결합하여 점수를 산출하는 로직 구현
    # 예시: (Net_Buy / Total_Volume) * Price_Momentum 등을 조합
    df['Score_T1'] = df['Net_Buy'] * weights['T1_weight'] # T1 가중치 적용
    df['Score_T2'] = df['Close'] * df['Volume'].rolling(5).mean() * weights['T2_weight'] # T2 가중치 적용
    df['Score_T3'] = df['SMA_20'].pct_change(1) * 100 * weights['T3_weight'] # T3 가중치 적용
    return df

def apply_risk_filter(df: pd.DataFrame, max_dd: float) -> pd.DataFrame:
    """
    알고리즘 결과에 최종 리스크 필터를 적용하여 매매 신호를 결정합니다 (HOLD/BUY/SELL).
    """
    print("Applying risk filter...")
    # TODO: 포지션 비중 및 최대 손실률 제한 로직 구현
    df['Signal'] = 'HOLD'
    # TODO: Score_T1, T2, T3의 조합과 Max Drawdown을 비교하여 Signal 결정
    # 예시: if (Score_T1 > Threshold) and (Portfolio_Risk < max_dd): Signal = 'BUY'
    return df

def core_trading_algorithm(df: pd.DataFrame) -> pd.DataFrame:
    """
    전체 알고리즘을 실행하는 메인 함수입니다.
    입력된 데이터로 매수 후보군, 관망군, 위험군을 분류합니다.
    """
    print("--- Starting Core Trading Algorithm ---")
    weights = load_weights()
    
    # 1. 데이터 전처리
    processed_df = preprocess_data(df.copy())
    
    # 2. 주도주 점수 계산 (돈의 흐름 반영)
    scored_df = calculate_dominance_scores(processed_df, weights)
    
    # 3. 리스크 필터 적용
    final_df = apply_risk_filter(scored_df, weights['max_drawdown_limit'])
    
    print("--- Core Trading Algorithm Finished ---")
    return final_df

```

### 📝 자가평가 및 다음 단계

📊 평가: 진행중 — 알고리즘의 논리적 구조와 데이터 입력 정의는 완료했으나, 실제 API 연동을 위한 구체적인 데이터 포맷과 증권사 API 연동 로직 구현이 필요합니다.
📝 다음 단계: `core_trading_algorithm` 함수의 내부 로직(`calculate_dominance_scores`, `apply_risk_filter`)에 대한 상세한 수학적/통계적 정의를 보강하고, 실제 API 데이터 Mock을 이용해 전체 파이프라인의 흐름을 검증하겠습니다.
