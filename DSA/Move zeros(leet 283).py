#the k will wait at '0' element and i traverse to non-zero digit and then copy into k position
nums=[1,0,0,4,6]
k=0   
for i in range(len(nums)):
    if nums[i]!= 0 :
        nums[k]=nums[i]            
        k+=1
while k<len(nums):
    nums[k]=0
    k+=1
print(nums) 


    


