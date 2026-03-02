import csv
import os
from datetime import datetime

# ── CONFIG ────────────────────────────────────────────────────────────────────
SEP  = "=" * 60
LINE = "-" * 60

# ── CSV HELPERS ───────────────────────────────────────────────────────────────
def load_csv(filepath):
    """Load CSV file and return (headers, rows)."""
    try:
        with open(filepath, "r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []
            rows    = [dict(row) for row in reader]
        return headers, rows, None
    except FileNotFoundError:
        return [], [], f"File not found: {filepath}"
    except Exception as e:
        return [], [], str(e)

def save_csv(filepath, headers, rows):
    """Save cleaned data to a new CSV file."""
    try:
        with open(filepath, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)
        return None
    except Exception as e:
        return str(e)

# ── DISPLAY ───────────────────────────────────────────────────────────────────
def print_banner():
    print()
    print(SEP)
    print("          🧹  CSV DATA CLEANER  🧹")
    print("   Remove duplicates · Fix nulls · Trim · Export")
    print(SEP)
    print()

def print_help():
    print("  COMMANDS:")
    print("  load <file>    -> Load a CSV file")
    print("  preview        -> Preview first 5 rows")
    print("  info           -> Show columns, types, missing values")
    print("  clean          -> Run all cleaning steps")
    print("  duplicates     -> Remove duplicate rows")
    print("  trim           -> Trim whitespace from all cells")
    print("  fillnull <v>   -> Fill empty cells     e.g. fillnull N/A")
    print("  dropnull       -> Drop rows with any empty cell")
    print("  renamecols     -> Clean up column names")
    print("  save           -> Save cleaned data to new file")
    print("  help           -> Show this menu")
    print("  quit           -> Exit")
    print()

def preview_data(headers, rows, n=5):
    if not rows:
        print("\n  No data loaded.\n")
        return

    print(f"\n  Preview — first {min(n, len(rows))} of {len(rows)} rows:\n")
    # print header
    header_line = "  " + " | ".join(f"{h[:14]:<14}" for h in headers[:6])
    print(header_line)
    print("  " + "-" * (len(header_line) - 2))

    for row in rows[:n]:
        line = "  " + " | ".join(
            f"{str(row.get(h, ''))[:14]:<14}" for h in headers[:6]
        )
        print(line)

    if len(headers) > 6:
        print(f"\n  (Showing 6 of {len(headers)} columns)")
    print()

def show_info(headers, rows):
    if not rows:
        print("\n  No data loaded.\n")
        return

    print(f"\n  Dataset Info:")
    print(f"  Rows    : {len(rows)}")
    print(f"  Columns : {len(headers)}")
    print()
    print(f"  {'Column':<20} {'Non-empty':<12} {'Empty':<8} Sample Value")
    print(LINE)

    for h in headers:
        values    = [row.get(h, "") for row in rows]
        non_empty = sum(1 for v in values if str(v).strip())
        empty     = len(values) - non_empty
        sample    = next((str(v)[:20] for v in values if str(v).strip()), "—")
        print(f"  {h[:20]:<20} {non_empty:<12} {empty:<8} {sample}")
    print()

# ── CLEANING OPERATIONS ───────────────────────────────────────────────────────
def remove_duplicates(rows):
    """Remove exact duplicate rows."""
    before  = len(rows)
    seen    = set()
    cleaned = []
    for row in rows:
        key = tuple(sorted(row.items()))
        if key not in seen:
            seen.add(key)
            cleaned.append(row)
    removed = before - len(cleaned)
    print(f"\n  Removed {removed} duplicate row(s). {len(cleaned)} rows remain.\n")
    return cleaned

def trim_whitespace(headers, rows):
    """Trim leading/trailing whitespace from all cells."""
    cleaned = []
    for row in rows:
        cleaned.append({h: str(row.get(h, "")).strip() for h in headers})
    print(f"\n  Trimmed whitespace from all {len(rows)} rows.\n")
    return cleaned

def fill_null(headers, rows, fill_value="N/A"):
    """Replace empty cells with a fill value."""
    count = 0
    cleaned = []
    for row in rows:
        new_row = {}
        for h in headers:
            val = str(row.get(h, "")).strip()
            if not val:
                new_row[h] = fill_value
                count += 1
            else:
                new_row[h] = row[h]
        cleaned.append(new_row)
    print(f"\n  Filled {count} empty cell(s) with '{fill_value}'.\n")
    return cleaned

def drop_null_rows(headers, rows):
    """Drop rows that have any empty cell."""
    before  = len(rows)
    cleaned = [
        row for row in rows
        if all(str(row.get(h, "")).strip() for h in headers)
    ]
    removed = before - len(cleaned)
    print(f"\n  Removed {removed} row(s) with empty cells. {len(cleaned)} rows remain.\n")
    return cleaned

def clean_column_names(headers):
    """Standardize column names: lowercase, replace spaces with underscores."""
    new_headers = []
    for h in headers:
        clean = h.strip().lower().replace(" ", "_").replace("-", "_")
        clean = "".join(c for c in clean if c.isalnum() or c == "_")
        new_headers.append(clean)

    changes = [(old, new) for old, new in zip(headers, new_headers) if old != new]
    if changes:
        print(f"\n  Renamed {len(changes)} column(s):")
        for old, new in changes:
            print(f"    '{old}' -> '{new}'")
    else:
        print("\n  Column names are already clean!")
    print()
    return new_headers

def run_all_cleaning(headers, rows):
    """Run all cleaning steps in sequence."""
    print("\n  Running all cleaning steps...\n")
    print(f"  Before: {len(rows)} rows, {len(headers)} columns")
    print(LINE)

    headers = clean_column_names(headers)
    rows    = trim_whitespace(headers, rows)
    rows    = remove_duplicates(rows)
    rows    = fill_null(headers, rows, "N/A")

    print(LINE)
    print(f"  After:  {len(rows)} rows, {len(headers)} columns")
    print("  All done! Type 'save' to export the cleaned file.\n")
    return headers, rows

# ── MAIN LOOP ─────────────────────────────────────────────────────────────────
def main():
    print_banner()
    print_help()

    headers  = []
    rows     = []
    filepath = ""

    while True:
        try:
            raw = input("csv> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n  Goodbye! 🧹\n")
            break

        if not raw:
            continue

        parts = raw.split(None, 1)
        cmd   = parts[0].lower()
        arg   = parts[1].strip() if len(parts) > 1 else ""

        if cmd in ("quit", "exit", "q"):
            print("\n  Goodbye! 🧹\n")
            break

        elif cmd == "help":
            print_help()

        elif cmd == "load":
            path = arg or input("  File path: ").strip().strip('"')
            path = os.path.expanduser(path)
            h, r, err = load_csv(path)
            if err:
                print(f"\n  Error: {err}\n")
            else:
                headers, rows, filepath = h, r, path
                print(f"\n  Loaded: {len(rows)} rows, {len(headers)} columns")
                print(f"  File: {path}\n")

        elif cmd == "preview":
            preview_data(headers, rows)

        elif cmd == "info":
            show_info(headers, rows)

        elif cmd == "clean":
            if not rows:
                print("\n  No data loaded. Use 'load <file>' first.\n")
            else:
                headers, rows = run_all_cleaning(headers, rows)

        elif cmd == "duplicates":
            if not rows: print("\n  No data loaded.\n")
            else: rows = remove_duplicates(rows)

        elif cmd == "trim":
            if not rows: print("\n  No data loaded.\n")
            else: rows = trim_whitespace(headers, rows)

        elif cmd == "fillnull":
            if not rows: print("\n  No data loaded.\n")
            else:
                fill_val = arg or "N/A"
                rows = fill_null(headers, rows, fill_val)

        elif cmd == "dropnull":
            if not rows: print("\n  No data loaded.\n")
            else: rows = drop_null_rows(headers, rows)

        elif cmd == "renamecols":
            if not headers: print("\n  No data loaded.\n")
            else:
                new_headers = clean_column_names(headers)
                # update rows with new header keys
                rows    = [{new: row.get(old, "") for old, new in zip(headers, new_headers)} for row in rows]
                headers = new_headers

        elif cmd == "save":
            if not rows:
                print("\n  No data to save.\n")
            else:
                base     = os.path.splitext(filepath)[0] if filepath else "output"
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                out_path  = f"{base}_cleaned_{timestamp}.csv"
                err = save_csv(out_path, headers, rows)
                if err:
                    print(f"\n  Error saving: {err}\n")
                else:
                    print(f"\n  Saved {len(rows)} rows to:\n  {out_path}\n")

        else:
            print(f"\n  Unknown command '{cmd}'. Type 'help'.\n")

if __name__ == "__main__":
    main()