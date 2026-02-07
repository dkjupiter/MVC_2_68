class Claim:
    
    # claim model
    def __init__(self, claim_id, income, policy):
        self.claim_id = claim_id
        self.income = income
        self.policy = policy

    # abstract method
    def calculate_compensation(self):
        raise NotImplementedError("Must be implemented by subclass")
