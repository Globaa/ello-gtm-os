#!/bin/sh
# Send the Week 4 test rows to the n8n webhook, one at a time.
# Usage: sh n8n/send-test-rows.sh '<webhook URL>'
# The URL is passed in, never stored. Test URL: click "Listen for test event" before EACH row.
# Production URL (/webhook/): the workflow must be Active; all rows go in one go.
# Rows are made-up test data (example.com), not leads.
set -eu
URL="$1"
send() {
  printf '%s\n  -> ' "$1"
  curl -sS -X POST "$URL" -H 'Content-Type: application/json' -d "$1" -w ' (HTTP %{http_code})\n'
  if [ "${STEP:-}" = 1 ]; then printf 'Press Enter for the next row...'; read _; fi
}
send '{"first_name":"Test","last_name":"Hot","job_title":"Owner","company":"Test Foods Ltd","email":"hot@example.com","linkedin_url":"https://www.linkedin.com/in/test-hot","fit_score":85}'
send '{"first_name":"Test","last_name":"Other","job_title":"Owner","company":"Test Retail Ltd","email":"other@example.com","linkedin_url":"https://www.linkedin.com/in/test-other","fit_score":40}'
send '{"first_name":"Test","last_name":"Review","job_title":"Owner","company":"Test Clinic Ltd","email":"","linkedin_url":"https://www.linkedin.com/in/test-review","fit_score":85}'
