# Open Data Toolkit

A dependency-free Python utility for validating simple CSV/JSON files and measuring field completeness. Designed for local data-preparation work such as marketing reports, survey exports or public datasets.

## Use

Requires Python 3.9+.

```powershell
python tools/profile_data.py fixtures/campaign_sample.csv
python tools/profile_data.py fixtures/research_sample.json
python -m unittest discover -s tests -v
python tools/build.py
```

The profile records row count and field-level counts (missing, number, boolean, text, nested, nonfinite). CSV values are not automatically coerced to numbers, so IDs with leading zeroes remain text. The validator catches empty/duplicate headers, mismatched CSV records and malformed JSON, duplicate JSON keys or JSON shapes other than arrays of objects. It does not validate business rules, sampling bias, academic constructs, duplicate records or the truth of numeric values. Large files are read into memory; do not pass files that exceed available memory.

The fixtures intentionally contain a few missing values. They are fictional, synthetic examples and do not represent real marketing results or academic data. The deterministic build produces `dist/index.html` using only these synthetic fixtures. It never reads a user data folder or accesses the internet.

## Maintain

Keep private/client/survey datasets outside this repository. Add small synthetic test cases for actual reproducible defects, document structural assumptions, and review meaningful improvements in PRs. CI/CD checks and publishes the synthetic demonstration only if explicitly configured.

## License

See LICENSE. Keep any third-party data out of the public repository unless its license and privacy conditions permit redistribution.
