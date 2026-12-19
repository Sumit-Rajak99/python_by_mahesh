nums = [1, 2, 4, 5,3,6,7,9]
total=sum(nums)
n=len(nums)+1

ans=n*(n+1)//2-total
print(ans)

