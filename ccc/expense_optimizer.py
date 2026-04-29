# ---- COLORS FOR TERMINAL ----
class Color:
    GREEN  = '\033[92m'
    YELLOW = '\033[93m'
    RED    = '\033[91m'
    CYAN   = '\033[96m'
    PURPLE = '\033[95m'
    BOLD   = '\033[1m'
    RESET  = '\033[0m'
    DIM    = '\033[2m'

def green(t):  return f"{Color.GREEN}{t}{Color.RESET}"
def yellow(t): return f"{Color.YELLOW}{t}{Color.RESET}"
def red(t):    return f"{Color.RED}{t}{Color.RESET}"
def cyan(t):   return f"{Color.CYAN}{t}{Color.RESET}"
def purple(t): return f"{Color.PURPLE}{t}{Color.RESET}"
def bold(t):   return f"{Color.BOLD}{t}{Color.RESET}"
def dim(t):    return f"{Color.DIM}{t}{Color.RESET}"


# ============================================================
#  0/1 KNAPSACK — DYNAMIC PROGRAMMING
# ============================================================
def knapsack(items, capacity):
    n = len(items)
    W = capacity  

    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost  = items[i - 1]['cost']
        value = items[i - 1]['value']

        for w in range(W + 1):
            
            dp[i][w] = dp[i - 1][w]

            
            if cost <= w:
                with_item = dp[i - 1][w - cost] + value
                if with_item > dp[i][w]:
                    dp[i][w] = with_item

    
    selected = []
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(items[i - 1])
            w -= items[i - 1]['cost']

    skipped = [e for e in items if e not in selected]

    return dp[n][W], selected, skipped


# ============================================================
#  GREEDY SUGGESTION
# ============================================================
def greedy_suggestion(skipped, remaining):
    if not skipped:
        return "All expenses fit within budget! Great planning "

    ranked = sorted(skipped, key=lambda e: e['value'] / (e['cost'] / 1000), reverse=True)
    top    = ranked[0]
    ratio  = top['value'] / (top['cost'] / 1000)
    short  = top['cost'] - remaining

    tip = f"Best next expense: \"{top['name']}\" (ratio: {ratio:.1f}). "
    if short > 0:
        tip += f"You need ₹{short:,} more. Cut low-priority items first."
    else:
        tip += "You already have enough remaining budget to add it!"
    return tip


# ============================================================
#  PRINT HELPERS
# ============================================================
def print_header():
    print()
    print(bold(cyan("=" * 60)))
    print(bold(cyan("        SMART EXPENSE OPTIMIZER")))
    print(bold(cyan("       Dynamic Programming + Greedy Algorithm")))
    print(bold(cyan("=" * 60)))
    print()

def print_section(title):
    print()
    print(bold(f"── {title} " + "─" * (50 - len(title))))

def print_expense_table(expenses):
    if not expenses:
        print(dim("  No expenses added yet."))
        return
    print(f"  {'#':<4} {'Name':<20} {'Cost (₹)':>10} {'Priority':>10} {'Category':<15}")
    print(dim("  " + "-" * 62))
    for i, e in enumerate(expenses, 1):
        pri_color = green if e['priority'] == 'low' else (yellow if e['priority'] == 'medium' else red)
        score_str = f"{e['value']}/10  {e['priority']}"
        print(f"  {i:<4} {e['name']:<20} {e['cost']:>10,} {pri_color(score_str):>25}  {e['category']:<15}")


# ============================================================
#  SAMPLE DATA
# ============================================================
def get_sample_data():
    return [
        {'name': 'Rent',          'cost': 8000, 'value': 10, 'priority': 'high',   'category': 'Housing'},
        {'name': 'Groceries',     'cost': 3000, 'value': 9,  'priority': 'high',   'category': 'Food'},
        {'name': 'Internet',      'cost': 700,  'value': 8,  'priority': 'high',   'category': 'Utility'},
        {'name': 'Transport',     'cost': 1500, 'value': 7,  'priority': 'medium', 'category': 'Travel'},
        {'name': 'Gym',           'cost': 1200, 'value': 6,  'priority': 'medium', 'category': 'Health'},
        {'name': 'Netflix',       'cost': 499,  'value': 4,  'priority': 'low',    'category': 'Entertainment'},
        {'name': 'Online Course', 'cost': 2000, 'value': 8,  'priority': 'high',   'category': 'Education'},
        {'name': 'Eating Out',    'cost': 2500, 'value': 5,  'priority': 'medium', 'category': 'Food'},
        {'name': 'Phone EMI',     'cost': 3000, 'value': 6,  'priority': 'medium', 'category': 'Electronics'},
        {'name': 'Movies/OTT',   'cost': 800,  'value': 3,  'priority': 'low',    'category': 'Entertainment'},
    ]


# ============================================================
#  MAIN PROGRAM
# ============================================================
def main():
    print_header()

    expenses = []

    # ---- Step 1: Budget ----
    print_section("BUDGET SETUP")
    while True:
        try:
            budget = int(input(bold("  Enter monthly budget (₹): ₹")))
            if budget > 0:
                break
            print(red("  Budget must be greater than 0"))
        except ValueError:
            print(red("  Enter a valid number"))

    while True:
        try:
            savings_pct = float(input(bold("  Savings goal (% of budget, e.g. 20): ")))
            if 0 <= savings_pct <= 100:
                break
            print(red("  Enter a value between 0 and 100"))
        except ValueError:
            print(red("  Enter a valid number"))

    savings_amount  = int((savings_pct / 100) * budget)
    available       = budget - savings_amount

    print()
    print(f"  Total Budget    : {green(f'₹{budget:,}')}")
    print(f"  Savings ({savings_pct:.0f}%)   : {yellow(f'₹{savings_amount:,}')}")
    print(f"  Available       : {cyan(f'₹{available:,}')}")

    # ---- Step 2: Add Expenses ----
    print_section("ADD EXPENSES")
    print(dim("  Options: [1] Add manually  [2] Load sample data"))
    print()

    choice = input(bold("  Choose (1 or 2): ")).strip()

    if choice == '2':
        expenses = get_sample_data()
        print(green(f"  ✓ Loaded {len(expenses)} sample expenses"))

    else:
        print(dim("  Type 'done' as name when finished adding expenses"))
        print()
        while True:
            name = input(bold("  Expense name (or 'done'): ")).strip()
            if name.lower() == 'done':
                break
            if not name:
                continue

            try:
                cost = int(input(bold(f"  Cost of '{name}' (₹): ₹")))
                if cost <= 0:
                    print(red("  Cost must be positive"))
                    continue
            except ValueError:
                print(red("  Enter a valid number"))
                continue

            try:
                value = int(input(bold(f"  Priority score (1–10): ")))
                if not (1 <= value <= 10):
                    print(red("  Must be between 1 and 10"))
                    continue
            except ValueError:
                print(red("  Enter a valid number"))
                continue

            priority_map = {1:'low', 2:'medium', 3:'high'}
            print(dim("  Priority level: [1] Low  [2] Medium  [3] High"))
            try:
                pri_choice = int(input(bold("  Choose (1/2/3): ")))
                priority = priority_map.get(pri_choice, 'medium')
            except ValueError:
                priority = 'medium'

            category = input(bold("  Category (Food/Rent/Health/etc.): ")).strip() or 'Other'

            expenses.append({
                'name': name, 'cost': cost,
                'value': value, 'priority': priority,
                'category': category
            })
            print(green(f"  ✓ Added: {name}"))
            print()

    if not expenses:
        print(red("  No expenses added. Exiting."))
        return

    # ---- Show all expenses ----
    print_section("YOUR EXPENSES")
    print_expense_table(expenses)

    # ---- Step 3: Run Knapsack DP ----
    input(bold(f"\n  Press Enter to run DP Optimization..."))

    max_value, selected, skipped = knapsack(expenses, available)

    total_spent = sum(e['cost'] for e in selected)
    remaining   = available - total_spent
    total_saved = savings_amount + remaining

    # ---- Step 4: Show Results ----
    print()
    print(bold(cyan("=" * 60)))
    print(bold(cyan("        OPTIMIZATION RESULT")))
    print(bold(cyan("=" * 60)))

    print()
    print(f"  {bold('Optimized Spend')}  : {green(f'₹{total_spent:,}')}")
    print(f"  {bold('Total Saved')}      : {yellow(f'₹{total_saved:,}')}  "
          f"{dim(f'(₹{savings_amount:,} goal + ₹{remaining:,} leftover)')}")
    print(f"  {bold('Priority Score')}   : {purple(str(max_value))}")
    print(f"  {bold('Time Complexity')}  : {dim(f'O(n×W) = O({len(expenses)} × {available})')}")

    pct    = min(total_spent / available, 1.0)
    filled = int(pct * 40)
    bar    = green("█" * filled) + dim("░" * (40 - filled))
    print()
    print(f"  Budget Used: [{bar}] {pct*100:.1f}%")

    print_section(" INCLUDE THESE EXPENSES")
    if selected:
        print(f"  {'Name':<22} {'Cost':>10} {'Score':>8} {'Priority':<12} {'Category'}")
        print(dim("  " + "-" * 65))
        for e in selected:
            pri_color = green if e['priority'] == 'low' else (yellow if e['priority'] == 'medium' else red)
            print(f"  {green('✓')} {e['name']:<20} ₹{e['cost']:>8,}   {e['value']:>4}/10  "
                  f"{pri_color(e['priority']):<20} {e['category']}")
    else:
        print(red("  No expenses fit within the available budget."))

    # ---- Skipped ----
    if skipped:
        print_section(" SKIP / DEFER THESE")
        print(f"  {'Name':<22} {'Cost':>10} {'Score':>8} {'Priority'}")
        print(dim("  " + "-" * 55))
        for e in skipped:
            print(f"  {red('✗')} {e['name']:<20} ₹{e['cost']:>8,}   {e['value']:>4}/10  "
                  f"{dim('exceeds budget')}")

    # ---- Greedy Tip ----
    print_section(" GREEDY TIP")
    print(f"  {yellow(greedy_suggestion(skipped, remaining))}")

    print()
    print(bold(cyan("=" * 60)))
    print(bold(cyan("       Thankyou")))
    print(bold(cyan("=" * 60)))
    print()


# ---- Entry Point ----
if __name__ == '__main__':
    main()