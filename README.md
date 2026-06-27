# dobreprogramy.pl Installer Extractor

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Extract the real download URL from **dobreprogramy.pl** installer executables without executing them. Works by analyzing the embedded static configuration and fetching the dynamic configuration from the CDN

> **Note:** Works only for dobreprogramy's *download assistant*, like `ferro-backup-system-6628579367532161-AsystentPobierania_v1.6757.5.00.98.exe`

> **Disclaimer:** This tool is intended for educational and research purposes only. It does not bypass any security measures. It simply extracts the URL that the official installer itself fetches. The final downloaded file may still contain ads; this tool helps users avoid running the initial bundler to see the real source. Use at your own risk

## Installation

```bash
git clone https://github.com/nazarhktwitch/dobreprogramy-extractor.git
cd dobreprogramy-extractor
pip install -r requirements.txt
```

## Usage

### Download from releases

Releases for Windows are avaible at [https://github.com/nazarhktwitch/dobreprogramy-extractor/releases](https://github.com/nazarhktwitch/dobreprogramy-extractor/releases)

### CLI

```bash
python cli.py
```

### GUI

```bash
python gui.py
```

## How it works

1. The tool reads the static configuration values (`ACNM`, `URL_DYNAMIC_CONFIG`) from known analysis
2. Extracts the version string from the filename (e.g., `v6.57.0.668.104`)
3. Builds the URL: `https://d1q3xlywojqwqp.cloudfront.net/config/{ACNM}/{VERSION}`
4. Fetches the XML response
5. Parses the `<URL_PRODUCT>` tag to get the final download URL

> **Note:** This does **not** run or unpack the original installer. It only performs HTTP requests

## Contributing

Feel free to open issues or pull requests
