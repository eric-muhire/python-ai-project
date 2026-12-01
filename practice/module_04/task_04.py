from listings import Home

a01 = Home("A01", "Majorna", 50, 2_453_000)
a02 = Home("A02", "Centrum", 34, 1_933_000, "yes")
print(f"Without elevator:\n{a01}")
print(f"\nWith elevator:\n{a02}")