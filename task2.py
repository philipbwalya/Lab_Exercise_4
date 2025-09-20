# Example string
text = "Philip"

# Indexing - getting single characters (starting at 0)
print(f"Original string: '{text}'")
print(f"text[0]  ---'{text[0]}'    First ")
print(f"text[1]  --- '{text[1]}'   Second ")
print(f"text[2]  --- '{text[2]}'   Third ")
print(f"text[3]  --- '{text[3]}'   Fourth ")
print(f"text[-1] --- '{text[-1]}'  Last ")

print("========================")

# Slicing
print(f"text[2:]   --- '{text[2:]}'     From index 2 to end")
print(f"text[1:4]  --- '{text[1:4]}'    From index 1 to 4")
print(f"text[0:4]  --- '{text[0:4]}'    From index 0 to 4")
print(f"text[:2]   --- '{text[:2]}'     From start to index 2")
print(f"text[0:1]  --- '{text[0:1]}'    From index 0 to 1 (not including 1)")
print(f"text[:4]   --- '{text[:4]}'     From start to index 4")
print(f"text[1:2]  --- '{text[1:2]}'    From index 1 to 2")
print(f"text[2:3]  --- '{text[2:3]}'    From index 2 to 3")
print(f"text[:]    --- '{text[:]}'      Entire string")
