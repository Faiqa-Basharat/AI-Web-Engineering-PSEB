prices = [450, 1200, 300, 980, 75, 7000]
high = prices[0]
low = prices[0]
for i in prices:
  if i >=high:
    high = i
  if i < low:
    low = i