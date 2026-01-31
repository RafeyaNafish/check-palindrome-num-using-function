def palindrome(n):
    temp = n
    rev = 0
    while n>0:
        rev = rev * 10 + n % 10
        n //= 10
    if rev == temp:
        print(rev,"is Palindrome")
    else:
        print(rev,"is not Palindrome")
    return rev
palindrome(1213)