import pandas as pd


def part_1(inst):
    end_val = 50
    zero_count = 0

    for val in inst:
        direction = val[0]
        jump_side = int(val[1:])

        if direction == 'L':
            end_val = (end_val - jump_side) % 100
        if direction == 'R':
            end_val = (end_val + jump_side) % 100

        if end_val == 0:
            zero_count += 1

    return zero_count


def part_2(inst):
    start_val = 50
    zero_count = 0

    for val in inst:
        direction = val[0]
        jump_side = int(val[1:])

        if direction == 'L':
            raw_val = start_val - jump_side
            end_val = raw_val % 100
            if (raw_val < 0 or end_val == 0) and start_val != 0:
                zero_count += 1
        if direction == 'R':
            raw_val = start_val + jump_side
            end_val = raw_val % 100
            if (raw_val > 99 or end_val == 0) and start_val != 0:
                zero_count += 1

        start_val = end_val
        print(f"The dial is rotated {direction}{jump_side} to point at {end_val}")
        print(f"\tThe raw value for {direction}{jump_side} rotation is {raw_val}")

    return zero_count

def main():
    file_path = 'day1_test'
    try:
        with open(file_path, 'r') as file:
            instructions = file.readlines()
    except FileNotFoundError:
        print('Error file now found')

    zeros = part_2(instructions)
    print(f"The password is {zeros}!")


if __name__ == "__main__":
    main()