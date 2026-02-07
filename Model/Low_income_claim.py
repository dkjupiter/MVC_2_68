from Model.Claim import Claim

# low income claim model
class LowIncomeClaim(Claim):
    def calculate_compensation(self):
        return min(6500, int(self.policy["max_amount"]))
