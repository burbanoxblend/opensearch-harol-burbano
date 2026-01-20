import csv
import json

input_csv = "file_sample_data.csv" 
output_ndjson = "flights_clean.ndjson"
index_name = "flights_csv"

def parse_source(s: str) -> dict:

    obj = json.loads(s)

    for k in ["_id", "_index", "_type", "_score"]:
        obj.pop(k, None)

    return obj

with open(input_csv, newline="", encoding="utf-8") as f, open(output_ndjson, "w", encoding="utf-8") as out:
    reader = csv.DictReader(f)
    for row in reader:
        # row tiene: timestamp y _source
        doc = parse_source(row["_source"])
        # Asegura timestamp a nivel raíz (por si acaso)
        doc["timestamp"] = row["timestamp"]

        out.write(json.dumps({"index": {"_index": index_name}}) + "\n")
        out.write(json.dumps(doc) + "\n")

print("OK -> generado:", output_ndjson)
