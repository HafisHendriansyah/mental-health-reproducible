#!/usr/bin/env bash
set -euo pipefail

echo "Verifying raw dataset checksums..."

sha256sum -c data/raw/SHA256SUMS

echo "All dataset checksums verified successfully."
