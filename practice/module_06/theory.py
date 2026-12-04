from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent.parent / "data"
districts = pd.read_csv(DATA / "districts.csv")

print(f"Rows and columns:\n{districts.shape}")
print(f"\nThe whole table:\n{districts}")