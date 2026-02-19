### Task 2
def presence_required_keys(lst):
    required_keys = {"ticket_id", "customer_id", "category", "resolution_minutes", "escalated"}
    keys_in_lst = set(lst[0].keys())
    if required_keys == keys_in_lst:
        print(keys_in_lst)
        return True
    else:
        return False

print(presence_required_keys(dataset))


def resolution_min_missing(lst):
    missed_resolution_minutes=[]
    count_of_issues = 0
    for i in lst:
        if i["resolution_minutes"]==None:
            missed_resolution_minutes.append(i)
            count_of_issues += 1
    return missed_resolution_minutes
    return count_of_issues

print(resolution_min_missing(dataset))



### Task 3
def cleaned_version(lst):
    cleaned =[]
    for i in lst:
        i["category"] = i["category"].strip().capitalize()   
        if i["resolution_minutes"] is None:
           i["resolution_minutes"] = 0
        cleaned.append(i)
    return cleaned

print(cleaned_version(dataset))


### Task 4
def avg_resolution_category(lst):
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

avg_by_category=avg_resolution_category(dataset)
print(avg_by_category)

def count_tickets_customers(lst):
    counts = {}

    for i in lst:
        customer = i["customer_id"]
        counts[customer] = counts.get(customer, 0) + 1

    return counts

customers_ticket_counts = count_tickets_customers(dataset)
print(customers_ticket_counts)


### Task 5
report = {
    "per_customer": customers_ticket_counts,
    "average_resolution_minutes": avg_by_category,
    }

print(report)