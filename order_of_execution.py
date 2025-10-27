def dec1(func):
    def wrap():
        print("Start dec1")
        func()
        print("End dec1")
    return wrap

def dec2(func):
    def wrap():
        print("Start dec2")
        func()
        print("End dec2")
    return wrap

@dec1
@dec2
def show():
    print("Main function")

show()
