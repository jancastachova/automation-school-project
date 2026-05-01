import os
import pandas as pd
import sys

script_dir = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(script_dir, "data")
excel_file = None

found = False
for root, dirs, files in os.walk(script_dir):
    for file in files:
        if file.startswith("Weather") and file.endswith((".xls", ".xlsx")):
            excel_file = os.path.join(root, file)
            found = True
            break
    if found:
        break

if excel_file is None:
    print("Excel file not found in the script folder")
    sys.exit()

# Load the Excel file
df = pd.read_excel(excel_file, header=3)

os.makedirs(data_folder, exist_ok=True)

columns_to_extract = [
    ('Max. T.', os.path.join(data_folder, "maxTemp.tr")),
    ('Min. T.', os.path.join(data_folder, "minTemp.tr")),
    ('Dry T.', os.path.join(data_folder, "dryTemp.tr")),
    ('Hum.', os.path.join(data_folder, "humidity.tr")),
    ('Rain', os.path.join(data_folder, "rain.tr"))
]

def extract_column_to_tr(column_list, data, max_rows=None):
    for col_name, output_file in column_list:
        if col_name in data.columns:
            # Take only the first `max_rows` rows
            clean_data = pd.to_numeric(data[col_name].iloc[:max_rows], errors='coerce').dropna()
            
            clean_data.to_csv(output_file, index=False, header=False)
            print(f"Extracted '{col_name}' => '{output_file}'")
        else:
            print(f"Column '{col_name}' not found in Excel sheet")


extract_column_to_tr(columns_to_extract, df, max_rows=33)


