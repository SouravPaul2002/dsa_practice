'''

Given a string S, determine whether it reads the same forwards and backwards (palindrome). Ignore case.

Input:
"racecar"
Output:
YES
r-a-c-e-c-a-r reversed = racecar ✓
Input:
"hello"
Output:
NO

'''


def check_palindrome(strs):
    n= len(strs)
    left = 0
    right= n-1

    while left < right:
        if strs[left] != strs[right]:
            return "NO"
        left +=1
        right -=1
    return "YES"

strs= input()

print(check_palindrome(strs))