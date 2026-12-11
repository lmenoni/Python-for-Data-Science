import sys
from ft_filter import ft_filter as myfilter

def main():
    argv = sys.argv
    argc = len(argv)

    try:
        assert argc == 3, "wrong number of arguments"
        input_list = argv[1].split(" ")
        threshold = int(argv[2])
        check = lambda s: True if len(s) > threshold else False

        comprehension_list = list([o for o in input_list if check(o)])
        print(comprehension_list)

        # res = list(myfilter(check, input_list))
        # print(res)
        # fres = list(filter(check, input_list))
        # print(fres)
    except (AssertionError, ValueError) as e:
        print("AssertionError:", e)


if __name__ == "__main__":
    main()