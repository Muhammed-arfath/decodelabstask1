# Project 1 — Password Strength Checker

## Objective
Classify a password as WEAK, MEDIUM, or STRONG using the project brief's length, uppercase, number, and symbol checks.

## Logic
- Fails immediately if fewer than 8 characters or matches a small common-password list.
- Evaluates uppercase, lowercase, numeric, symbol, length, and whitespace criteria.
- Prints the result and actionable suggestions.
- Uses `getpass` so the typed value is not echoed. The program does not save passwords.

## Run
`python password_checker.py`

## Test examples
- `abc` → WEAK (too short)
- `Summer2026` → MEDIUM (no symbol)
- `River!Stone82` → STRONG (all checks pass)

The built-in common-password list is intentionally small and is not a substitute for checking against a reputable breached-password dataset.
