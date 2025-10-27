def greet(name):
    def inner(func):
        def wrap():
            print("Hi", name)
            func()
        return wrap
    return inner

@greet("Venkat")
def msg():
    print("Good Morning!")

msg()
