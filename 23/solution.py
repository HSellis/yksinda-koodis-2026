import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REGS = ("a", "b", "c", "d")
REG_INDEX = {name: i for i, name in enumerate(REGS)}


def read_value(token, registers):
    if token in REG_INDEX:
        return registers[REG_INDEX[token]]
    return int(token)


def mat_mul(left, right):
    n = len(left)
    p = len(right[0])
    k = len(right)
    return [
        [sum(left[i][x] * right[x][j] for x in range(k)) for j in range(p)]
        for i in range(n)
    ]


def vec_apply(matrix, vector):
    return [
        sum(matrix[i][j] * vector[j] for j in range(4)) + matrix[i][4]
        for i in range(4)
    ]


def affine_power(matrix, count):
    if count == 0:
        return [
            [1 if i == j else 0 for j in range(5)]
            for i in range(5)
        ]

    result = [
        [1 if i == j else 0 for j in range(5)]
        for i in range(5)
    ]
    base = [row[:] for row in matrix]
    while count:
        if count & 1:
            result = mat_mul(base, result)
        base = mat_mul(base, base)
        count >>= 1
    return result


def transform_to_affine(matrix, offset):
    return [matrix[i][:] + [offset[i]] for i in range(4)] + [
        [0, 0, 0, 0, 1]
    ]


def split_affine(matrix):
    return [row[:4] for row in matrix[:4]], [row[4] for row in matrix[:4]]


def compose(after, before):
    return mat_mul(after, before)


def solve(lines):
    instructions = []
    labels = {}

    for pc, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        if line.endswith(":"):
            labels[line[:-1]] = len(instructions)
        else:
            instructions.append(line)

    # After stripping labels, label positions must account for instruction indices.
    labels = {}
    instruction_index = 0
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.endswith(":"):
            labels[line[:-1]] = instruction_index
        else:
            instruction_index += 1

    def current_counter_is_constant(matrix, offset, register):
        return all(value == 0 for value in matrix[register])

    loop_starts = {}
    for djnz_pc, instruction in enumerate(instructions):
        parts = instruction.split()
        if parts[0] == "djnz":
            target = labels[parts[2]]
            loop_starts[target] = djnz_pc

    def build_block(start, end):
        matrix = [
            [1 if i == j else 0 for j in range(4)]
            for i in range(4)
        ]
        offset = [0, 0, 0, 0]

        i = start
        while i < end:
            if i != start and i in loop_starts:
                i = loop_starts[i]
            parts = instructions[i].split()
            if parts[0] == "set":
                register = REG_INDEX[parts[1]]
                matrix[register] = [0, 0, 0, 0]
                offset[register] = int(parts[2])
            elif parts[0] in ("add", "sub"):
                register = REG_INDEX[parts[1]]
                operand = parts[2]
                sign = 1 if parts[0] == "add" else -1
                if operand in REG_INDEX:
                    operand_index = REG_INDEX[operand]
                    for j in range(4):
                        matrix[register][j] += sign * matrix[operand_index][j]
                    offset[register] += sign * offset[operand_index]
                else:
                    offset[register] += sign * int(operand)
            elif parts[0] == "djnz":
                register = REG_INDEX[parts[1]]
                target = labels[parts[2]]

                loop_matrix = [
                    [1 if r == c else 0 for c in range(4)]
                    for r in range(4)
                ]
                loop_offset = [0, 0, 0, 0]

                body_start = target
                body_end = i
                body_affine = build_block(body_start, body_end)

                count_row = matrix[register]
                count_constant = all(value == 0 for value in count_row)
                if not count_constant:
                    raise RuntimeError("Loop counter depends on a register in this loop")
                count = offset[register]
                if count < 0:
                    raise RuntimeError("Negative loop counter")

                repeated = affine_power(
                    transform_to_affine(body_affine[0], body_affine[1]),
                    count,
                )
                repeated_matrix, repeated_offset = split_affine(repeated)
                matrix = mat_mul(repeated_matrix, matrix)
                offset = [
                    sum(repeated_matrix[r][j] * offset[j] for j in range(4))
                    + repeated_offset[r]
                    for r in range(4)
                ]
                matrix[register] = [0, 0, 0, 0]
                offset[register] = 0

            i += 1

        return matrix, offset

    registers = [0, 0, 0, 0]
    pc = 0
    while pc < len(instructions):
        if pc in loop_starts:
            djnz_pc = loop_starts[pc]
            parts = instructions[djnz_pc].split()
            register = REG_INDEX[parts[1]]
            count = registers[register]
            if count != 0:
                matrix, offset = build_block(pc, djnz_pc)
                homogeneous = affine_power(
                    transform_to_affine(matrix, offset),
                    count,
                )
                repeated_matrix, repeated_offset = split_affine(homogeneous)
                registers = [
                    sum(repeated_matrix[r][j] * registers[j] for j in range(4))
                    + repeated_offset[r]
                    for r in range(4)
                ]
            registers[register] = 0
            pc = djnz_pc + 1
            continue

        parts = instructions[pc].split()
        operation = parts[0]

        if operation == "set":
            registers[REG_INDEX[parts[1]]] = int(parts[2])
        elif operation == "add":
            register = REG_INDEX[parts[1]]
            registers[register] += read_value(parts[2], registers)
        elif operation == "sub":
            register = REG_INDEX[parts[1]]
            registers[register] -= read_value(parts[2], registers)
        elif operation == "djnz":
            register = REG_INDEX[parts[1]]
            registers[register] = 0

        pc += 1

    return registers[0]


def main():
    input_path = os.path.join(BASE_DIR, "input.txt")
    output_path = os.path.join(BASE_DIR, "answer.txt")

    with open(input_path, "r", encoding="utf-8") as source:
        lines = source.readlines()

    answer = solve(lines)
    with open(output_path, "w", encoding="utf-8") as destination:
        destination.write(str(answer))


if __name__ == "__main__":
    main()
