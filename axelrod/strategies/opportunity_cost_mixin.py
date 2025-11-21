# axelrod/strategies/opportunity_cost_mixin.py

class VerificationMixin:
    """
    Mixin that tracks the opportunity cost of accessing opponent history.
    """

    verification_cost: float = 0.1
    total_verification_spend: float = 0.0

    def reset(self):
        super().reset()
        self.verification_spend = 0.0

    def observe_last_action(self, opponent):
        if not opponent.history:
            return None

        self.verification_spend += self.verification_cost
        type(self).total_verification_spend += self.verification_cost

        return opponent.history[-1]
