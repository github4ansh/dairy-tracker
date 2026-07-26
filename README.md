# 🐄 Dairy Cow Dashboard

Mobile-friendly Streamlit app that looks up cow records by RFID Tag No.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
streamlit run app.py
```

Open `http://localhost:8501` on your phone (same Wi-Fi) or browser.  
Try tag **9999** to see the demo data.

## Configuration

Edit `config.yaml` to switch data sources:

### Local Excel
```yaml
data_source: "local"
local:
  file_path: "data/dairy_master.xlsx"
```

### Google Drive (public link)
1. In Drive, right-click the Excel → Share → "Anyone with link"
2. Copy the file ID from the URL:  
   `https://drive.google.com/file/d/`**`<FILE_ID>`**`/view`
3. Update config:
```yaml
data_source: "gdrive"
gdrive:
  file_id: "<paste FILE_ID here>"
  auth_method: "public_link"
```

### Google Drive (service account — private files)
1. Create a service account in GCP Console
2. Share the Drive file with the service account email
3. Download the JSON key and place it at `credentials/service_account.json`
4. Update config:
```yaml
data_source: "gdrive"
gdrive:
  file_id: "<FILE_ID>"
  auth_method: "service_account"
  service_account_key_path: "credentials/service_account.json"
```

## Wiring Real Data

All data functions live in `data_loader.py`. Each `fetch_*` function has a
TODO comment showing exactly where to add the real pandas lookup. The steps:

1. Update sheet name mappings in `config.yaml` → `sheets:` section  
2. Uncomment `_load_from_local()` to actually read the Excel  
3. In each `fetch_*` function, replace the dummy-dict return with a
   DataFrame filter using the column names from your Excel  

## Project Structure

```
dairy-dashboard/
├── app.py              # Streamlit UI — all rendering logic
├── data_loader.py      # Data layer — Excel loading + lookup functions
├── config.yaml         # Data source & sheet name config
├── requirements.txt
└── README.md
```
