def merge_chunks(word1: str, word2: str, k: int) -> str:
    if word1 is None or word2 is None:
        return 0

    merged = []
    longest = max(len(word1), len(word2))
    for chs in range(0, longest, k):
        if chs < len(word1):
            merged.append(word1[chs:chs + k])
        if chs < len(word2):
            merged.append(word2[chs:chs + k])
    return "".join(merged)

print(merge_chunks("abcd", "pq", 3))