nums=[4,5,6,7,1,4]
n=len(nums)
for i in range(n):
    for j in range(n-i-1):
        print(j)
        if nums[j]>nums[j+1]:
            nums[j],nums[j+1]=nums[j+1],nums[j]
print(nums)            