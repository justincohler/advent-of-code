from collections import defaultdict

def create_dict(file_name: str):
    d = defaultdict(int)
    with open(file_name) as file:
        for line in file:
            key = int(line.strip())
            d[key] += 1
    return d

def largest(dict, k) -> list[int]:
    k_largest = sorted(dict.items(), key=lambda item: item[1], reverse=True)[0:k]
    return list(map(lambda item: item[0], k_largest))

if __name__ == "__main__":
    d = create_dict("day1.txt")
    res = largest(d, 3)
    answer = 1
    for num in res:
        answer *= num

    print(answer)