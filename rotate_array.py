#write a program to rotate an array by K steps
def reverse_array(nums,start,end):
    while start<end:
        nums[start],nums[end]=nums[end],nums[start]
        start+=1
        end-=1

def rotate_array(nums,k):
    n=len(nums)
    k=k%n
    reverse_array(nums,0,n-1)
    reverse_array(nums,0,k-1) 
    reverse_array(nums,k,n-1)    


arr=[1,2,3,4,5,6,7]
k=3
rotate_array(arr,k)
print("Rotated Array:",arr)
