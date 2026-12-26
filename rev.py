st=["s","u","m","i","t"]

left=0
right=len(st)-1

while left <right:
    st[left],st[right]=st[right],st[left]
    
    left=left+1
    right=right-1
print(st)    