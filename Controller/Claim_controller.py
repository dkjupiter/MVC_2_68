from Model.Database import save_claim, save_compensation, save_claimant, get_claimant_by_id, get_policy, load_claims, load_claimants
from Model.Low_income_claim import LowIncomeClaim
from Model.High_income_claim import HighIncomeClaim
from Model.Normal_claim import NormalClaim

import random

# controller functions for claims and claimants

# view claim list with claimant names
def get_claim_list_for_view():
    claims = load_claims()
    claimants = load_claimants()

    claimant_map = {
        c["claimant_id"]: f"{c['first_name']} {c['last_name']}"
        for c in claimants
    }

    result = []
    for c in claims:
        result.append({
            "claim_id": c["claim_id"],
            "claimant_id": c["claimant_id"],
            "claimant_name": claimant_map.get(c["claimant_id"], "ไม่ทราบชื่อ"),
            "date": c["submit_date"],
            "status": c["status"]
        })
    return result

# generate random claim ID not starting with 0, 8 digits, unique
def generate_claim_id():
    return str(random.randint(10000000, 99999999))

# create claim with existing claimant ID
def create_claim(claimant_id):
    claim_id = generate_claim_id()
    claimant = get_claimant_by_id(claimant_id)
    if not claimant:
        return "ไม่พบผู้ขอเยียวยา"

    income = int(claimant["income"])
    policy = get_policy(income)

    if claimant["claimant_type"] == "LOW":
        claim = LowIncomeClaim(claim_id, income, policy)
    elif claimant["claimant_type"] == "HIGH":
        claim = HighIncomeClaim(claim_id, income, policy)
    else:
        claim = NormalClaim(claim_id, income, policy)

    amount = claim.calculate_compensation()
    save_claim(claim_id, claimant_id)
    save_compensation(claim_id, amount)

    return f"รหัสคำขอ: {claim_id}\n{claimant['first_name']} {claimant['last_name']}\n ได้รับเงินเยียวยา {amount} บาท"

# generate random claimant ID starting with C and 4 digits
def generate_claimant_id():
    return "C" + str(random.randint(1000, 9999))

# create claim with new claimant info
def create_claim_new(first_name, last_name, income):
    # validate income
    try:
        income = int(income)
    except:
        return "รายได้ต้องเป็นตัวเลข"

    # create new claimant
    claimant_id = generate_claimant_id()

    # determine claimant type
    if income < 6500:
        claimant_type = "LOW"
    elif income >= 50000:
        claimant_type = "HIGH"
    else:
        claimant_type = "NORMAL"

    # save new claimant to database
    save_claimant(claimant_id, first_name, last_name, income, claimant_type)

    # create claim for new claimant
    return create_claim(claimant_id)
