from collections import Counter

with open("day1-input.txt", "r", encoding="utf-8") as input:
    numbers = Counter([int(num) for num in input])
    # print(numbers)

    result = 1
    for k, v in numbers.most_common(3):
        result *= k
    print('Product of 3 most common numbers:', result)

    result = 1
    for k, v in numbers.most_common()[-1:-4:-1]:
        print(k , v)
        result *= k
    print('Product of 3 least common numbers:', result)