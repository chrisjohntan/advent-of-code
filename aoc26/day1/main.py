def bucketsort(ids: list[int]) -> list[int]:
    ids = list(map(lambda n: int(n), ids))
    buckets = [0 for i in range(max(ids)+1)]

    for n in ids:
        buckets[n] += 1

    zipped = list(filter(lambda x: x[1] != 0, enumerate(buckets)))
    zipped.sort(key=lambda x: x[1])
    return list(map(lambda x: x[0], zipped))

    
def quicksort():
    ...



if __name__ == "__main__":
    # read input
    with open("input.txt", 'r') as file:
        lines = file.readlines()
    sorted_ids = bucketsort(lines)
    from functools import reduce
    top3 = reduce(lambda x, y: x * y, sorted_ids[-3:])
    bottom3 = reduce(lambda x, y: x * y, sorted_ids[:3])
    
    with open("output.txt", 'w') as file:
        file.write(str(top3) + '\n' + str(bottom3))