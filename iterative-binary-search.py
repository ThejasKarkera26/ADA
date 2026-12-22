def iteration_binary(num,tar):
    l=0
    h=len(num) - 1

    while l<=h:
        mid= (l+h)//2
        if num[mid]==tar:
            return mid
        elif num[mid]<tar:
            l=mid+1
        else:
            h=mid-1
            return -1

a=[1,3,7,9,11]
print("Found in the position:",(iteration_binary(a,9)))


