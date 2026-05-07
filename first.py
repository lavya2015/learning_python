# def greet():
#     print("hello world!")

# def square(n):
#     return n*n
# print(square(4))

# def check_even_odd(n):
#     return"even" if n%2==0 else"odd"
# print(check_even_odd(7))

# def greet_name(name):
#     print("hello,",name)
#     greet_name("lavya")

# def find_max(a,b):
#     return a if a>b else b
# print(find_max(5,9))

# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#         return fact
#     print(factorial(5))

#     def is__palidrome(s):
#         return s==s[::-1]
#     print(is__palidrome("madam"))

#     def sum_list(lst):
#         return sum(lst)
#     print(sum_list([1,2,3,4]))

#     def count_vowels(s):
#         vowels="a e i o u A E I O U"
#         count=0
#         for ch in s:
#             if ch in vowels:
#                 count=+1
#                 return count
#             print(count_vowels("hello"))

# def even_list(lst):
#     return[x for x in lst if x*102==0]
# print(even_list([1,2,3,4,5,6]))

# def fibbonaci(n):
#     a,b=0,1
#     for in range(n):
#      print(a,end="")
#      a,b=b,a+b

# def total_sum(*args):
#     return sum(args)
# print(total_sum(1,2,3,4))


# def sort_list(lst):
#     for i in range(len(lst)):
#         for j in range(len(lst)):
#             if lst[i]>lst[j]:
#                 lst[i],lst[j]=lst[j],lst[i]

                
# def frequency(lst):
#     frequency={}
#     for item in lst:
#         frequency[item]=frequency.get (item,0)
#         return frequency
#     print(frequency([1,2,2,3,3,3]))

#     def is_prime(n):
#         if n<2:
#             return False
#         for i in range(2,n):
#             if n%i==0:
#                 return True
#             print (is_prime(7))

# def reverse_string(s):
#     return s[::-1]
#     print(reverse_string("python"))

# def largest(lst):
#     return max(lst)
# print()

# def remove_dublicates(lst):
#     return list(set(lst))
# print(remove_dublicates([1,2,2,3,3,3,4,4,4,4]))

# def word_count(s):
#     return len(s.split())
# print(word_count("I love python programming"))

# def is_armstrtong(n):
#     power=len(str(n))
#     total=sum (int(d)** power for d in str(n))
#     return total==n
# print(is_armstrtong(153))