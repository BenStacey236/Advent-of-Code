from typing import List

def valid_splits(splits: List[str]) -> bool:

    for index in range(len(splits[0])):
        matching_letter: str = None

        for sub in splits:
            if index >= len(sub) or sub[index] == "?":
                continue

            if matching_letter is None:
                matching_letter = sub[index]
                continue

            if matching_letter != sub[index]:
                return False

    return True


def calculate_printer_cost(barcode: str) -> int:

    for subsection_len in range(1, len(barcode) + 1):

        subsections = [barcode[i:i+subsection_len] for i in range(0, len(barcode), subsection_len)]

        if valid_splits(subsections):
            return subsection_len
    
    return len(barcode)


if __name__ == "__main__":

    INPUT_FILE = "2026/Day4/input.txt"
    total_cost = 0

    with open(INPUT_FILE) as f:

        for barcode in f.readlines():

            cost = calculate_printer_cost(barcode.strip('\n'))
            print(f"Cost of barcode '{barcode.strip("\n")}' = {cost}")

            total_cost += cost

    print(f"Total cost to print: {total_cost}")