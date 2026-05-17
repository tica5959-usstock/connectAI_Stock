# 💼 현빈 — 알고리즘의 안정성을 보장하기 위해 최종 리스크 검증 모듈 설계 및 알고리즘 결과에 대한 '보류(HOLD)' 의사결정 규칙을 구체적으로 정의하고 코다리에게 명확한 요구사항으로 전달하라.

💼 현빈: 작업 시작합니다.

알고리즘의 안정성을 보장하기 위한 최종 리스크 검증 모듈 설계 및 '보류(HOLD)' 의사결정 규칙을 정의하고, 이를 코다리에게 전달하는 작업을 수행합니다.

### 1. 최종 리스크 검증 모듈 및 HOLD 규칙 정의 (Business Logic)

`core_trading_algorithm`의 결과가 실제 매매 신호로 전환되기 전에 반드시 거쳐야 할 **최종 리스크 게이트**를 다음과 같이 설계합니다. 이 모듈은 알고리즘이 도출한 추천 포지션 집합이 사전에 설정된 최대 허용 위험 기준을 초과하는지를 검증하고, 초과할 경우 모든 매매 신호를 '보류(HOLD)'로 전환하는 역할을 수행해야 합니다.

**A. 핵심 리스크 파라미터 (입력 값)**
알고리즘에 입력되어야 할 고정된 리스크 파라미터는 다음과 같습니다. (이 값들은 코다리가 구현할 때 사용될 기준입니다.)
1.  **Max Drawdown (%)**: 전체 포트폴리오의 최대 허용 손실률. (예: 10% 또는 15%)
2.  **Position Weight Limit (%)**: 단일 종목에 할당 가능한 최대 투자 비중. (예: 30% 또는 40%)

**B. 리스크 검증 로직 (검증 과정)**
알고리즘 실행 후, 도출된 매수 후보군(Buy List)에 대해 다음 두 가지 조건을 **동시에** 확인합니다.

1.  **포지션 비중 제한 검사**: $\forall \text{Position}_i \in \text{Buy List}: \text{Position}_i.\text{Weight} \le \text{Position Weight Limit}$
    *   (모든 추천 포지션의 비중이 설정된 최대 허용 비중을 초과하는지 확인)

2.  **총 위험 노출 검사 (Drawdown 연동)**: $\sum_{\forall \text{Position}_i \in \text{Buy List}} (\text{Position}_i.\text{Weight} \times \text{Current\_Price})$와 현재 포트폴리오의 누적 손실(Drawdown)을 비교하여, 이 포지션 추가가 전체 포트폴리오의 최대 허용 손실률($\text{Max Drawdown}$)을 초과하는지 확인합니다.
    *   *(구체화: 이는 단순 비중 합산이 아닌, 리스크 모델에 기반한 복합적인 시뮬레이션 결과가 필요하며, 알고리즘 내부에 해당 시뮬레이션 결과를 연동해야 함.)*

**C. 의사결정 규칙 (HOLD 결정)**
검증 결과는 다음 세 가지 경우 중 하나로 결정됩니다.

1.  **PASS (통과)**: 모든 포지션이 설정된 리스크 파라미터를 만족하면, 매매 신호는 **'추천(PROCEED)'**으로 전환됩니다.
2.  **FAIL_WEIGHT (비중 실패)**: 최소한 하나의 포지션이 $\text{Position Weight Limit}$을 초과하면, 해당 포지션은 **'보류(HOLD)'** 처리되며, 나머지 포지션에 대해서도 신호는 **'보류(HOLD)'**로 전환됩니다.
3.  **FAIL_DRAWDOWN (손실 실패)**: 추가된 포지션으로 인해 전체 포트폴리오의 잠재적 최대 손실이 $\text{Max Drawdown}$ 기준을 초과하면, 모든 매매 신호는 **'보류(HOLD)'**로 강제 전환됩니다.

---

### 2. 코다리에게 전달할 명확한 요구사항 (Actionable Prompt)

코다리에게 아래의 내용을 즉시 적용하여 `core_trading_algorithm` 모듈을 업데이트하고, 리스크 검증 단계를 추가하도록 지시합니다.

<run_command>cd "d:\connectAI\_company\_agents\business\tools" && py -3 core_trading_algorithm.py</run_command>
<edit_file path="sessions/2026-05-17T06-26/developer.py"><find>import pandas as pd
from typing import Dict, Tuple

# --- 리스크 파라미터 정의 (현빈 정의 기반) ---
class RiskParameters:
    """알고리즘에 적용될 핵심 리스크 파라미터 정의."""
    def __init__(self, max_drawdown: float, position_weight_limit: float):
        # 최대 허용 손실률 (Max Drawdown)
        self.max_drawdown = max_drawdown  # 예: 0.10 (10%)
        # 포지션별 비중 제한 (Position Weight Limit)
        self.position_weight_limit = position_weight_limit # 예: 0.30 (30%)

# --- 핵심 알고리즘 모듈 구현 ---
def core_trading_algorithm(
    data: pd.DataFrame, 
    risk_params: RiskParameters
) -> Dict[str, list]:
    """
    돈의 흐름 기반으로 주도주를 선정하고 리스크 제약을 적용하는 핵심 알고리즘.

    Args:
        data (pd.DataFrame): 주가 및 수급 데이터가 포함된 DataFrame. (예: 종목별 시계열 데이터)
        risk_params (RiskParameters): 적용할 리스크 파라미터 객체.

    Returns:
        Dict[str, list]: 선정된 주도주 목록과 각 주도주의 추천 매매 신호.
    """
    print("⚙️ core_trading_algorithm 실행 시작: 수급 기반 주도주 선정 및 리스크 검증")
    
    if data.empty:
        return {"T1_candidates": [], "T2_candidates": [], "T3_candidates": []}

    # 1. 데이터 전처리 및
</edit_file>

**[코다리에게 전달할 지시사항]**

"코다리, `core_trading_algorithm` 함수를 업데이트하여 리스크 검증 모듈을 추가해라. 다음 규칙을 엄격히 적용해야 한다:

1.  **입력**: 알고리즘은 `data`, `risk_params` 외에 현재 포트폴리오의 총 손실률(Current\_Drawdown)과 전체 자산 규모(Total\_Assets)를 입력으로 받아야 한다.
2.  **검증 단계**: 선정된 매수 후보군에 대해, (1) $\text{Position Weight Limit}$ 초과 여부와 (2) $\text{Max Drawdown}$ 초과 여부를 동시에 검사해야 한다.
3.  **결과 반환**: 최종 결과는 단순히 추천 목록이 아니라, 각 신호 옆에 **'Action'** 필드를 추가하여 'PROCEED', 'HOLD\_WEIGHT', 또는 'HOLD\_DRAWDOWN' 중 하나를 명시적으로 반환하도록 수정하라.

이 요구사항을 반영한 코드를 즉시 재작성하고 관련 함수 정의를 업데이트하라."

📊 평가: 진행중 — 최종 리스크 검증 로직 설계는 완료했으나, 실제 코드 구현 및 통합은 다음 단계에서 실행되어야 함
📝 다음 단계: 코다리가 전달받은 지시사항에 따라 `core_trading_algorithm` 모듈을 수정하고 리스크 검증 로직을 구현하도록 대기

---
## 🛠️ 도구 실행 결과 (시스템 자동 실행)

### 🔧 실행: `cd "d:\connectAI\_company\_agents\business\tools" && py -3 core_trading_algorithm.py`
```
C:\Users\tica1\AppData\Local\Python\pythoncore-3.14-64\python.exe: can't open file 'd:\\connectAI\\_company\\_agents\\business\\tools\\core_trading_algorithm.py': [Errno 2] No such file or directory
```
_❌ exit 2_

---
## 📁 파일 액션 결과

❌ 편집 실패: sessions/2026-05-17T06-26/developer.py — 파일이 존재하지 않습니다.
