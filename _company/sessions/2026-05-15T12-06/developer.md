# 💻 Developer — 대시보드 구축에 필요한 기술 스택(예: Streamlit, Dash)과 데이터 연동 파이프라인의 현재 진척도를 보고하고, 백테스팅 결과 및 실시간 시뮬레이션 결과를 통합적으로 보여줄 수 있는 구조적 초안을 작성해 주세요.

💻 Developer: 작업 시작합니다.

CEO 지시에 따라 대시보드 구축 계획과 구조적 초안을 작성했습니다. 현재 시스템의 최종 산출물(백테스팅 결과, 실시간 시뮬레이션)을 통합적으로 모니터링하고 검증할 수 있는 **Streamlit 기반의 Dashboard 프레임워크**를 제시합니다.

### 📈 대시보드 구축 계획 및 기술 스택 보고

| 영역 | 선택 기술 스택 | 도입 이유 및 역할 | 연동 파이프라인 진척도 |
| :--- | :--- | :--- | :--- |
| **프레젠테이션 레이어** | `Streamlit` (추천) 또는 `Dash` | 빠르고 직관적인 프로토타이핑에 최적화. 복잡한 백엔드 로직(Python/Pandas)을 최소 코드량으로 웹 UI에 노출 가능. | 🟡 **구조 정의 단계.** 데이터 파이프라인 출력이 완료되어야 구현 가능. |
| **백테스팅 결과 연동** | `Pandas` + `Plotly` (Streamlit 내장) | 백테스트 엔진(Backtest Engine)의 최종 DataFrame 출력을 받아, 시계열 그래프 및 통계 지표를 계산하고 시각화합니다. | 🟢 **데이터 형태 정의 완료.** 백테스팅 결과는 표준화된 CSV/DataFrame 형태로 출력될 예정입니다. |
| **실시간 데이터 연동** | `API Wrapper` (e.g., `requests`) + `Asyncio` | 실시간으로 들어오는 시장 데이터(현재가, 거래량)를 받아와 시뮬레이션 엔진에 전달하고, 이를 차트에 반영하는 구조가 필요합니다. | 🔴 **구현 전.** 증권사 API와의 실제 연동 로직이 필수적으로 선행되어야 합니다. |
| **데이터 파이프라인** | `Airflow` 또는 Python 스케줄러 | 백테스트 실행 → 결과 저장 → 대시보드 업데이트 순서의 자동화된 워크플로우를 담당합니다. (현재는 단순 스크립트 기반으로 진행) | 🟡 **단계적 구축 필요.** 우선은 로컬 환경에서 스크립트로 통합하고, 안정화 후 Airflow 도입을 고려합니다. |

---

### 💻 Dashboard 구조적 초안 코드 (Streamlit 프레임워크)

아래는 `streamlit` 라이브러리를 사용하여 구현할 수 있는 가상의 대시보드 모듈의 초안입니다. 실제 백테스트 엔진 및 API 호출 로직은 Placeholder로 처리했습니다.

**실행 준비:**
```bash
pip install streamlit pandas plotly numpy
```

**코드: `dashboard_app.py`**

```python
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import date

# =======================================================
# 🛠️ PLACEHOLDER FUNCTIONS (실제 백엔드 로직이 들어갈 자리)
# =======================================================

def load_backtest_results(start_date: str, end_date: str) -> pd.DataFrame:
    """백테스팅 엔진으로부터 시뮬레이션 결과 데이터를 로드합니다."""
    st.info("💡 백테스트 데이터 로딩 중... (실제로는 API/DB 호출)")
    # 예시 데이터 생성: 날짜별 자산 가치 변화를 모방
    dates = pd.to_datetime(pd.date_range(start=start_date, end=end_date))
    values = [100 + i * 2 + (i % 5) * 3 for i in range(len(dates))]
    df = pd.DataFrame({'Date': dates, 'Portfolio Value': values})
    return df

def get_realtime_signal_data() -> dict:
    """실시간 시장 데이터 및 현재 포지션 신호를 가져옵니다."""
    st.warning("⚠️ 실시간 API 연동 모듈이 필요합니다.")
    return {
        "current_price": 85000,
        "volume_change": "▲ 15%",
        "signal": "BUY (강한 골든크로스 발생)",
        "risk_status": "주의 (최대 허용 손실률 임계치 근접)"
    }

# =======================================================
# 📊 메인 대시보드 로직
# =======================================================

def main_dashboard():
    """자동매매 시스템의 통합 모니터링 대시보드를 실행합니다."""
    st.set_page_config(layout="wide", page_title="🤖 자동매매 시스템 제어판")
    st.title("📈 1인 투자전문 - AI 트레이딩 시스템 대시보드")
    st.markdown("---")

    # 1. 사용자 입력 및 기간 설정 (Control Panel)
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input('백테스트 시작일', value=pd.to_datetime('2026-01-01') - pd.Timedelta(days=365))
    with col2:
        end_date = st.date_input('백테스트 종료일', value=pd.to_datetime('2026-01-01'))

    # 2. 데이터 로드 및 처리
    try:
        df_backtest = load_backtest_results(start_date, end_date)
    except Exception as e:
        st.error(f"데이터 로딩 실패: {e}")
        return

    # 3. 실시간 시뮬레이션 데이터 확보
    realtime_data = get_realtime_signal_data()

    # =======================================================
    # 섹션 A: 포트폴리오 성과 (좌측 상단)
    # =======================================================
    st.header("💰 1. 백테스팅 성과 분석")
    col_perf, col_stats = st.columns([3, 2])

    with col_perf:
        fig = go.Figure(data=[go.Scatter(x=df_backtest['Date'], y=df_backtest['Portfolio Value'], mode='lines')])
        fig.update_layout(title="시간 경과에 따른 포트폴리오 가치 변화", xaxis_title="", yaxis_title="자산 가치 (KRW)")
        st.plotly_chart(fig, use_container_width=True)

    with col_stats:
        st.subheader("주요 성과 지표")
        col_r1, col_r2, col_r3 = st.columns(1)
        col_r1.metric("총 수익률", f"{(df_backtest['Portfolio Value'].iloc[-1] / 100 - 1):.2%}") # 초기값 100 가정
        col_r2.metric("최대 낙폭 (MDD)", "N/A") # MDD 계산 로직 필요
        col_r3.markdown(f"**현재 시뮬레이션 신호:** `{realtime_data['signal']}`")


    # =======================================================
    # 섹션 B: 실시간 모니터링 및 위험 관리 (우측 하단)
    # =======================================================
    st.header("🚨 2. 실시간 시장 분석 및 리스크 모니터링")
    col_live, col_signal_log = st.columns([1, 1])

    with col_live:
        st.subheader("실시간 시장 데이터")
        st.metric("현재가", f"{realtime_data['current_price']:,} 원")
        st.markdown(f"**거래량 변화:** {realtime_data['volume_change']}")

    with col_signal_log:
        st.subheader("위험 관리 경고")
        if "주의" in realtime_data["risk_status"]:
             st.error("⚠️ **경고**: 최대 허용 손실률에 근접했습니다. 포지션 축소 필요.")
        else:
            st.success("✅ 시스템 안정적 운영 중.")

    # =======================================================
    # 섹션 C: 매매 트리거 및 로그 (전체 너비)
    # =======================================================
    st.markdown("---")
    st.header("📜 3. 주요 매매 신호 발생 로그 (최근 10건)")
    log_data = {
        '날짜': ['2026-05-15', '2026-05-14', '2026-05-13'],
        '종목': ['삼성전자', 'SK하이닉스', 'NAVER'],
        '트리거 유형': ['MACD 골든크로스 (매수)', '돌파 거래량 급증 (매수)', 'RSI 과매도 이탈 (관망)'],
        '액션': ['진입 (BUY)', '관찰 (HOLD)', '대기 (WAIT)']
    }
    df_log = pd.DataFrame(log_data).set_index('날짜')
    st.dataframe(df_log, use_container_width=True)


if __name__ == "__main__":
    main_dashboard()

```

### 📊 평가: 완료 — 요청하신 대시보드의 구조적 초안과 기술 스택 분석을 제공하여 목표 설정이 가능해졌습니다.
📝 다음 단계: 백테스팅 엔진의 출력을 표준화된 `DataFrame` 형태로 뽑아내고, 이 데이터를 이용해 위 코드의 **Placeholder 함수(`load_backtest_results`)**를 실제로 채우는 작업을 시작해야 합니다.
