let downloadUrl = null;

function log(msg) {
  const el = document.getElementById("log");
  el.value += msg + "\n";
  el.scrollTop = el.scrollHeight;
}

function setExtractEnabled() {
  const file = document.getElementById("filePath").value;
  const btn = document.getElementById("extractBtn");
  if (btn) btn.disabled = !file;
}

async function selectFile() {
  const res = await window.pywebview.api.browse_file();
  if (res && res[0]) {
    const file = res[0];
    document.getElementById("filePath").value = file;
    setExtractEnabled();

    const auto = document.getElementById("autoDetect").checked;
    const v = await window.pywebview.api.extract_version_only(file, auto);
    if (v.ok) {
      document.getElementById("version").value = v.version;
      log("Detected version: " + v.version);
    } else {
      document.getElementById("version").value = "";
      log("Version not found");
    }
  }
}

async function extract() {
  const filePath = document.getElementById("filePath").value;
  const version = document.getElementById("version").value;
  const auto = document.getElementById("autoDetect").checked;

  log("Fetching configuration...");
  const res = await window.pywebview.api.extract(filePath, version, auto);

  if (res.ok) {
    downloadUrl = res.url;
    log("URL: " + res.url);
    log("Config: " + res.config);
  } else {
    log("Error: " + res.error);
  }
}

async function downloadFile() {
  const path = document.getElementById("savePath").value;
  if (!path) {
    log("Please set output file path");
    return;
  }
  if (!downloadUrl) {
    log("No download URL. Run Extract first.");
    return;
  }

  log("Downloading...");
  const res = await window.pywebview.api.download(path);

  if (res.ok) {
    log("Download complete.");
  } else {
    log("Download failed: " + (res.error || "unknown error"));
  }
}

async function browseSave() {
  const res = await window.pywebview.api.browse_save();
  if (res && res[0]) {
    document.getElementById("savePath").value = res[0];
  }
}

window.addEventListener("DOMContentLoaded", setExtractEnabled);
