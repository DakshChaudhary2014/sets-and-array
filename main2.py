import array as arr

array_num = arr.array('i',[1,2,3,4,5,3,7,9,1])
print("original array",array_num)

print("no. of occurences of the no. 3 in the said array",array_num.count(3))

array_num.reverse()
print("reverse order:", array_num)


