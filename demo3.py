n = 121
temp = n
rev = 0
while n>0:
    rem =n%10
    rev=rev*10+rem
    n=n//10
result =("Palindrome" if rev == temp else"Not palindrome")
print(result)
