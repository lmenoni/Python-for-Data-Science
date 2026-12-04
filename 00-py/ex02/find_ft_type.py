
TYPES_DICT = { list: "List :", tuple: "Tuple :", set: "Set :", dict: "Dict :", str: "is in the kitchen :"}

def all_thing_is_obj(object: any) -> int:
    Type = type(object)

    try:
        if (Type != str):
            print(TYPES_DICT[Type], Type)
        else:
            print(object, TYPES_DICT[Type], Type)
    except:
        print("Type not found.")

    return 42