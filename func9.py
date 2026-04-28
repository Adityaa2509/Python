def even_generator(limit):
    R = range(2,limit+1,2)
    ans = []
    for i in R:
       yield i

for i in even_generator(20):
    print(i)