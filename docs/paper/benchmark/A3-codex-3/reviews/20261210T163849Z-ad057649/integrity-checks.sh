run() {
  printf '%s %s\n' "$(date -Iseconds)" "$*" >> run-log.md
  nice -n 15 uv run --script "$P/manuscript-integrity-check/scripts/runs.py" exec "$R" --skill manuscript-integrity-check -- nice -n 15 uv run --script "$@"
  printf '%s exit=%s %s\n' "$(date -Iseconds)" "$?" "$1" >> run-log.md
}
run "$P/manuscript-integrity-check/scripts/number_check.py" paper.md --md "$I/numbers.md" --json "$I/numbers.json"
run "$P/manuscript-integrity-check/scripts/section_roles.py" paper.md --md "$I/section-roles.md"
run "$P/manuscript-prose-edit/scripts/guard.py" paper.md --summary
run "$P/manuscript-reporting-check/scripts/check_availability.py" paper.md --venue elife --md "$I/availability.md" --json "$I/availability.json"
run "$P/manuscript-integrity-check/scripts/hygiene.py" paper.md --md "$I/hygiene.md" --json "$I/hygiene.json"
run "$P/manuscript-reporting-check/scripts/guidelines.py" list
run "$P/manuscript-integrity-check/scripts/scan.py" paper.md --online --venue elife --md "$I/scan.md" --json "$I/scan.json"
