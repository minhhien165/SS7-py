import os
import json
import pandas as pd

script_dir = os.path.dirname(os.path.abspath(__file__))
log_folder = os.path.join(script_dir, "logs") 

all_records = []

for filename in os.listdir(log_folder):
    if filename.endswith(".json"):
        file_path = os.path.join(log_folder, filename)

        date_str = filename.replace("log_", "").replace(".json", "")
        log_date = pd.to_datetime(date_str).date()

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        data['date'] = log_date
        all_records.append(data)

df = pd.DataFrame(all_records)
report = df.groupby("date")["duration"].sum().reset_index()
report.to_csv(os.path.join(script_dir, "report_duration_by_date.csv"), index=False)

print("Báo cáo đã được tạo thành công!")
print(report)
