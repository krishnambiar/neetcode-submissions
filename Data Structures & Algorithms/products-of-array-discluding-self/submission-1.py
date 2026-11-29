import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        final = [1] * len(nums) # start with a list of 1s
        product = 1

        # multiply everything BEFORE each number
        for i in range(len(nums)):
            final[i] = product # save the product so far
            product = product * nums[i] # update for the next number
        product = 1 # reset product

        # multiply everything AFTER each number
        for i in range(len(nums)-1, -1, -1):
            final[i] = final[i] * product # multiply by the right side
            product = product * nums[i] # update for the next number

        return final
        
        # ------- ALL O(N^2) --------
        #final = []
        #for i in range(len(nums)):
            #temp = nums.copy()
            #curent = nums.pop(i)
            #print(curent)
            #final.append(math.prod(nums)) #sum the rest of the nums and add to final
            #nums = temp #reset the OG list
            
            #temp = nums[i] #set i to 1 so that anything multiplied by it stays the same
            #nums[i] = 1
            #product = 1
            #for j in range(len(nums)):
            #    product = product * nums[j] #gets that product
            #    print(product)
            #final.append(product)
            #nums[i] = temp #reset the OG list
            
            #print(f"final product: {final}")
        #return final
            


            

        