
def all_thing_is_obj(object: any) -> int:
    Type = type(object)

    match object:
        case list():
            print("List :", Type)
        case tuple():
            print("Tuple :", Type)
        case set():
            print("Set :", Type)
        case dict():
            print("Dict :", Type)
        case str():
            print(object, "is in the kitchen:", Type)
        case _:
            print("Type not found.")

    return 42