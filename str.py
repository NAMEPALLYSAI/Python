# s="USA"
# vow=0
# con=0
# for i in s:
#     if i.lower() in "aeiou":
#         vow+=1
#     else:
#         con+=1
# print("Vowels:",vow)
# print("Consonants:",con)
    

# s="Amrican@123#in2k32"
# d=0
# l=0
# sc=0
# for i in s:
#     if i.isdigit():
#         d+=1
#     elif i.isalpha():
#         l+=1            
#     elif not i.isalnum() and not i.isspace():
#         sc+=1
# print("Digits:",d)
# print("Letters:",l)
# print("Special characters:",sc)
    
    
# s="AbCdEFgh"
# u=0
# l=0
# for i in s:
#     if i.isupper():
#         u+=1
#     else:
#         l+=1    
    
# print("Upper",u)    
# print("Lower",l) 

# s="aabCAB"
# k=s.lower()
# dici={}
# for i in k:
#     if i not in dici:
#         dici[i]=1
#     else:
#         dici[i]+=1
# print(dici)

# s="aabCAB"
# s=s.lower()
# for i in range(len(s)-1):
#     count=0
#     if s[i] not in s[:i]:
#         for j in range(len(s)-1):
#             if s[i] == s[j]:
#                 count+=1
#         print(s[i],count)
        

# s=" I am sai shiva prasad   "
# count=0
# for i in s:
#     if i == " ":
#         count+=1
# print(count)

# s="aabcbsb"
# dici={}
# for i in s:
#     if i not in dici:
#         dici[i]=1
#     else:
#         dici[i]+=1
# print(dici)

# s="aabcbsb"
# for i in range(len(s)):
#     c=0
#     if s[i] not in s[:i]:
#         for j in range(len(s)):
#             if s[i] == s[j]:
#                 c+=1
#         print(s[i],c)

# s="asdfmcdsaSA"
# if 'm' not in s:
#     print(len(s))
# else:
#     pos=s.index('m')
#     b=pos
#     a=len(s)-pos-1
#     print(b)
#     print(a)
  
  
# s="hih yes mama madam"
# count=0
# word = s.split()
# for i in word:
#     if i[0]==i[-1]:
#         count+=1
# print(count)
        
        
# s="Abhi Bhai Unicorn Dog Elephat"
# s=s.lower()
# s=s.split()
# c=0
# for i in s:
#     if i[0] in "aeiou":
#         c+=1        
# print(c)  


# s="sai sas seeds hey"
# s=s.split()
# count=0
# for i in s:
#     if i[-1] == 's':
#         count+=1
# print(count)



       