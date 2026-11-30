def max_sub_arr(arr):
    if(not arr):
        return []
    max_sub_arr=[arr[0]]
    for i in range(len(arr)):
        for j in range(i+1,len(arr)+1):
            sub_arr=arr[i:j]
            if(sum(max_sub_arr)<sum(sub_arr)):
                max_sub_arr=sub_arr
    return max_sub_arr
arr=list(map(int,input("Enter your array elements:").split()))
print(f"Your array:{arr}")
print(f"Your max sub array: {max_sub_arr(arr)}")
print(f"Your max sub array sum:{sum(max_sub_arr(arr))}")