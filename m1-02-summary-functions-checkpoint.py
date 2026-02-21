# Task 2
def validate_required_keys(records):
    required_keys = {"ticket_id", "customer_id", "category", "resolution_minutes", "escalated"}
    bad_indices = []

    for idx, record in enumerate(records):
        if not required_keys.issubset(record.keys()):
            bad_indices.append(idx)

    return bad_indices


def find_invalid_resolution_minutes(records):
    bad_indices = []

    for idx, record in enumerate(records):
        value = record.get("resolution_minutes")

        #checking of being missing, malformed and invaild values and their types
        if (
            value is None 
            or value == "unknown"
            or not isinstance(value, int)
            or value < 0
        ):
            bad_indices.append(idx)

    return bad_indices




# Task 3
def clean_records(records):
    cleaned = []

    for record in records:
        # Normalize category
        category = record["category"].strip().capitalize()

        value = record.get("resolution_minutes")

        # Handle invalid resolution_minutes
        if (
            value is None
            or value == "unknown"
            or not isinstance(value, int)
            or value < 0
        ):
            resolution = 0
        else:
            resolution = value

        # Update keys of dictionaries
        cleaned_record = {
            "ticket_id": record["ticket_id"],
            "customer_id": record["customer_id"],
            "category": category,
            "resolution_minutes": resolution,
            "escalated": record["escalated"]
        }

        cleaned.append(cleaned_record)

    return cleaned   


cleaned_dataset = clean_records(dataset)

print("Before cleaning:", len(dataset))
print("After cleaning:", len(cleaned_dataset))
print("\nSample cleaned records:")
print(cleaned_dataset[:5])

'''Firstly I create a new list called cleaned inside function. 
Then I normalize category and handle invalid resolution_minutes. 
After that i add dictionaries with previous key names, but updated values.'''





#Task 4

# Average resolution time per category
def avg_resolution_per_category(lst):
    totals = {}
    counts = {}

    for i in lst:
        cat = i["category"]
        time = i["resolution_minutes"]

        totals[cat] = totals.get(cat, 0) + time
        counts[cat] = counts.get(cat, 0) + 1

    averages = {}
    for cat in totals:
        averages[cat] = totals[cat] / counts[cat]

    return averages

averages = avg_resolution_per_category(cleaned_dataset)

# Sum of counts should match total records
total_records = sum(
    sum(1 for r in cleaned_dataset if r["category"] == cat)
    for cat in averages
)
assert total_records == len(cleaned_dataset)



# Count of tickets per customer
def count_tickets_per_customer(lst):
    counts = {}

    for i in lst:
        customer = i["customer_id"]
        counts[customer] = counts.get(customer, 0) + 1

    return counts

customer_counts = count_tickets_per_customer(cleaned_dataset)

# Sum of counts should match total records
assert sum(customer_counts.values()) == len(cleaned_dataset), "Customer counts do not match total records"



#Escalation rate overall and by category
def escalation_rate_by_category(records):
    esc_counts = {} # count of tickets which were escalated in each category
    total_counts = {} # count of tickets in each category

    for record in records:
        cat = record["category"]
        escalated = record["escalated"]

        total_counts[cat] = total_counts.get(cat, 0) + 1
        esc_counts[cat] = esc_counts.get(cat, 0) + (1 if escalated else 0)

    rates = {}
    for cat in total_counts:
        rates[cat] = esc_counts[cat] / total_counts[cat]

    return rates


def overall_escalation_rate(records):
    total = len(records)
    escalated = sum(1 for r in records if r["escalated"])
    return escalated / total

rates_by_cat = escalation_rate_by_category(cleaned_dataset)
overall_rate = overall_escalation_rate(cleaned_dataset)

# Each category rate should be between 0 and 1
assert all(0 <= r <= 1 for r in rates_by_cat.values()), "Escalation rates out of bounds"
# Overall rate should also be between 0 and 1
assert 0 <= overall_rate <= 1, "Overall escalation rate out of bounds"



# Task 5
def final_report(records):
    report = {
        "Average resolution time per category": avg_resolution_per_category(records),
        "Count of tickets per customer": count_tickets_per_customer(records),
        "Escalation rate by category": escalation_rate_by_category(records),
        "Escalation rate overall": overall_escalation_rate(records)
    }
    return report
