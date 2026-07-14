def decorator(dipak):
    def inner():
        print('before calling')
        dipak()
        print('after calling')
    return inner
@decorator
def greet():
    print('hello world')
greet()    
