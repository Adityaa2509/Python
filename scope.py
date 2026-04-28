def func():
    #username = 'Tanvi'
    print(username)

username = 'Aditya'
print(username)
func()

# x = 99
# def func2(y):
#     z = x+y
#     return z
# print(func2(1))


# to be avoided always
# x = 99
# def func3():
#     global x
#     x = 19
# func3()
# print(x)


# x = 99
# def func4():
#     x = 88
#     def func5():
#         print(x)
#     return func5   

# result = func4()
# result()


def chaicoder(num):
    def actual(x):
        return x ** num
    return actual

square = chaicoder(2)
ans = square(3)

print(ans)