items = [
    {'record_id': 'R301', 'name': 'Nila', 'quality_score': 75},
    {'record_id': 'R302', 'name': 'Arun', 'quality_score': 86},
    {'record_id': 'R301', 'name': 'Nila', 'quality_score': 95},
    {'record_id': 'R303', 'name': 'Mira', 'quality_score': 58},
    {'record_id': 'R304', 'name': 'Kiran', 'quality_score': 70},
    {'record_id': 'R302', 'name': 'Arun', 'quality_score': 71},
]

def rank_records(records):
    best_records = {}

    for record in records:
        record_id = record["record_id"]

        if (record_id not in best_records or
                record["quality_score"] > best_records[record_id]["quality_score"]):
            best_records[record_id] = record

    return sorted(
        (record for record in best_records.values()
         if record["quality_score"] >= 70),
        key=lambda record: record["quality_score"],
        reverse=True
    )