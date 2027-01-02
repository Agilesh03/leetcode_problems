s = "abc234hgt567"
digits = []
# extract digits
for ch in s:
    if ch.isdigit():
        digits.append(int(ch))
# remove duplicates
unique = set(digits)
# sort in descending order
desc_order = sorted(unique, reverse = True)
# find the second largest number
if len(desc_order) >= 2:
    print(desc_order[1])
else:
    print(desc_order[-1])


