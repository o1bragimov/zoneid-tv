# Security Policy

## Reporting a vulnerability

Please do **not** open a public issue for security problems. Use GitHub's
[private vulnerability reporting](https://github.com/o1bragimov/zoneid-tv/security/advisories/new)
or contact the author via [zoneid.uz](https://zoneid.uz).

## Secrets

This repository must never contain Wi-Fi passwords, password hashes, browser cookies,
tokens or full system images. Backups made with `kebato-usb-backup` intentionally exclude them.
Full-system archives (`*.tar.zst`, `*.iso`) are git-ignored; keep them private.
