def compress(s: str) -> str:
    if not s:
        return ""
    res = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            res.append(s[i - 1] + (str(count) if count > 1 else ""))
            count = 1
    res.append(s[-1] + (str(count) if count > 1 else ""))
    return "".join(res)

def decompress(s: str) -> str:
    res = []
    i = 0
    while i < len(s):
        char = s[i]
        i += 1
        num = ""
        while i < len(s) and s[i].isdigit():
            num += s[i]
            i += 1
        res.append(char * (int(num) if num else 1))
    return "".join(res)

# Write two functions: `compress` and `decompress`.

# `compress(s: str) -> str`:
# - Takes a string and compresses consecutive repeated characters by appending the count after the character.
# - If a character appears only once consecutively, omit the number '1'.
# - If the input string is empty, return an empty string.

# `decompress(s: str) -> str`:
# - Takes a compressed string and expands it back to its uncompressed form.
# - Handles multi-digit counts (e.g., "a12" -> 12 'a's).
# - If no count follows a character, it counts as 1.