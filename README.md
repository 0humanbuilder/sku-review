# SKU Review

Before importing a supplier catalog, check which product IDs disappeared, which are new and which occur more than once. This Python script reads two files locally and prints a JSON report. It makes no network requests and leaves the input files alone.

## Try the sample

Download the repository as a ZIP, extract it and open a terminal in the extracted directory. Use Python 3.9 or later. No packages to install.

```sh
python3 sku_review.py before.csv after.csv
python3 -m unittest -v
```

The example switches from a comma-separated store export to a semicolon-separated supplier feed. Four things deserve review.

| Finding | What to check |
|---|---|
| 002 missing | Did the supplier discontinue the tea or omit a row? |
| 003 appears twice | Check whether the two filters need separate variant codes. |
| 004 added | Confirm the spoon is meant to be listed. |
| Record 6 blank SKU | Assign the tray a code before importing. |

## Use your own data

```sh
python3 sku_review.py old.csv new.csv --key "Variant SKU" > review.json
```

Use UTF-8 files with a single-line header and one or more columns. For a supplier with a different header, add `--after-key "Item Code"`. Empty lines in a single-column file count as blank records. The script infers comma, semicolon or tab separators independently. It trims outer whitespace and preserves case and leading zeros. Record numbers count the header as 1.

Review the output before acting. A repeated SKU may represent intentional warehouse rows. The tool compares identifier coverage only. It does not compare prices, quantities or descriptions.

## Custom export checks

For two exports with different headers or a custom matching rule, an AI-assisted mapping and sample validation report starts at US$15. To request a quote, open an issue with the header names, approximate row count and a fictional example. Keep real inventory, customer data, credentials and payment details private.
