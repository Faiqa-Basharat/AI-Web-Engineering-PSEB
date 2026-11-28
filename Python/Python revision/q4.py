def merge_unique(list1,list2):
  merged = list1 + list2
  unique=[]
  for num in merged:
    found = False
    for item in unique:
      if num == item:
       found = True
    if not found:
      unique.append(num)
  unique.sort()
  return unique
print(merge_unique([3,1,5],[5,2,3]))