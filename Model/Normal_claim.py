from Model.Claim import Claim

# normal income claim model
class NormalClaim(Claim):
    def calculate_compensation(self):
        return min(self.income, int(self.policy["max_amount"]))
