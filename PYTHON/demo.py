
def max_subarray(arr):

    if not arr:
        return []

    max_sub_arr = [arr[0]]

    for i in range(len(arr)):
        for j in range(i + 1, len(arr) + 1):

            sub_arr = arr[i:j]

            if sum(sub_arr) > sum(max_sub_arr):
                max_sub_arr = sub_arr

    return max_sub_arr


arr = [-5, -2, -8, -1]

print(max_subarray(arr))
