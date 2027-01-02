def secondHighest(self, s: str) -> int:
    f_max = -1
    sec_max = -1
    for i in s:
        if i.isdigit():
            temp = int(i)
            if temp > f_max:
                sec_max = f_max
                f_max = temp
            elif temp > sec_max and temp != f_max:
                sec_max = temp
    return -1 if f_max == sec_max else sec_max

print(secondHighest("dfa12321afd"))  # Output: 2