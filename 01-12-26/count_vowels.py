'''

Given a string, count the number of vowels (a, e, i, o, u — case insensitive) and consonants separately.

Input:
"Hello World"
Output:
Vowels: 3, Consonants: 7
Vowels: e, o, o | Consonants: H, l, l, W, r, l, d

'''

def count_vowels(text):
    vowels= ["a","e","i","o","u"]
    v=0
    c=0
    v_list=[]
    c_list=[]

    for ch in text:
        if ch == " ":
            continue
        if ch in vowels:
            v+=1
            v_list.append(ch)
        else:
            c+=1
            c_list.append(ch)

    return v, c, v_list, c_list

text= input()
v,c, v_list, c_list = count_vowels(text)

print(f"Vowels: {v}, Consonants: {c}")
print(f"Vowels: {v_list} | Consonants: {c_list}")