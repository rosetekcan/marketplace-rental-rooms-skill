#!/usr/bin/env python3
"""Small rent maths helper for the rental-rooms skill pack.

Examples:
  rent_math.py vacancy --rent 1200 --days 14
  rent_math.py discount --asking 1200 --offer 1050
  rent_math.py net --rent 1200 --free-days 14 --months 12
"""
import argparse

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("vacancy"); v.add_argument("--rent", type=float, required=True); v.add_argument("--days", type=float, required=True)
    d = sub.add_parser("discount"); d.add_argument("--asking", type=float, required=True); d.add_argument("--offer", type=float, required=True)
    n = sub.add_parser("net"); n.add_argument("--rent", type=float, required=True); n.add_argument("--free-days", type=float, default=0); n.add_argument("--months", type=float, default=12)
    a = p.parse_args()
    if a.cmd == "vacancy":
        daily = a.rent * 12 / 365
        print(f"Daily rent: {daily:.2f}\nVacancy loss for {a.days:g} days: {daily * a.days:.2f}")
    elif a.cmd == "discount":
        diff = a.asking - a.offer
        print(f"Difference: {diff:.2f}/month ({diff / a.asking * 100:.1f}% below asking), {diff * 12:.2f}/year")
    elif a.cmd == "net":
        total_days = a.months * 365 / 12
        paid = a.rent * a.months - (a.rent * 12 / 365) * a.free_days
        print(f"Net effective rent: {paid / a.months:.2f}/month over {a.months:g} months with {a.free_days:g} free days")

if __name__ == "__main__":
    main()
