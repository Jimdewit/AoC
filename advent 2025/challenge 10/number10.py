import copy


def process_buttons(lights: str, buttons: list[int] | int):
    for b in buttons:
        # print(f"flicking {b}: {lights}")
        replacement = '.' if lights[b] == '#' else '#'
        lights = lights[:b] + replacement + lights[b + 1:]
        # print(f"After flicking {b}: {lights}")
    return lights


shortest = 10


def process_options(options: list[int], current_lights: str, desired_lights: str, option_list: list[int], recursion_depth: int = 0):
    global shortest
    # print(f"desired: [{desired_lights}], current: [{current_lights}]")
    if len(option_list) >= shortest:
        if shortest == 0:
            pass
        return False, shortest
    for o in options:
        if recursion_depth >= 5:
            if shortest == 10:
                pass
            else:
                return False, shortest
        new_option_list = copy.deepcopy(option_list)

        new_option_list.append(o)
        new_lights = copy.deepcopy(current_lights)
        new_lights = process_buttons(new_lights, o)
        if new_lights == desired_lights:
            # print(f"Found {new_lights} for {new_option_list}")
            new_option_list.append(o)
            return True, recursion_depth
        found, new_shortest = process_options(options, new_lights, desired_lights, new_option_list, recursion_depth+1)
        if found:
            if 0 < len(new_option_list) < shortest:
                print(f"SETTING: {shortest} to {len(new_option_list)}")
                shortest = len(new_option_list)
            # print(f"SHORTEST: {shortest} with options {new_option_list}")
    if shortest == 0:
        pass
    return False, shortest


def process(instructions: list[list[str]]):
    st = 0
    for inst in instructions:
        desired_lights, temp_buttons, joltage = inst[0][1:-1], inst[1:-1], inst[-1]

        current_lights = copy.deepcopy(desired_lights).replace('#', '.')

        button_diagrams = []
        for b in temp_buttons:
            buttons = b[1:-1].split(',')
            button_diagrams.append(list(int(b) for b in buttons))

        res = process_options(button_diagrams, current_lights, desired_lights, [])
        print(f"Finally found shortest {res[1]}")
        st += res[1]+1
        global shortest
        shortest = 10
    print(f"Shortest {st}")

        # needs_pressing = []
        # for i in range(len(current_lights)):
        #     if current_lights[i] != desired_lights[i]:
        #         needs_pressing.append(i)


def get_input() -> list[list[str]]:
    with open('./input.txt', 'r') as input_file:
        lines = [l.strip('\n').split(' ') for l in input_file.readlines()]
    return lines


def solve():
    daily_input = get_input()
    process(daily_input)


if __name__ == "__main__":
    solve()
