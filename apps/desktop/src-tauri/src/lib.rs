//! Vaqard desktop app: the web app (apps/web) in a native window with screenshot protection.
//!
//! - Windows: the window is excluded from capture (`contentProtected` in tauri.conf.json, which calls
//!   SetWindowDisplayAffinity). Screenshots, Snipping Tool, recorders and screen sharing show it black or leave it out.
//! - macOS: the same setting marks the window "not shared". Older capture tools respect that; ScreenCaptureKit on
//!   macOS 15.4+ ignores it, so this is best effort, backed by the recorder check below.
//! - Linux: no capture-blocking API exists. The recorder check, blur on focus loss and the audit log are what remain.
//!
//! `capture_risk` lists running screen recorders so the web app can blank documents and audit it.

use serde::Serialize;
use sysinfo::{ProcessRefreshKind, RefreshKind, System};

/// Process names (lower-case, without ".exe") of dedicated screen-capture and recording tools.
/// Meeting apps are left out: being open is not the same as sharing, and blanking for them would be noise.
const RECORDERS: &[&str] = &[
    "obs", "obs64", "obs32", "obs-studio", "streamlabs obs", "screenflow", "camtasia", "camtasiastudio",
    "camtasia studio", "loom", "snagit32", "snagiteditor", "snagit", "sharex", "bandicam", "bdcam", "fraps",
    "action", "screenrec", "kazam", "simplescreenrecorder", "vokoscreen", "vokoscreenng", "peek", "kooha",
    "gpu-screen-recorder", "recordmydesktop", "gtk-recordmydesktop", "wf-recorder", "screen studio", "cleanshot x",
    "kap", "capto", "monosnap", "screenpresso", "icecream screen recorder", "flameshot", "spectacle",
];

#[derive(Serialize)]
struct ClientInfo {
    os: &'static str,
    content_protected: bool,
}

#[tauri::command]
fn client_info() -> ClientInfo {
    let os = std::env::consts::OS;
    ClientInfo { os, content_protected: os == "windows" || os == "macos" }
}

#[tauri::command]
fn capture_risk() -> Vec<String> {
    let Ok(sys) = System::new_with_specifics(RefreshKind::nothing().with_processes(ProcessRefreshKind::nothing()))
    else {
        return Vec::new(); // process list unavailable: report nothing rather than fail the window
    };
    let mut found: Vec<String> = Vec::new();
    for process in sys.processes().values() {
        let name = process.name().to_string_lossy().to_lowercase();
        let name = name.strip_suffix(".exe").unwrap_or(&name).to_string();
        if RECORDERS.contains(&name.as_str()) && !found.contains(&name) {
            found.push(name);
        }
    }
    found
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![client_info, capture_risk])
        .run(tauri::generate_context!())
        .expect("error while running the Vaqard desktop app");
}
