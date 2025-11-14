def custom_decorator(func):
    def wrapper(*args , **kwargs):
        print('Hello decorator')
        result =func(*args , **kwargs)
        print('Helo after2')
        return result
    return wrapper
    
@custom_decorator
def my_function():
    print('hello')

my_function()
    


