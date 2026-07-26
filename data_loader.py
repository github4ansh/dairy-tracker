"""
data_loader.py
──────────────
Handles reading the Excel workbook (local or Google Drive) and
provides per-section lookup functions keyed by Tag No.

Each fetch_* function is a BOILERPLATE stub.  Replace the dummy-dict
logic with real pandas queries once the Excel column mapping is final.
"""

import os
import yaml
import pandas as pd
import streamlit as st
from datetime import date, timedelta

# ──────────────────────────────────────────────────────────────
# CONFIG
# ──────────────────────────────────────────────────────────────

def load_config(path: str = "config.yaml") -> dict:
    with open(path, "r") as f:
        return yaml.safe_load(f)


# ──────────────────────────────────────────────────────────────
# EXCEL LOADERS  (cached by Streamlit)
# ──────────────────────────────────────────────────────────────

def _load_from_local(file_path: str) -> dict[str, pd.DataFrame]:
    """Read all sheets from a local Excel file into a dict of DataFrames."""
    # TODO: implement actual read once Excel structure is confirmed
    # xls = pd.ExcelFile(file_path, engine="openpyxl")
    # return {sheet: xls.parse(sheet) for sheet in xls.sheet_names}
    return {}


def _load_from_gdrive(file_id: str, auth_method: str, key_path: str | None = None) -> dict[str, pd.DataFrame]:
    """
    Download Excel from Google Drive, then read all sheets.

    For public_link: uses gdown to download by file_id.
    For service_account: uses google-api-python-client with a service account key.
    """
    # TODO: implement Google Drive download
    #
    # PUBLIC LINK approach (simplest):
    #   import gdown
    #   url = f"https://drive.google.com/uc?id={file_id}"
    #   output = "/tmp/dairy_master.xlsx"
    #   gdown.download(url, output, quiet=True)
    #   return _load_from_local(output)
    #
    # SERVICE ACCOUNT approach:
    #   from google.oauth2 import service_account
    #   from googleapiclient.discovery import build
    #   from googleapiclient.http import MediaIoBaseDownload
    #   creds = service_account.Credentials.from_service_account_file(key_path, ...)
    #   service = build("drive", "v3", credentials=creds)
    #   request = service.files().get_media(fileId=file_id)
    #   ... download to /tmp, then read with _load_from_local
    #
    return {}


@st.cache_data(ttl=300, show_spinner="Refreshing data from Excel …")
def load_workbook(config: dict | None = None) -> dict[str, pd.DataFrame]:
    """
    Master loader – reads config, picks the right source, returns
    {sheet_name: DataFrame}.  Cached with TTL from config.
    """
    if config is None:
        config = load_config()

    source = config.get("data_source", "local")

    if source == "local":
        return _load_from_local(config["local"]["file_path"])
    elif source == "gdrive":
        gd = config["gdrive"]
        return _load_from_gdrive(gd["file_id"], gd["auth_method"],
                                  gd.get("service_account_key_path"))
    else:
        st.error(f"Unknown data_source '{source}' in config.yaml")
        return {}


# ──────────────────────────────────────────────────────────────
# DUMMY DATA  (tag 9999) – acts as stand-in until real Excel is wired
# ──────────────────────────────────────────────────────────────

DUMMY_COW_PROFILE = {
    "tag_no": 9999,
    "name": "Lakshmi",
    "date_of_birth": date(2019, 3, 15),
    "age_years": 7,
    "age_months": 4,
    "dam_name": "Ganga",
    "dam_yield": 4850.5,
    "sire_name": "Sultan HF-2241",
    "adapted_machine_milking": "Y",
    "images": {
        "front": None,   # path or URL when available
        "back": None,
        "side": None,
    },
}

DUMMY_CALVING = [
    {
        "lactation_no": 1,
        "services_per_conception": 2,
        "date_of_calving": date(2022, 1, 10),
        "calf_weight_kg": 28.5,
        "rop": "Y",
        "lactation_length_days": 305,
        "lactation_start": date(2022, 1, 10),
        "lactation_end": date(2022, 11, 11),
        "total_yield_ltrs": 3920.0,
        "avg_yield_per_day": 12.85,
    },
    {
        "lactation_no": 2,
        "services_per_conception": 1,
        "date_of_calving": date(2023, 6, 22),
        "calf_weight_kg": 31.0,
        "rop": "Y",
        "lactation_length_days": 310,
        "lactation_start": date(2023, 6, 22),
        "lactation_end": date(2024, 4, 28),
        "total_yield_ltrs": 4350.0,
        "avg_yield_per_day": 14.03,
    },
    {
        "lactation_no": 3,
        "services_per_conception": 3,
        "date_of_calving": date(2025, 2, 5),
        "calf_weight_kg": 30.0,
        "rop": "N",
        "lactation_length_days": 172,  # ongoing
        "lactation_start": date(2025, 2, 5),
        "lactation_end": None,  # still in milk
        "total_yield_ltrs": 2580.0,
        "avg_yield_per_day": 15.0,
    },
]

DUMMY_BREEDING = [
    {
        "date_of_heat": date(2024, 10, 5),
        "particular_of_heat_action": "Standing Heat – Strong signs",
        "ai_done": "Y",
        "ai_done_by": "Dr. Ramesh Kumar",
        "hdr_reading": 88.5,
        "treated_by": "Dr. Ramesh Kumar",
        "location_of_ai": "Parlour Bay 3",
    },
    {
        "date_of_heat": date(2024, 11, 2),
        "particular_of_heat_action": "Repeat Heat – Mild signs",
        "ai_done": "Y",
        "ai_done_by": "Dr. Suresh Yadav",
        "hdr_reading": 76.2,
        "treated_by": "Dr. Suresh Yadav",
        "location_of_ai": "Parlour Bay 1",
    },
    {
        "date_of_heat": date(2024, 11, 25),
        "particular_of_heat_action": "Standing Heat – Strong signs",
        "ai_done": "Y",
        "ai_done_by": "Dr. Ramesh Kumar",
        "hdr_reading": 92.0,
        "treated_by": "Dr. Ramesh Kumar",
        "location_of_ai": "Parlour Bay 3",
    },
]

DUMMY_PREGNANCY = {
    "pregnant": "Y",
    "months_pregnant": 8,
    "due_date": date(2025, 8, 25),
    "service_per_conception": 3,
}


# ──────────────────────────────────────────────────────────────
# FETCH FUNCTIONS  (one per dashboard section)
#
#   Each returns structured data for a single tag_no.
#   Currently returns dummy data for tag 9999.
#   TODO: replace with real DataFrame lookups.
# ──────────────────────────────────────────────────────────────

def fetch_cow_profile(tag_no: int, workbook: dict[str, pd.DataFrame]) -> dict | None:
    """
    Return the basic profile dict for the given tag, or None if not found.

    TODO: implement real lookup, e.g.:
        master_df = workbook.get("Master Database")
        row = master_df[master_df["Tag No"] == tag_no]
        if row.empty:
            return None
        r = row.iloc[0]
        return { "tag_no": r["Tag No"], "name": r["Name"], ... }
    """
    if tag_no == 9999:
        return DUMMY_COW_PROFILE
    return None


def fetch_calving_details(tag_no: int, workbook: dict[str, pd.DataFrame]) -> list[dict]:
    """
    Return a list of calving / lactation records for the tag.
    Lactation start/end dates are derived from Milk Yield Master sheet.

    TODO: implement real lookup joining Calving Details + Milk Yield Master.
    """
    if tag_no == 9999:
        return DUMMY_CALVING
    return []


def fetch_breeding_details(tag_no: int, workbook: dict[str, pd.DataFrame]) -> list[dict]:
    """
    Return current-lactation breeding / heat records for the tag.

    TODO: implement real lookup from Breeding Details sheet.
    """
    if tag_no == 9999:
        return DUMMY_BREEDING
    return []


def fetch_pregnancy_details(tag_no: int, workbook: dict[str, pd.DataFrame]) -> dict | None:
    """
    Return pregnancy status dict for the tag, or None.

    TODO: implement real lookup from Pregnancy Details or Master sheet.
    """
    if tag_no == 9999:
        return DUMMY_PREGNANCY
    return None
