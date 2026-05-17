# 🔍 Researcher — 최근까지 논의된 '단순화되고 정량적인 주도주 선정 기준' (예: 거래량 급증 패턴, 특정 이동평균선 돌파 시점 등)을 바탕으로, 개발자가 바로 입력할 수 있는 최종 데이터 필터링 및 가중치 부여 로직(Pseudocode 또는 상세한 규칙 목록)을 작성해 주세요. 특히 '매수/매도' 타이밍에 사용될 가장 핵심적인 3가지 정량적 트리거를 명확히 정의해야 합니다.

🔍 Researcher: 작업 시작합니다.

### 📈 자동 매매 시스템을 위한 정량적 주도주 선정 및 트레이딩 로직 정의 (v1.0)

최근까지 논의된 핵심 지표들을 개발자가 즉시 코드로 변환하고 적용할 수 있도록 **필터링 단계, 점수 가중치 부여(Scoring), 최종 액션 트리거**로 구분하여 상세 Pseudocode 형태의 규칙을 제시합니다.

---

### 🎯 목표: 주도주 선정 및 매매 신호 발동 로직 (Weighted Scoring System)

이 시스템은 개별 종목에 대해 세 가지 핵심 정량 지표를 측정하고, 각 지표가 충족하는 정도와 강도를 점수로 환산하여 최종 점수를 산출합니다.

#### ⚙️ 단계 I: 전처리 및 필터링 (Pre-Filtering & Screening)
*   **목적:** 노이즈(Low Liquidity/Small Cap)를 제거하고, 트레이딩에 적합한 종목 풀을 확보합니다.
*   **필수 조건 (AND Logic):**
    1.  `Market_Cap > Min_Threshold`: 최소 시가총액 필터링 (예: 5,000억 원 이상).
    2.  `Avg_Daily_Volume(Last_7D) > Min_Volume`: 평균 일 거래량이 충분해야 합니다 (유동성 확보).
    3.  `Price_Change(Last_1M) > Min_Return`: 최근 1개월 수익률이 일정 수준 이상인 종목만 포함합니다 (최소한의 모멘텀 확인).

#### ✨ 단계 II: 핵심 정량 지표 측정 및 가중치 부여 (Scoring System)
세 가지 핵심 트리거에 대해 독립적인 점수를 계산하고, 이들이 동시에 발생했을 때 점수가 극대화되도록 설계합니다.

| Index | 지표명 (Trigger) | 측정 로직 및 규칙 | 배점 기준 (Score $S_i$) | 가중치 ($W_i$) |
| :---: | :--- | :--- | :--- | :--- |
| **T1** | **돌파 거래량 확인** *(Volume Breakout)* | 현재 가격이 과거 N일간의 저항선($R_{N}$)을 돌파하고, 해당 돌파 시점의 거래량이 평균 거래량 대비 $V_{ratio}$ 이상일 때. | `S_volume = min(10, 5 * log(V_ratio))` <br/> (거래량이 클수록 높은 점수) | **3.5** |
| **T2** | **골든 크로스 및 추세 확인** *(MA Crossover & Trend)* | 단기 이평선($MA_{Short}$)이 장기 이평선($MA_{Long}$)을 상향 돌파(Golden Cross)하고, 동시에 가격이 두 이동평균선 위에 위치할 때. | `S_trend = (10 - abs(Price / MA_Short))` <br/> (가격과 단기 이평선의 근접도가 높을수록 높은 점수) | **3.5** |
| **T3** | **RSI 다이버전스 포착** *(Divergence)* | 최근 고점 대비 가격은 상승했으나, RSI 지표는 이전 고점보다 낮아지는 '하락 다이버전스'가 발생할 때 (매도 신호) 또는 그 반대일 때 (매수 신호). | **[Buy Signal]**: $S_{rsi} = 8 + (\text{Divergence Magnitude})$ <br/>(다이버전스의 크기가 클수록 높은 점수. 최대 10점 제한.) | **3.0** |

#### 💻 단계 III: 최종 신호 발동 Pseudocode (Final Signal Generation)
최종 종합 점수를 계산하고, 이 점수에 따라 매매 액션을 결정합니다.

```pseudocode
FUNCTION Calculate_Score(Stock_ID):
    # 1. 전처리 필터 통과 여부 확인 (Pass/Fail)
    IF Stock_ID IS NOT PASSING_PRE_FILTER:
        RETURN {Total_Score: 0, Signal: NONE}

    # 2. 개별 지표 점수 계산
    S_volume = Calculate_Volume_Breakout(Stock_ID)  // T1 Score (Max 10)
    S_trend = Calculate_MA_Trend(Stock_ID)        // T2 Score (Max 10)
    S_rsi = Calculate_RSI_Divergence(Stock_ID)     // T3 Score (Buy/Sell)

    # 3. 최종 총점 계산 및 가중치 적용
    Total_Score = (S_volume * W_volume) + \
                  (S_trend * W_trend) + \
                  (S_rsi * W_rsi)  // Note: S_rsi는 Buy/Sell 상태에 따라 부호가 결정됨

    # 4. 최종 신호 판단 로직 (매수 기준)
    IF Total_Score >= BUY_THRESHOLD AND T1 IS TRUE AND T2 IS TRUE:
        Signal = "STRONG_BUY"
    ELSE IF Total_Score >= SELL_THRESHOLD AND T3 IS SELL_DIVERGENCE:
        Signal = "STRONG_SELL"
    ELSE:
        Signal = NONE

    RETURN {Total_Score: Total_Score, Signal: Signal}

# [매수/매도 판단 임계값 (Threshold)]
BUY_THRESHOLD  = 25.0  // 예시 값. 테스트를 통해 최적화 필요.
SELL_THRESHOLD = 18.0  // 예시 값.

```

---
📊 평가: 진행중 — 핵심 로직과 가중치를 정의했으나, 실제 백테스팅을 위한 데이터 전처리 및 시스템 통합이 필요합니다.
📝 다음 단계: Developer 에이전트에게 위 Pseudocode와 규칙 목록을 전달하여, Pandas/Numpy 기반의 '백테스팅 프레임워크' 초안 작성을 지시해야 합니다.
