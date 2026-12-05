from typing import List, Tuple

def eval_sequence(operations: Tuple[str]) -> int:

    total: int = 0

    for operation in operations:

        if operation == "oct":
            total = int(oct(total)[2:])

        elif operation == "bksp":
            total = total // 10

        elif "->" in operation:
            a, b = operation.split("->")

            str_total = str(total)
            new_total = str_total.replace(a, b)

            total = int(new_total)

        elif operation[0] == "/":
            divisor = int(operation.strip("/"))
            total = total // divisor

        elif operation[0] == "*":
            multiplier = int(operation.strip("*"))
            total *= multiplier

        else:
            total *= 10
            total += int(operation)

    return total


def get_total_reachable(ops_list: List[str], num_buttons: int) -> int:

    reachable: set[int] = set()
    to_extend: List[List[str]] = [[]]

    while to_extend:
        seq = to_extend.pop()

        res = eval_sequence(seq)
        if res < 10_000 and res not in reachable:
            reachable.add(res)

            for op in ops_list:
                to_extend.append(seq + [op])

    return sum(reachable)


if __name__ == "__main__":

    FILE_PATH = "2026/Day5/input.txt"

    with open(FILE_PATH) as f:

        op_pool = f.readline()
        op_pool = op_pool.strip("[]\n")

        ops_list = op_pool.split("] [")

    print(get_total_reachable(ops_list, 100))