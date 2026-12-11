

def ft_filter(function: None, iterable: any ):
    if function is None:
        return (o for o in iterable if o)
    return (o for o in iterable if function(o))

# LIST = ["ciao", "bro", "tutto ok?"]
# DICT = {1:"ciao", 2:"bro", 3:"tutto ok?"}

# def test_func(obj):
#     print(obj)
#     return True

# print("-----------------------")
# print("FT_FILTER")
# print("-----------------------")
# ft_filter(test_func, LIST)
# ft_filter(test_func, DICT)
# print("-----------------------")
# print("BUILT_IN FILTER")
# print("-----------------------")
# filter(test_func, LIST)
# filter(test_func, DICT)

# filter()
# print(filter.__doc__)