#!/usr/bin/env bash
set -euo pipefail

BASE_URL="http://localhost:8080"
NOMENCLATURE_ID="flour" 

OUT_FILE="report.md"



BEFORE=$(curl -s -X GET "$BASE_URL/api/domain/storage_manager" -H "Accept: application/json")
CLEAN=$(curl -s -w "\n%{http_code}\n" -X DELETE "$BASE_URL/api/domain/${NOMENCLATURE_ID}?force=true")
AFTER=$(curl -s -X GET "$BASE_URL/api/domain/storage_manager" -H "Accept: application/json")

{
  echo "# Отчёт очистки муки"
  echo
  echo "- **Дата:** $(date -Iseconds)"
  echo "- **Base URL:** \`$BASE_URL\`"
  echo "- **Nomenclature ID:** \`$NOMENCLATURE_ID\`"
  echo
  echo "---"
  echo
  echo "## 1) storage manager before cleaning"
  echo
  echo '```json'
  echo "$BEFORE"
  echo '```'
  echo
  echo "## 2) cleaning flour"
  echo
  echo '```json'
  echo "$CLEAN"
  echo '```'
  echo
  echo "## 3) storage manager after cleaning"
  echo
  echo '```json'
  echo "$AFTER"
  echo '```'
} > "$OUT_FILE"

echo "Report saved: $OUT_FILE"