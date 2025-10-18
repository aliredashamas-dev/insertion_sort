#insertion sort
blacklist = [80, 30, 60, 70, 20, 50]

n = len(blacklist)
# outer loop that picks a value to be sorted.
for i in range(1,n): # starts from index 1
  insert_index = i   # index to be sorted
  current_value = blacklist[i] # value of i
  for j in range(i-1, -1, -1): # to compare the value on the left
     if blacklist[j] > current_value: 
       blacklist[j+1] = blacklist[j]
       insert_index = j
     else:
       break
  blacklist[insert_index] = current_value # action 

print(blacklist)

