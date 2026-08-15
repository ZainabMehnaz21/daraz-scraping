import pandas as pd
import json
import os

# go up one folder from "spiders" to main
json_file = os.path.join("..", "daraz_smartphones_cleaned.json")
# or: json_file = os.path.join("..", "daraz_all_smartphones_full.json")

with open(json_file, "r", encoding="utf-8") as f:
    try:
        data = json.load(f)
    except json.JSONDecodeError:
        text = f.read()
        text = "[" + text.strip().rstrip(",") + "]"
        data = json.loads(text)

df = pd.DataFrame(data)

# save Excel in main folder too
excel_file = os.path.join("..", os.path.basename(json_file).replace(".json", ".xlsx"))
df.to_excel(excel_file, index=False)

print(f"✅ Done! Open {excel_file} to see rows & columns.")
