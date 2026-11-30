def max_subarray(arr):
    """
    Parameters:
        arr (List[int])
    Returns:
        List[int]
    """
    # write your solution below
    max_sub_arr=arr
    for i in range(len(arr)):
        for j in range(len(arr)):
            if(sum(arr[i:j])<=sum(max_sub_arr)):
                max_sub_arr=arr[i:j]
    return max_sub_arr
    pass



# --------------------------------------------------------------
# Example Input:
# [1,-2,3,4,-1,2,1,-5,4]

arr_str = input().strip()

if arr_str == "[]":
    arr = []
else:
    arr = list(map(int, arr_str[1:-1].split(',')))

print(max_subarray(arr))