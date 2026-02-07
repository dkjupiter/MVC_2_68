class Policy:
    
    # policy model
    def __init__(self, policy_id, max_amount, min_income, max_income, claim_type):
        self.policy_id = policy_id
        self.max_amount = max_amount
        self.min_income = min_income
        self.max_income = max_income
        self.claim_type = claim_type
