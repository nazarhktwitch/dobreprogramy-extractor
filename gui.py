import webview
import os
from core import extract_version_from_filename, fetch_download_url, download_file

class API:
    def __init__(self):
        self.download_url = None

    def browse_file(self):
        return webview.windows[0].create_file_dialog(
            webview.OPEN_DIALOG,
            allow_multiple=False,
            file_types=("Executable (*.exe)",)
        )

    def browse_save(self):
        return webview.windows[0].create_file_dialog(
            webview.SAVE_DIALOG,
            save_filename="setup.exe"
        )

    def extract_version_only(self, exe_path, auto):
        try:
            if not exe_path or not os.path.isfile(exe_path):
                return {"ok": False}
            version = extract_version_from_filename(exe_path) if auto else None
            if not version:
                return {"ok": False}
            return {"ok": True, "version": version}
        except Exception:
            return {"ok": False}

    def extract(self, exe_path, version, auto_detect):
        try:
            if not exe_path or not os.path.isfile(exe_path):
                return {"ok": False, "error": "Invalid file"}

            if auto_detect or not version:
                version = extract_version_from_filename(exe_path)

            if not version:
                return {"ok": False, "error": "Version not found"}

            url, config = fetch_download_url(version, exe_path)

            if not url:
                return {"ok": False, "error": f"Failed: {config}"}

            self.download_url = url
            return {"ok": True, "url": url, "config": config, "version": version}

        except Exception as e:
            return {"ok": False, "error": str(e)}

    def download(self, output_path):
        try:
            if not self.download_url:
                return {"ok": False, "error": "No URL"}
            if not output_path:
                return {"ok": False, "error": "No output path"}

            success, err = download_file(self.download_url, output_path)
            if not success:
                return {"ok": False, "error": err}

            return {"ok": True}

        except Exception as e:
            return {"ok": False, "error": str(e)}


if __name__ == "__main__":
    api = API()
    webview.create_window(
        "dobreprogramy.pl Extractor",
        "web/index.html",
        js_api=api,
        width=1300,
        height=800,
        resizable=True
    )
    webview.start()
