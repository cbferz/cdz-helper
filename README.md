# ЦДЗ Helper

Windows 10/11 x64 desktop assistant. The only development branch is \`main\`.

## Current features

- PySide6 desktop interface in Russian.
- Text questions and multiple image attachments.
- OCR through Tesseract (\`rus\` + \`eng\`).
- Web search through \`ddgs\` and page-text extraction.
- g4f answer generation and a separate AI review pass.
- Source list with clickable links.
- SQLite request history.
- Desktop-control foundation: screenshot capture, bounded mouse/keyboard action API, pause, manual takeover, resume and emergency stop.

## Build and downloads

Every push to \`main\` starts the Windows build. GitHub Actions creates:
- \`ЦДЗ-Helper-Setup.exe\` — Inno Setup installer.
- \`ЦДЗ-Helper-Portable.exe\` — portable executable.

Download successful builds from the repository **Releases** page. The Actions artifact is retained for 30 days.

## Requirements

- Windows 10/11 x64.
- Internet access for g4f and web search.
- OCR requires Tesseract OCR with Russian and English language data installed separately and available in PATH. Text-only mode does not require Tesseract.

## Desktop control limitations

The current control module provides a restricted automation API and UI controls for enable, pause, manual takeover, resume, stop and screenshot capture. It is not yet a full visual agent: the g4f model does not currently inspect screenshots and autonomously generate action plans. The controller does not expose shell execution, arbitrary scripts, credential entry, security bypasses or destructive system operations. PyAutoGUI failsafe is enabled.

## Known limitations

- g4f relies on third-party providers; provider availability and model support can change.
- AI verification is a second review pass, not a proof of correctness.
- Search pages can be blocked, incomplete, outdated or unreliable. Open original sources to check them.
- OCR accuracy depends on image quality and language packs.

## Local build

Run \`build_windows.bat\` on Windows with Python 3.11 x64.
