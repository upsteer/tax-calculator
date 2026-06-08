# Nepal Salary Tax Calculator

A command-line Python script that calculates monthly take-home pay, SSF (Social Security Fund) contributions, and income tax for salaried employees in Nepal.

## Usage

```bash
python tax.py
```

You can find your **Basic**, **Allowance**, and **FOW Allowance** figures in your payslip [https://app.rigohr.com/](RIGO). Please fill in the values from Rigo > Pay and Taxes > Compensation Plan.

The script will prompt you for three values:

| Prompt | Description |
|--------|-------------|
| Monthly basic salary | Base salary component (NPR) |
| Monthly allowance | Regular monthly allowance (NPR) |
| Monthly FOW allowance | Field/work allowance (NPR) |

## What it calculates

- **Employer SSF** — 20% of basic salary (taxable perquisite)
- **Employee SSF** — 11% of basic salary (deducted from gross)
- **Monthly gross** — basic + allowance + employer SSF + FOW allowance
- **Taxable income** — annual gross minus SSF exemption (min of 1/3 assessable income or NPR 500,000)
- **Income tax** and **bank deposit** for each supported fiscal year

## Supported fiscal years

- 2082/83
- 2083/84

## Assumptions

- Annual salary is 13 months (12 regular + 1 Dashain bonus).
- Basic salary is provided directly by the user.
- Tax brackets reflect the *unmarried (single)* filer thresholds. Verify against the current year's tax law before use.

## Requirements

Python 3.8+. No external dependencies.
