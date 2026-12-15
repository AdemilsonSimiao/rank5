def word_ladder(start: str, end: str, sentence: list[str]) -> int:
    words = set(sentence)
    if end not in words or len(start) != len(end):
        return 0
    if start == end:
        return 1
    queue = [(start, 1)]
    words.discard(start)
    i = 0
    while i < len(queue):
        word, dist = queue[i]
        i += 1
        for pos in range(len(word)):
            for c in "abcdefghijklmnopqrstuvwxyz":
                nxt = word[:pos] + c + word[pos + 1:]
                if nxt == end:
                    return dist + 1
                if nxt in words:
                    words.remove(nxt)
                    queue.append((nxt, dist + 1))
    return 0


# Write a function that computes the length of the shortest transformation sequence from a `start` word to an `end` word using a dictionary list of allowed words `sentence`.

# Each transformation step must change exactly one single character. All intermediate words must exist in `sentence`.

# The function should:
# - Return the total number of words in the shortest ladder (including `start` and `end`).
# - Return 0 if no transformation sequence is possible.