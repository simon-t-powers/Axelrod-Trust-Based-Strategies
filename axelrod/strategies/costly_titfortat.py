# axelrod/strategies/costly_titfortat.py

from ..action import Action
from .titfortat import TitForTat
from .opportunity_cost_mixin import VerificationMixin


C, D = Action.C, Action.D


class CostlyTitForTat(VerificationMixin, TitForTat):
    """
    Tit For Tat that pays an opportunity cost each time it looks
    at the opponent's last move.
    """

    name = "Costly Tit For Tat"

    def strategy(self, opponent):
        # First move: cooperate
        if not opponent.history:
            return C

        # Pay to observe the last action
        last = self.observe_last_action(opponent)
        return last




class CostlyTitForTat(VerificationMixin, TitForTat):
    """
    Tit For Tat that pays an opportunity cost each time it looks
    at the opponent's last move.
    """

    name = "Costly Tit For Tat"

    def strategy(self, opponent):
        # First move: cooperate
        if not opponent.history:
            return C

        # Pay to observe the last action
        last = self.observe_last_action(opponent)
        return last
