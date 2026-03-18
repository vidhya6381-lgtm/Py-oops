'''
#Iterator ----> iter()
l=[34,5,66,True,"hello"]
for i in l:
  print(i)
result=iter(l)
print(result)
print(next(result))
print(next(result))
print(next(result))
print(next(result))
print(next(result))
'''
'''
#Generator----> yield

def my_gen():
    a=10
    b=20
    c=30
    yield a
    yield b
    yield c
m=my_gen()
print(next(m))
print(next(m))
print(next(m))
'''

'''
#closure
def outer(x):
    n=x
    def inner():
        return n+10
    return inner()
    
print(outer(5))


'''
''' 
#decorator

def my_decorator(fun):
    def wrapper():
        print("before")
        fun()
        print("after")
    return wrapper
@my_decorator
def say_hello():
    print("hello")
say_hello()

'''














        





















                     
