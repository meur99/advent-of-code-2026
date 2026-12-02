from time import sleep
from collections import Counter

with open('day2-input.txt', 'r', encoding='utf-8') as file:
    instructions = file.readline()

    # part 1: total distance using the given input
    # using arithmatic to do it in one loop
    robot_path = 'roygbv'
    current_location = 0
    total_distance = 0

    for instruction in instructions:
        new_location = robot_path.index(instruction)
        total_distance += new_location - current_location
        if new_location <= current_location: total_distance += 6
        current_location = new_location

    print('Total distance traveled by the robot:', total_distance)

    # part 2: maximum achievable distance using the given input
    # Using a counter
    # just realized (hinted) dont even need the counter cuz no special characters.
    max_total_distance = len(instructions) * 6 - 5 
    print('Maximum total distance traveled by the robot:', max_total_distance)