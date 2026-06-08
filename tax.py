"""
Monthly Tax and SSF (Social Security Fund) salary calculator for Nepal.

Given a monthly gross salary entered by the user, this program calculates the
employee's monthly bank deposit, annual SSF and tax breakdown.

Assumptions:
  - Annual salary is 13 months (12 regular + 1 Dashain bonus).
  - Basic salary defaults to 60% of monthly gross; user may override this.
  - Employer SSF contribution is 20% of basic; employee SSF is 11% of basic.
  - Employer SSF is a taxable perquisite. SSF participants can deduct
    min(1/3 of assessable income, NPR 500,000) before applying tax brackets.

NOTE: Verify TAX_BRACKETS below against the current year's tax law before
using these figures for any real decision.
"""

# import os
from typing import Tuple


# Annual income-tax brackets for each fiscal year.
# Each entry: (bracket size, marginal rate).
# The final entry must have size=None and is the "everything above" bracket.
# Brackets below reflect the *unmarried* (single) filer thresholds.
YEARLY_TAX_BRACKETS = {
    "2082/83": (
        (600_000, 0.00),  # 1% — social security tax band
        (200_000, 0.10),
        (300_000, 0.20),
        (1_000_000, 0.30),
        (3_000_000, 0.36),
        (None, 0.39),
    ),
    "2083/84": (
        (1_000_000, 0.00),
        (500_000, 0.10),
        (1_000_000, 0.20),
        (1_500_000, 0.27),
        (None, 0.29),
    ),
}



def find_total_tax(
    taxable_income: float, tax_brackets: Tuple[Tuple[object, float], ...]
) -> int:
    """Return total annual income tax (NPR) for the given taxable income.

    Bracket-by-bracket; income within a bracket is taxed at that bracket's
    rate, and what's left spills into the next. Negative or zero income
    produces zero tax.
    """
    total_tax = 0.0
    remaining = max(0.0, float(taxable_income))
    for bracket_size, rate in tax_brackets:
        if remaining <= 0:
            break
        if bracket_size is None:
            total_tax += rate * remaining
            break
        taxed_here = min(remaining, float(bracket_size))
        total_tax += rate * taxed_here
        remaining -= taxed_here
    return int(round(total_tax))


# def _load_dotenv(path: str = ".env") -> None:
#     """Load KEY=VALUE pairs from a .env file into os.environ."""
#     if not os.path.exists(path):
#         raise FileNotFoundError(f"Missing required .env file: {path}")
#
#     with open(path, "r", encoding="utf-8") as f:
#         for line in f:
#             raw_line = line.strip()
#             if not raw_line or raw_line.startswith("#") or "=" not in raw_line:
#                 continue
#             key, value = raw_line.split("=", 1)
#             key = key.strip()
#             value = value.strip().strip('"').strip("'")
#             if key:
#                 os.environ[key] = value
#
#
# def _read_env_number(name: str) -> float:
#     """Read a required positive number from an environment variable."""
#     raw = os.getenv(name)
#     if raw is None:
#         raise ValueError(f"Missing required environment variable: {name}")
#     try:
#         value = float(raw)
#     except ValueError as exc:
#         raise ValueError(
#             f"Environment variable {name} must be a valid number, got: '{raw}'"
#         ) from exc
#     if value <= 0:
#         raise ValueError(
#             f"Environment variable {name} must be a positive number, got: {raw}"
#         )
#     return value

def main() -> None:
    # _load_dotenv()
    # monthly_basic = _read_env_number("MONTHLY_BASIC")
    # monthly_allowance = _read_env_number("MONTHLY_ALLOWANCE")
    # monthly_fow_allowance = _read_env_number("MONTHLY_FOW_ALLOWANCE")

    monthly_basic = float(input("Enter monthly basic salary (NPR): "))
    monthly_allowance = float(input("Enter monthly allowance (NPR): "))
    monthly_fow_allowance = float(input("Enter monthly FOW allowance (NPR): "))

    basic_salary = monthly_basic

    monthly_ssf_employer = 0.20 * basic_salary
    monthly_ssf_employee = 0.11 * basic_salary

    monthly_gross = monthly_basic + monthly_allowance + monthly_ssf_employer + monthly_fow_allowance
    annual_salary = monthly_gross * 13  # 12 + 1 Dashain bonus

    annual_ssf_employer = 12 * monthly_ssf_employer
    annual_ssf_employee = 12 * monthly_ssf_employee
    annual_ssf_total = annual_ssf_employer + annual_ssf_employee

    # Employer SSF is taxable as a perquisite; SSF participants can deduct
    # up to 1/3 of assessable income, capped at NPR 500,000.
    
    ssf_exemption = min(annual_salary / 3, 500_000)
    annual_taxable_income = annual_salary - ssf_exemption
    ssf_overflow = max(0.0, annual_ssf_total - ssf_exemption)
    annual_taxable_income = annual_taxable_income + ssf_overflow  # Add back any SSF amount above exemption, fully taxable
    print("ssf overflow (SSF amount above exemption, fully taxable):", ssf_overflow)
    print(f"Total Taxable Income: {annual_taxable_income:,.0f} NPR")

    for year, tax_brackets in YEARLY_TAX_BRACKETS.items():
        annual_tax = find_total_tax(annual_taxable_income, tax_brackets)
        monthly_tax = annual_tax / 12

        bank_deposit_regular = monthly_gross - monthly_tax - monthly_ssf_employee - monthly_ssf_employer + ssf_overflow/12
        bank_deposit_dashain = 2 * monthly_gross - monthly_tax - monthly_ssf_employee - monthly_ssf_employer + ssf_overflow/12  # Dashain month includes the bonus, so gross is doubled

        w = 14  # right-aligned numeric column width
        print()
        print(f"=== Monthly compensation (NPR) for {year} ===")
        print(f"  Gross salary                        : {monthly_gross:>{w},.0f}")
        print(
            f"  Employer SSF (benefit, paid to SSF) : {monthly_ssf_employer:>{w},.0f}"
        )
        print(
            f"  Employee SSF (deducted from gross)  : {monthly_ssf_employee:>{w},.0f}"
        )
        print(
            f"  Total SSF (employer + employee)     : {monthly_ssf_employer + monthly_ssf_employee:>{w},.0f}"
        )
        print(f"  Income tax (annual / 12)            : {monthly_tax:>{w},.0f}")
        print(
            f"  Bank deposit (regular month)        : {bank_deposit_regular:>{w},.0f}"
        )
        print(
            f"  Bank deposit (Dashain month)        : {bank_deposit_dashain:>{w},.0f}"
        )
        print()
        # print("=== Annual figures (NPR) ===")
        # print(f"  Annual gross (13 months)            : {annual_salary:>{w},.0f}")
        # print(f"  SSF deposit — employer + employee   : {annual_ssf_total:>{w},.0f}")
        # print(f"  Assessable income                   : {assessable_income:>{w},.0f}")
        # print(f"  SSF exemption (1/3, cap 500,000)    : {ssf_exemption:>{w},.0f}")
        # print(f"  Taxable income                      : {annual_taxable_income:>{w},.0f}")
        # print(f"  Annual income tax                   : {annual_tax:>{w},.0f}")


if __name__ == "__main__":
    main()
