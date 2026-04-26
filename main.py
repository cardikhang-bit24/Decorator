def add_spinkles(func):
    def wrapper(*args, **kwargs):
        print("You have added spinkles")
        func(*args, **kwargs)
    return wrapper
def add_fudge(func):
    def wrapper(*args, **kwargs):
        print("You have added fudge")
        func(*args, **kwargs)
    return wrapper
@add_spinkles
@add_fudge
def get_ice_cream(flavour):
    print(f"Here is your {flavour} ice cream!")
get_ice_cream("Vanilla")