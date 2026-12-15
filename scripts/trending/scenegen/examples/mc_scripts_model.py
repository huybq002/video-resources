"""Numbers for the two-person comparison scripts (examples/mc-scripts.md). Example numbers only; every assumption is printed."""
def fv_monthly(pmt, rate, months, start=0.0):
    r = rate / 12; v = start
    for _ in range(months):
        v = v * (1 + r) + pmt
    return v

def card(balance, apr, pay, min_pct=None, min_floor=25, cap=1200):
    r = apr / 12; paid = interest = 0.0; m = 0
    while balance > 0.005 and m < cap:
        i = balance * r; interest += i
        p = pay if pay else max(min_floor, i + balance * min_pct)   # common US rule: interest + 1% of the balance, at least $25
        p = min(p, balance + i)
        balance = balance + i - p; paid += p; m += 1
    return m, round(paid), round(interest)

if __name__ == '__main__':
    # 1. start early vs start late: $200 a month, 7% a year, to age 65
    a = fv_monthly(200, .07, 10 * 12); a65 = a * (1 + .07 / 12) ** (30 * 12)
    b65 = fv_monthly(200, .07, 30 * 12)
    print('1 early (25-35, then stops):', round(a), 'at 35 ->', round(a65), 'at 65, paid in', 200 * 120)
    print('  late (35-65):', round(b65), 'paid in', 200 * 360)
    # 2. credit card $3,000 at 22% APR
    print('2 card $3,000 22%: minimum (interest + 1%, min $25):', card(3000, .22, 0, .01), ' fixed $150:', card(3000, .22, 150))
    # 3. emergency: $1,200 repair on 24% APR card, $60 a month
    print('3 repair $1,200 24% pay $60:', card(1200, .24, 60))
    # 4. subscriptions: 5 x $15 vs 1 x $15, 5 years
    print('4 subs 5x15x60 =', 5 * 15 * 60, ' 1x15x60 =', 15 * 60, ' saved', 4 * 15 * 60, ' invested at 5%:', round(fv_monthly(60, .05, 60)))
    # 5. $10,000: 0.4% vs 4.0% APY, 5 years (monthly compounding approx)
    s = lambda r: 10000 * (1 + r / 12) ** 60
    print('5 savings $10k 5y: 0.4%', round(s(.004)), ' 4.0%', round(s(.04)), ' diff', round(s(.04) - s(.004)))
    # 6. car: new $30,000 loses 45% in 5y; used $15,000 loses 25% in 5y
    print('6 car 5y: new value', round(30000 * .55), 'lost', round(30000 * .45), '; used value', round(15000 * .75), 'lost', round(15000 * .25))
