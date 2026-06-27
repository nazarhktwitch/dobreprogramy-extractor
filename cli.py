#!/usr/bin/env python3

import os
import sys

from core import extract_version_from_filename, fetch_download_url, download_file

def get_user_input(prompt, default=None):
    """Get input with optional default value"""
    if default:
        prompt = f"{prompt} [{default}]: "
    else:
        prompt = f"{prompt}: "
    value = input(prompt).strip()
    return value if value else default


def main():
    print("=" * 60)
    print("  dobreprogramy.pl Installer URL Extractor")
    print("=" * 60)
    print("This tool extracts the actual download URL from dobreprogramy.pl")
    print("installer files without executing them\n")

    # Get path to .exe
    while True:
        exe_path = get_user_input("Enter path to executable")
        if not exe_path:
            print("Path cannot be empty. Try again")
            continue
        if not os.path.isfile(exe_path):
            print("File not found. Try again")
            continue
        break

    # Extract version
    version = extract_version_from_filename(exe_path)
    if version:
        print(f"Detected version: {version}")
        use_detected = get_user_input("Use this version? (y/n)", "y").lower()
        if use_detected != 'y':
            version = None

    if not version:
        version = get_user_input("Enter version manually (e.g., v6.57.0.668.104)")
        if not version:
            print("Version is required. Exiting")
            sys.exit(1)

    # Fetch config
    print(f"\nFetching configuration for version {version}...")
    download_url, config_url = fetch_download_url(version, exe_path)
    if not download_url:
        print(f"Failed: {config_url}")
        sys.exit(1)

    print(f"Configuration fetched from: {config_url}")
    print(f"\nDownload URL: {download_url}")

    # Ask to download
    download_choice = get_user_input("\nDownload now? (y/n)", "n").lower()
    if download_choice == 'y':
        output_name = get_user_input("Output filename", "setup.exe")
        print(f"Downloading to {output_name}...")
        if download_file(download_url, output_name):
            print(f"Download complete: {output_name}")
        else:
            print("Download failed")
    else:
        print("\nDone. You can use the URL manually")

if __name__ == "__main__":
    main()
