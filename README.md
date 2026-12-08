# Colour Contrast Checker

![Python](https://img.shields.io/badge/python-3.8%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Stdlib](https://img.shields.io/badge/stdlib-only-orange)

Check whether a foreground/background colour pair is readable, using the WCAG 2.1 contrast ratio.

## Features

- Computes the exact WCAG 2.1 contrast ratio (1.0–21.0) for any two hex colours
- Pass/fail verdicts for AA and AAA, for normal and large text
- Accepts 3- or 6-digit hex, with or without `#`
- `--suggest` recommends a black or white foreground that passes AA when a pair fails

## How to Run

```bash
python3 color_contrast_checker.py '#1a1a1a' '#ffffff'
python3 color_contrast_checker.py 000000 ffffff
python3 color_contrast_checker.py '#ff0000' '#ffffff' --suggest
```

## Example Output

```
$ python3 color_contrast_checker.py '#1a1a1a' '#ffffff'
Foreground: #1A1A1A  Background: #FFFFFF
Contrast ratio: 17.40:1
  AA  normal text (4.5:1): PASS
  AA  large text  (3.0:1): PASS
  AAA normal text (7.0:1): PASS
  AAA large text  (4.5:1): PASS
```

## Author

Shabd Vyas
