a={"a", "b" , "c"}
b={1,2,3}
c={ "a","d","e","f","k"}

a.add("d")
print(a)
#adds a element to set 
# output=> {'a', 'b', 'c', 'd'}

b.clear()
print(b)
# clears the elements in the set and returns set()
#output=>set()

d=a.copy()
print(d)
# copies the element from a and stores in d
#output=>{'b', 'c', 'a'}

e=c.difference(a)
print(e)
# removes the common element c and a
# output => {"e","f"}

c.discard("k")   
print(c)
# removes the particular element 
# output=>{'e', 'f', 'a', 'd'}

kk=a.intersection(c)
print(kk)
# only prints the common element in the both set and returns a new set
#output=>{'a'}

a.intersection_update(c)
print(a)
#only prints the common element in the both set,
#output=>{'a'}

c.pop()
print(c)
# removes an element from the set
#output=>'a', 'f', 'e', 'd'}

c.remove("a")
print(c)
# output= >{'k', 'f', 'd', 'e'}
# removes the specified

l=a.symmetric_difference(c)
print(l)
#removes the common element and prints the returns the remaining elements
#output=>{'d', 'b', 'c', 'f', 'k', 'e'}

a.symmetric_difference_update(c)  
print(a)
# it modifies the set A ,it removes the common element
#output=>{'b', 'e', 'f', 'd', 'k', 'c'}

k=a.union(c)
print(k)
# prints all the element in a single set
#output=>{'d', 'b', 'e', 'f', 'a', 'k', 'c'}

f={"s","d","l","f"}
a.update(f)
print(a)
# update the set , by adding new set to another set
#output=>{'s', 'c', 'd', 'a', 'l', 'b', 'f'}

print(a.isdisjoint(c))
#if the elements have intersection prints true , else false
#output=>False

print(a.issubset(c))
#if the elements are subset prints true , else false 
#Set entirely contained in another set
#output=>False

print(a.issuperset(c))
#if the elements are super-subset prints true , else false
#Set that includes all elements of another set

c.difference_update(a)
print(c)  
#updates c,and removes the common element 
#output=>{'d', 'k', 'e', 'f'}
