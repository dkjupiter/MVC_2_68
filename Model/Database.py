import csv
from datetime import datetime
# Utility functions for loading and saving CSV data

# generic load and append functions
def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def append_csv(path, row):
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(row)

# specific load and save functions
# for users, claimants, claims, compensations
def load_claims():
    return load_csv("data/claims.csv")

def load_claimants():
    return load_csv("data/claimants.csv")

def load_users():
    return load_csv("data/Users.csv")

def save_claim(claim_id, claimant_id):
    append_csv("data/claims.csv",
        [claim_id, claimant_id, datetime.now().strftime("%d/%m/%Y"), "คำนวณแล้ว"])

def save_compensation(claim_id, amount):
    append_csv("data/compensations.csv",
        [claim_id, amount, datetime.now().strftime("%d/%m/%Y")])

def save_claimant(claimant_id, first_name, last_name, income, claimant_type):
    append_csv("data/claimants.csv",
        [claimant_id, first_name, last_name, income, claimant_type])

# get claimant by ID and get policy by income
def get_claimant_by_id(claimant_id):
    for c in load_claimants():
        if c["claimant_id"] == claimant_id:
            return c
    return None

def get_policy(income):
    for p in load_csv("data/policies.csv"):
        if int(p["min_income"]) <= income <= int(p["max_income"]):
            return p
    return None

