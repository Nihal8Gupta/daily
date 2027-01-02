def shiftingLetters(s: str, shifts: list[list[int]]) -> str:
    length = len(s)
    diff_arr = [0] * (length+1) 
    for shift in shifts:
        if shift[2] == 1:
            diff_arr[shift[0]] += 1
            if shift[1] < length:
                diff_arr[shift[1]+1] -= 1
        else:
            diff_arr[shift[0]] -= 1
            if shift[1] < length:
                diff_arr[shift[1]+1] += 1
        print('shift:',shift,'diff:',diff_arr)
    for i in range(1,length):
        diff_arr[i] += diff_arr[i-1]
    print(diff_arr)
    result = ''
    for i in range(length):
        if diff_arr[i] < 0:
            result += chr((ord(s[i]) - ord('a') + diff_arr[i]) % 26 + ord('a'))
        elif diff_arr[i] > 0:
            result += chr((ord(s[i]) - ord('a') + diff_arr[i]) % 26 + ord('a'))
        else:
            result += s[i]
    return result

s = "dztz" 
shifts = [[0,0,0],[1,1,1]]

print(shiftingLetters(s=s,shifts=shifts))

# Difference array approach is used to solve this problem. The idea is to maintain a difference array that keeps track of the net shifts for each character in the string.