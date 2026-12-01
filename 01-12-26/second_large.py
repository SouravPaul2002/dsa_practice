'''

Find the second largest distinct element in an array of N integers. If no such element exists, return -1.

Input:
N=6, A=[12, 35, 1, 10, 34, 1]
Output:
34
Largest=35, Second largest=34

'''

def secondHighest(n, arr):
    s_high=-1
    high=float("-inf")

    for num in arr:
        if num > s_high and num < high:
            s_high= num
        if num >= high:
            s_high= high
            high= num

    return s_high


n= int(input())
arr= list(map(int, input().strip("[]").split(",")))

print(secondHighest(n, arr))