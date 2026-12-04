from collections import defaultdict
from pathlib import Path


def load_data(test=False) -> str:
    file_name = "sample.txt" if test else "data.txt"
    return (Path(__file__).parent / "data" / file_name).read_text()


def pass_data(raw_data: str) -> list[int]:
    return [int(x) for x in raw_data.split()]


def three_most_common(data: list[int]) -> tuple[int, int, int]:
    counter = defaultdict(int)
    for value in data:
        counter[value] += 1
    return [a for a, _ in sorted(counter.items(), key=lambda x: -x[1])[:3]]


def three_least_common(data: list[int]) -> tuple[int, int, int]:
    counter = defaultdict(int)
    for value in data:
        counter[value] += 1
    return [a for a, _ in sorted(counter.items(), key=lambda x: -x[1])[-3:]]


if __name__ == "__main__":
    print("Running day 1")
    test = False
    raw_data = load_data(test)
    data = pass_data(raw_data)
    a, b, c = three_most_common(data)
    print(a, b, c)
    print(a * b * c)
    a, b, c = three_least_common(data)
    print(a, b, c)
    print(a * b * c)
