# Write a python program to store all the programming languages known to you using
# Set.

s=input("Enter the set value separated by comma")
s1={eval(i)for i in s.split(",")}

print (type(s1))