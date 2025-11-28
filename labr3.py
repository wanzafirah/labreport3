import streamlit as st
import json
import operator

RULES = [
    {
        "name": "Top merit candidate",
        "priority": 100,
        "conditions": [
            ["cgpa", ">=", 3.7],
            ["co_curricular_score", ">=", 80],
            ["family_income", "<=", 8000],
            ["disciplinary_actions", "==", 0]
        ],
        "action": {
            "decision": "AWARD_FULL",
            "reason": "Excellent academic & co-curricular performance, with acceptable need"
        }
    },
    {
        "name": "Good candidate - partial scholarship",
        "priority": 80,
        "conditions": [
            ["cgpa", ">=", 3.3],
            ["co_curricular_score", ">=", 60],
            ["family_income", "<=", 12000],
            ["disciplinary_actions", "<=", 1]
        ],
        "action": {
            "decision": "AWARD_PARTIAL",
            "reason": "Good academic & involvement record with moderate need"
        }
    },
    {
        "name": "Need-based review",
        "priority": 70,
        "conditions": [
            ["cgpa", ">=", 2.5],
            ["family_income", "<=", 4000]
        ],
        "action": {
            "decision": "REVIEW",
            "reason": "High need but borderline academic score"
        }
    },
    {
        "name": "Low CGPA – not eligible",
        "priority": 95,
        "conditions": [
            ["cgpa", "<", 2.5]
        ],
        "action": {
            "decision": "REJECT",
            "reason": "CGPA below minimum scholarship requirement"
        }
    },
    {
        "name": "Serious disciplinary record",
        "priority": 90,
        "conditions": [
            ["disciplinary_actions", ">=", 2]
        ],
        "action": {
            "decision": "REJECT",
            "reason": "Too many disciplinary records"
        }
    }
]

# RULE ENGINE
OP_MAP = {
    ">": operator.gt,
    "<": operator.lt,
    ">=": operator.ge,
    "<=": operator.le,
    "==": operator.eq,
}

def rule_matches(applicant, conditions):
    """Check if applicant data satisfies all rule conditions."""
    for field, op, value in conditions:
        if not OP_MAP[op](applicant[field], value):
            return False
    return True

def run_rule_engine(applicant, rules):
    """Evaluate all rules, then choose the highest-priority matching rule."""
    matched = []

    for rule in rules:
        if rule_matches(applicant, rule["conditions"]):
            matched.append(rule)

    if not matched:
        return {"decision": "NO_MATCH", "reason": "No rules matched for this applicant."}

    matched.sort(key=lambda r: r["priority"], reverse=True)

    return matched[0]["action"]

# STREAMLIT UI
st.title("Scholarship Advisory ")
st.write("This system evaluates applicant data using a rule engine with priority based selection.")

# User input
cgpa = st.number_input("CGPA", 0.0, 4.0, 3.0, 0.01)
co_cu = st.number_input("Co-curricular Score", 0, 100, 70)
income = st.number_input("Family Income (RM)", 0, 50000, 5000)
discipline = st.number_input("Disciplinary Actions", 0, 10, 0)

if st.button("Evaluate"):
    applicant = {
        "cgpa": cgpa,
        "co_curricular_score": co_cu,
        "family_income": income,
        "disciplinary_actions": discipline
    }

    result = run_rule_engine(applicant, RULES)

    st.subheader("Result")
    st.write("**Decision:**", result["decision"])
    st.write("**Reason:**", result["reason"])
