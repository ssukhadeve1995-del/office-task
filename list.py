                                                                                 
a=[1,2,3,4,5,6,7,8,13,27,183,56,64,67,932,59,53,57,68,2,4,6,2,183]                                                         
print(a)                                                     
smallest=min(a)                                              
print("The smallest number in given list is:",smallest)      
largest=max(a)                                               
print("The largest number in the given list is;",largest)    
                                                             
                                                             
#remove duplication                                          
number=list(set(a))                                          
print(number)                                                
                                                             
                                                             
# sorting of list                                            
a.sort()                                                     
print(a)                                                     
                                                             
                                                             
# for common in 2 list                                       
b=[1,2,3,5,67,68,59,40,30,67,28,58]                          
common=set(a) & set(b)                                       
print(common)                                                
                                                             
                                                                                                                      
even_number=int(input("Enter your first number\n"))                                              
odd_number=int(input("Enter your second number\n"))                                               
for num in a:                                              
    if num %2 ==0:                                         
       even_number+=1                                      
    else:                                                  
        odd_number+=1                                      
                                                             
                                                             
print(even_number)                                         
print(odd_number)                                          