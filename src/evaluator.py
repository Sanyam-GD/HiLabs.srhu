from .metrics import (
    ENTITY_TYPES,
    ASSERTIONS,
    TEMPORALITY,
    SUBJECTS,
    init_counter,
    calculate_error_rates
)


def evaluate_entities(data):

    # dataset kabhi list hota hai kabhi dict
    if isinstance(data, list):
        entities = data
    else:
        entities = data.get("entities", [])

    entity_counter = init_counter(ENTITY_TYPES)
    assertion_counter = init_counter(ASSERTIONS)
    temporality_counter = init_counter(TEMPORALITY)
    subject_counter = init_counter(SUBJECTS)

    date_total = 0
    date_correct = 0

    attr_total = 0
    attr_present = 0

    for e in entities:

        entity_type = e.get("type")
        assertion = e.get("assertion")
        temporality = e.get("temporality")
        subject = e.get("subject")

        if entity_type in entity_counter:
            entity_counter[entity_type]["total"] += 1

        if assertion in assertion_counter:
            assertion_counter[assertion]["total"] += 1
        else:
            assertion_counter["UNCERTAIN"]["errors"] += 1

        if temporality in temporality_counter:
            temporality_counter[temporality]["total"] += 1
        else:
            temporality_counter["UNCERTAIN"]["errors"] += 1

        if subject in subject_counter:
            subject_counter[subject]["total"] += 1
        else:
            subject_counter["PATIENT"]["errors"] += 1

        # date check
        if "event_date" in e:
            date_total += 1
            if e["event_date"]:
                date_correct += 1

        # attribute completeness
        attributes = e.get("attributes", {})
        attr_total += 1
        if attributes:
            attr_present += 1

    event_date_accuracy = date_correct / date_total if date_total else 0
    attribute_completeness = attr_present / attr_total if attr_total else 0

    result = {
        "entity_type_error_rate": calculate_error_rates(entity_counter),
        "assertion_error_rate": calculate_error_rates(assertion_counter),
        "temporality_error_rate": calculate_error_rates(temporality_counter),
        "subject_error_rate": calculate_error_rates(subject_counter),
        "event_date_accuracy": event_date_accuracy,
        "attribute_completeness": attribute_completeness
    }

    return result