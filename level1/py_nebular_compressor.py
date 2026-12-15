def py_nebular_compressor(action: str, data: str) -> str:
    if action not in ("compress", "decompress"):
        return "Error"
    if not data:
        return ""
    if action == "compress":
        count = 1
        for i in range(1, len(data) + 1):
            if i < len(data) and data[i] == data[i - 1] and count < 9:
                count += 1
            else:
                res += data[i - 1] + (str(count if count > 1 else ""))
                count = 1
    else:
        i = 0
        while i < len(data):
            ch = data[i]
            i += 1
            if i < len(data) and data[i].isdigit():
                res += ch * int(data[i])
                i += 1
            else:
                res += ch
    return res


# Write a function that compresses or decompresses a string using run-length encoding.

# The `action` argument must be `"compress"` or `"decompress"`, and `data` is the string to process:
# - Return `"Error"` if `action` is neither `"compress"` nor `"decompress"`.
# - Return `""` if `data` is an empty string.
# - When compressing, consecutive repeated characters are replaced by the character followed by the count (omit the count if the character appears only once consecutively).
# - Compression stacks a maximum of 9 characters per chunk (e.g., 13 `'a'`s `"aaaaaaaaaaaaa"` becomes `"a9a4"`).
# - When decompressing, expand compressed chunks back to the original string.