def max_list(nums):
    m=nums[0]
    for n in nums:
        if(m<n):
            m=n
    return m
no=[3,7,2,9,4]
m=max_list(no)
print(m)