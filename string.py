
# 3. string           
item="abcdfgh"        
item_edit=list(item)  
print(item_edit)      
item_edit.reverse()   
print(item_edit)      
                      
                      
count=0               
for ch in item:       
    if ch.lower()in "aeiou":
     count+=1         
                      
                      
     print("Total vowels:",count)
                      
                      
if item_edit==item_edit[::-1]:
   print("It is a palindrom")
else:                 
   print("It is not a palindrom") 
                      
                      
                      
                      
print(item.lower())   
print(item.upper())   
                      
                      
words=item.split()    
                      
                      
frequency={}          
for word in words:    
   if word in frequency:
      frequency[word]+=1
   else:              
      frequency[word]=1
                      
                      
      print(frequency)