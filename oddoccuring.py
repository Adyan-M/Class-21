def oddOccuringNum(arr):
    result = 0
    for num in arr:
        result = result ^ num
    return result 
arr = []
size_arr = int(input("Enter the size of your array"))

while(size_arr):
    num = int(input("Enter your numbers."))
    arr.append(num)
    size_arr -=1

res = oddOccuringNum(arr)
print(res)