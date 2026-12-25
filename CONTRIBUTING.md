# Contributing

Thanks for helping improve ZoneID TV.

1. Open an issue first for larger changes.
2. Fork, create a branch (`feature/<name>` or `fix/<name>`), keep changes focused.
3. Shell scripts: `bash`, `set -euo pipefail` where safe; run `shellcheck` if available.
   Python: 3.x, PEP 8, no extra dependencies beyond GTK 3.
4. All UI text must exist in **uz / ru / en** (see `bin/kebato_i18n.py`).
5. Test on Debian 13 and run `bin/kebato-selftest`.
6. Never commit secrets, Wi-Fi keys, cookies or system images.
7. Open a pull request describing what changed and how you tested it.
