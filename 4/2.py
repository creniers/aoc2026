from textwrap import wrap

barcodes: list[str] = []

with open("./input.txt") as f:
    for line in f:
        barcodes.append(line.strip())

def compare(c1, c2) -> bool:
    return c1 == "?" or c2 == "?" or c1 == c2

def valid_window(windows: list[str]) -> bool:
    # En vrai on recode un peu un moteur de regex mais en plus rapide
    for i, w1 in enumerate(windows):
        # print(f"i = {i}, w1 = {w1}")
        for j, w2 in enumerate(windows):
            if i < j:
                continue
            for k in range(len(w1)):
                if not compare(w1[k], w2[k]):
                    return False
    return True

def cost_for_barcode(barcode: str) -> int:
    for window in range(1, len(barcode) + 1):
        if valid_window(wrap(barcode, window)):
            return window
    return 100000 # Un nombre absurde, c'est jamais censé arriver


big_barcode = "".join(barcodes)
# cost = sum(cost_for_barcode(b) for b in barcodes)
print(cost_for_barcode(big_barcode))
