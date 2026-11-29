import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = []
        right = []
        final = []
        product = 1

        # Get the product of everything BEFORE each number
        for i in range(len(nums)): 
            left.append(product) #we save product BEFORE multiplying by nums[i] to ignore i
            product = product * nums[i]
        #print(f"left {left}")

        product = 1 # reset

        # Get the product of everything AFTER each number
        for i in range(len(nums)-1, -1, -1):
            right.append(product)
            product = product * nums[i]
        right.reverse() # put products in original order
        #print(f"right {right}")

        # Multiply left and right products
        for i in range(len(nums)):
            final.append(left[i] * right[i])
        #print(final)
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
            


            

        