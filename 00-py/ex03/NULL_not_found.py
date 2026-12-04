

def NULL_not_found(object: any) -> int:
    t = type(object)

    match object:
        case None:
            print("Nothing:", object, t)
        case float() if object != object:
            print("Cheese:", object, t)
        case False:
            print("Fake:", object, t)
        case 0:
            print("Zero:", object, t)
        case "":
            print("Empty:", object, t)
        case _:
            print("Type not Found")
            return 1
    return 0