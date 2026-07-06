def even(nums):
    no=0
    for n in nums:
        if(n%2==0):
            no+=1
    return no
no=[1,2,3,4,5,6]
m=even(no)
print(m)