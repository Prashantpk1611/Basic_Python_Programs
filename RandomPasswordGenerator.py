import string as st
import random as rd
alpha = list(st.ascii_lowercase)
num = ['0','1','2','3','4','5','6','7','8','9']
symbol = [',','.',';',':','"','[',']','|','%','&','*']

def password():
    a = int(input("How many alphabet you want: "))
    n = int(input("How many number you want: "))
    s = int(input("How many symbol you want: "))
    print("Total length of password will be",a+n+s)
    new_list =  []
    for i in range(a):
        new_list += rd.choice(alpha)
    for i in range(n):
        new_list += rd.choice(num)
    for i in  range(s):
        new_list += rd.choice(symbol)
    rd.shuffle(new_list)
    # print(new_list)
    final_pass = ''
    for i in new_list:
        final_pass += i
    print("Your Password is",final_pass)

password()
