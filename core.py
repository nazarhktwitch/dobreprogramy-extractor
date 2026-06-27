import re
import os
import requests
import xml.etree.ElementTree as ET
from typing import Optional, Tuple

URL_DYNAMIC_CONFIG = "https://d1q3xlywojqwqp.cloudfront.net/config"
ACNM = "dobreprogramy.pl"

def extract_version_from_filename(filename: str) -> Optional[str]:
    basename = os.path.basename(filename)
    name = os.path.splitext(basename)[0]
    match = re.search(r'(v?\d+(?:\.\d+)+)', name)
    return match.group(1) if match else None

def fetch_download_url(version: Optional[str] = None, exe_path: Optional[str] = None) -> Tuple[Optional[str], Optional[str]]:
    if exe_path and not version:
        version = extract_version_from_filename(exe_path)

    if version:
        config_url = f"{URL_DYNAMIC_CONFIG}/{ACNM}/{version}"
    else:
        config_url = f"{URL_DYNAMIC_CONFIG}/{ACNM}/"

    try:
        resp = requests.get(config_url, timeout=10)
        resp.raise_for_status()
        root = ET.fromstring(resp.text)
        url_product = root.findtext("URL_PRODUCT")
        if url_product:
            return url_product, config_url
        return None, "XML did not contain URL_PRODUCT tag"
    except Exception as e:
        return None, f"Request failed: {e}"

def download_file(url: str, output_path: str) -> Tuple[bool, Optional[str]]:
    """Returns (success, error_message)"""
    try:
        print(f"[DOWNLOAD] URL: {url}")
        with requests.get(url, stream=True, timeout=30) as r:
            print(f"[DOWNLOAD] Status: {r.status_code}")
            r.raise_for_status()
            with open(output_path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
        return True, None
    except Exception as e:
        return False, str(e)
