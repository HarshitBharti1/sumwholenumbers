#input an integer value
n = int(input("Enter the number on who you wanna sum: "))
sum = 0

#iterates n+1 times: 1=1 to n+1
for i in range(1, n+1):
    sum = sum+i
    print("\n Sum= ", sum)