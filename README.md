# ЦДЗ Helper

Windows 10/11 x64 desktop assistant. The repository includes the Windows build workflow and Inno Setup installer definition.

## Build pipeline status

The workflow in `.github/workflows/build-windows.yml` is prepared to build:
- `ЦДЗ-Helper-Portable.exe`
- `ЦДЗ-Helper-Setup.exe`

It expects `source_bundle.zip.b64` in the repository root. The application source bundle has not yet been committed, so a successful Windows build/release is not available yet.

## Project source

The current MVP source package is provided separately in the ChatGPT conversation as `cdz_helper_source_v2_clean.zip`. It includes the PySide6 interface, g4f adapter, web search, OCR module, SQLite history and bounded desktop-control service.

## Runtime notes

- Windows 10/11 x64.
- Python 3.11 x64 is needed only for local source builds.
- Internet access is required for g4f and web search.
- OCR requires Tesseract OCR with Russian and English language data installed separately.
- g4f depends on third-party providers whose availability can change.
- Desktop automation is currently a constrained foundation with pause, manual takeover and emergency stop, not yet a full visual agent.

## Local build

Run `cdz_helper/build_windows.bat` on Windows with Python 3.11 x64.
