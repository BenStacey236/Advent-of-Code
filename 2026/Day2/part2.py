from collections import Counter

mappings = {
    "r": (1, 5),
    "o": (2, 4),
    "y": (3, 3),
    "g": (4, 2),
    "b": (5, 1),
    "v": (6, 0)
}

def calculate_max_distance(instructions: str) -> int:

    available = Counter(instructions)

    progress = 0
    current_letter = "r"

    for _ in range(len(instructions)):

        scores = []

        for instruction in "roygbv":

            if available[instruction] <= 0:
                continue

            scores.append((instruction, calculate_progress(current_letter, instruction)))

        best_instruction, best_progress = max(scores, key=lambda x: x[1])

        current_letter = best_instruction
        available[best_instruction] -= 1
        progress += best_progress
        
    return progress


def calculate_progress(current_letter: str, instruction: str) -> int:

    to_end = mappings[current_letter][1]
    to_target = mappings[instruction][0]
    current_pos = mappings[current_letter][0]

    if (instruction == current_letter):
        return 6
    elif (current_pos > to_target):
        return to_end + to_target
    else:
        return to_target - current_pos


INPUT_FILE: str = "2026/Day2/input.txt"

with open(INPUT_FILE) as f:

    for line in f.readlines():

        print(f"Robot best distance is {calculate_max_distance(line)}m")