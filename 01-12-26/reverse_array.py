'''
Given an array of N integers, reverse it in-place and print the result.

Input:
N=5, A=[1, 2, 3, 4, 5]
Output:
[5, 4, 3, 2, 1]

'''

def reverse_array(n,arr):
    left=0
    right= n-1

    while left < right:
        arr[left],arr[right]=arr[right],arr[left]
        left+=1
        right-=1

    return arr


n= int(input())
arr= list(map(int,input().split(",")))

print(reverse_array(n,arr))