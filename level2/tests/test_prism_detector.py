print(prism_detector(["CAT", "A..", "T.."], "CAT"))  # Expected: [(0, 0, "H"), (0, 0, "V")]
print(prism_detector(["HELLO", "WORLD"], "LO"))  # Expected: [(0, 2, "D2"), (0, 3, "H"), (1, 3, "D2-")]
print(prism_detector([], "CAT"))  # Expected: []