def recursive_binary(num,tar,l,h):
    if l>h:
        return -1

    mid = (l+h)//2

    if num[mid]==tar:
        return mid
    elif num[mid]<tar:
        return recursive_binary(num,tar,mid+1,h)
    else:
        return recursive_binary(num,tar,l,mid+1)

a=[1,3,7,9,11]
print("Found in the position:",(recursive_binary(a,11,0,len(a)-1)))