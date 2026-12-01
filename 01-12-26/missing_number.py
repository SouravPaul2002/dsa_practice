'''

An array contains N-1 distinct integers in the range [1, N]. Exactly one number is missing. Find it.

Input:
N=6, A=[1, 2, 4, 5, 6]
Output:
3

'''

def missing_num(n,arr):
    expected_sum= (n*(n+1))//2
    actual_sum= sum(arr)
    return expected_sum - actual_sum

n= int(input())
arr=list(map(int,input().strip("[]").split(",")))
print(missing_num(n,arr))