from Model.Claim import Claim

# high income claim model
class HighIncomeClaim(Claim):
    def calculate_compensation(self):
        amount = self.income // 5
        return min(amount, int(self.policy["max_amount"]))
