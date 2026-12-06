#example2
def outer():
    print("outer function started")
    def inner():
        print("inner function started")
    print("outer function calls inner function")
    inner()
outer()
#example3
def outer():
    print("outer function started")
    def inner():
        print("inner function started")
    print("outer function calls inner function")
    inner()
f1 = outer()
f1()
f1()
        

