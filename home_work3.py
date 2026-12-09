def count_pieces(lengths, size):
    total = 0
    for length in lengths:
        total += length // size
    return total


def max_piece_length(lengths, k):
    low, high = 1, max(lengths)
    answer = 0
    while low <= high:
        mid = low + (high - low) // 2
        if count_pieces(lengths, mid) >= k:
            answer = mid
            low = mid + 1
        else:
            high = mid - 1
    return answer


lengths = [10, 15, 20]
k = 5

result = max_piece_length(lengths, k)
print(f"lengths = {lengths}, k = {k} => {result}")