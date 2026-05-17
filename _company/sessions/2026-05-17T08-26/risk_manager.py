# risk_manager.py - 리스크 검증 모듈

class RiskManager:
    """
    알고리즘 결과에 대한 리스크 게이트(Risk Gate)를 관리하는 클래스.
    시스템의 최대 허용 손실률 및 포지션 비중 제한을 검증합니다.
    """
    def __init__(self, mdd_max: float, weight_max: float):
        # 시스템 파라미터 초기화 (business 에이전트로부터 주입받음)
        self.MDD_MAX = mdd_max  # 최대 허용 손실률 (15% -> 0.15)
        self.WEIGHT_MAX = weight_max  # 포지션 비중 제한 (30% -> 0.30)

    def check_risk_gate(self, portfolio_state: dict, volatility: float) -> dict:
        """
        주어진 포트폴리오 상태와 시장 변동성을 기반으로 리스크 게이트를 검증합니다.

        Args:
            portfolio_state (dict): 현재 보유 자산의 상세 정보 (예: {'current_mdd': 0.12, 'total_weight': 0.35})
            volatility (float): 현재 시장 변동성 지표 (R3 검증용)

        Returns:
            dict: 검증 결과 및 액션 제안
        """
        results = {
            "status": "PASS",
            "action": "EXECUTE",  # 기본값은 실행 허용
            "reasons": []
        }

        # R1 (손실 관리) 검증
        current_mdd = portfolio_state.get('current_mdd', 0.0)
        if current_mdd > self.MDD_MAX:
            results["status"] = "HOLD"
            results["action"] = "HOLD"
            results["reasons"].append(f"R1 Violation: 현재 MDD ({current_mdd:.2%})가 최대 허용치 ({self.MDD_MAX:.2%})를 초과했습니다.")

        # R2 (비중 통제) 검증
        current_weight = portfolio_state.get('total_weight', 0.0)
        if current_weight > self.WEIGHT_MAX:
            results["status"] = "HOLD"
            results["action"] = "HOLD"
            results["reasons"].append(f"R2 Violation: 현재 포지션 비중 ({current_weight:.2%})가 최대 허용치 ({self.WEIGHT_MAX:.2%})를 초과했습니다.")

        # R3 (알고리즘 안정성) 검증
        V_threshold = 0.02  # 임계값은 별도 설정 필요, 일단 임시 값 설정
        if volatility > V_threshold:
            results["status"] = "HOLD"
            results["action"] = "HOLD"
            results["reasons"].append(f"R3 Violation: 시장 변동성 ({volatility:.2%})이 임계값 ({V_threshold:.2%})을 초과했습니다.")

        # 최종 결과 반환
        if results["status"] == "PASS":
             results["action"] = "EXECUTE" # 모든 검증 통과 시 실행 허용
             
        return results