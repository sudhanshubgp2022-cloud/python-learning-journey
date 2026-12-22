def main():
    row = int(input("Enter no of row : "))
    triangle(row)

def triangle(n):
    num = 1
    for i in range(1, n + 1):
        for j in range(i):
            print(num , end=" ")
            num += 1                 #main idea to bring it here. and continue in the loop
        print()    

main()