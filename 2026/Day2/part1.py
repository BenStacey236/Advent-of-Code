
mappings = {
    "r": (1, 5),
    "o": (2, 4),
    "y": (3, 3),
    "g": (4, 2),
    "b": (5, 1),
    "v": (6, 0)
}

def calculate_distance(instructions: str) -> int:

    progress = 0
    current_letter = "r"

    for instruction in instructions:

        if instruction not in "roygbv":
            continue

        to_end = mappings[current_letter][1]
        to_target = mappings[instruction][0]
        current_pos = mappings[current_letter][0]

        if (instruction == current_letter):
            progress += 6
        elif (current_pos > to_target):
            progress += to_end
            progress += to_target
        else:
            progress += to_target - current_pos

        current_letter = instruction
        
    return progress


INPUT_FILE: str = "2026/Day2/input.txt"

with open(INPUT_FILE) as f:

    for line in f.readlines():

        print(f"Robot travelled {calculate_distance(line)}m")