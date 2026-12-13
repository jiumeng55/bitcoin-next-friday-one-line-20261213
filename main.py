import os

LINE = (
    "$51,200 next Friday: after a 30% monthly washout, the first green week "
    "forces shorts to cover into thin holiday liquidity."
)

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
