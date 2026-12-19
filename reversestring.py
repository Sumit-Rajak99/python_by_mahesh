st=["h","e","l","l","o"]

left=0
right=len(st)-1
while left<right:
    st[left],st[right]=st[right],st[left]
    
    left=left+1
    print("left",left)
    print("right",right)
    right=right-1
print(st)    