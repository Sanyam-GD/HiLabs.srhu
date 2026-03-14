from collections import defaultdict


ENTITY_TYPES = [
    "MEDICINE",
    "PROBLEM",
    "PROCEDURE",
    "TEST",
    "VITAL_NAME",
    "IMMUNIZATION",
    "MEDICAL_DEVICE",
    "MENTAL_STATUS",
    "SDOH",
    "SOCIAL_HISTORY"
]

ASSERTIONS = ["POSITIVE", "NEGATIVE", "UNCERTAIN"]

TEMPORALITY = [
    "CURRENT",
    "CLINICAL_HISTORY",
    "UPCOMING",
    "UNCERTAIN"
]

SUBJECTS = ["PATIENT", "FAMILY_MEMBER"]


def init_counter(keys):
    return {k: {"total": 0, "errors": 0} for k in keys}


def calculate_error_rates(counter_dict):
    result = {}
    for k, v in counter_dict.items():
        if v["total"] == 0:
            result[k] = 0.0
        else:
            result[k] = v["errors"] / v["total"]
    return result