"""Strings"""

# String uses some extra space
a = "jskdjskjdk j ksjdksjkdj j ksjdkjskdjskj jksjdksjdkj"

# each character of string has a unicode
a = "A"
print(ord(a))

# string stores these unicode thats why use extra space

a = 65
print(chr(a)) # unicode to character


# String has indexing so we can access each character
# start from 0 (positive indexing)
# negative indexing last se start hoti from -1
st = "SHER"

# access index values
print(st[1])
print(st[3])
# print(st[5]) # error - index out of range

print(st[-1], st[3])



# String Slicing
# string mei se ek part ko slice karke bhar nikal rahe
st2 = "Sher Coder"

# stop se ek kam tak chalta
# st[start : stop : steps]
print(st2[0:4])
print(st2[5:10])

print(st2[5::1]) # by default till end
print(st2[5::]) # by default steps 1
print(st2[::]) # by default start 0sss

# Note: Strings ke individual indexes ko access karke unki value character ko change nahi karsakte