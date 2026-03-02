# 🧹 CSV Data Cleaner

A command-line tool to clean messy CSV files — remove duplicates, fix missing values, trim whitespace, and export cleaned data. No packages needed!

---

## ✨ Features

| Feature | Detail |
|---|---|
| **Remove duplicates** | Detect and remove exact duplicate rows |
| **Trim whitespace** | Clean up extra spaces in all cells |
| **Fill empty cells** | Replace blanks with a custom value |
| **Drop null rows** | Remove rows with any missing data |
| **Clean column names** | Lowercase, underscores, no spaces |
| **Preview** | See first 5 rows before cleaning |
| **Info** | Column stats — empty counts, sample values |
| **Export** | Save cleaned CSV with timestamp |
| **No packages** | Pure Python standard library! |

---

## 🚀 How to Run

```bash
python csv_cleaner.py
```

---

## 🖥️ Usage

```
csv> load data.csv         -> load a CSV file
csv> preview               -> see first 5 rows
csv> info                  -> column stats
csv> clean                 -> run ALL cleaning steps
csv> duplicates            -> remove duplicate rows only
csv> trim                  -> trim whitespace only
csv> fillnull N/A          -> fill empty cells with N/A
csv> dropnull              -> drop rows with empty cells
csv> renamecols            -> clean column names
csv> save                  -> export cleaned file
csv> quit                  -> exit
```

---

## 📁 Project Structure

```
csv-data-cleaner/
├── csv_cleaner.py       ← main script
└── README.md
```

---

## 🌱 Ideas to Extend

- [ ] Add pandas version for large files
- [ ] Detect and convert data types automatically
- [ ] Merge multiple CSV files
- [ ] Build a Flask web version with drag and drop

---

## 📄 License

MIT — free to use, modify, and share.