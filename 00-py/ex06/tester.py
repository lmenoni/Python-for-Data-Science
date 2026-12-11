import subprocess as sp
from ft_filter import ft_filter as myfilter


CMD = ["python3", "filterstring.py"]
TESTS = [
    ["Python 3.0, released in 2008, was a major revision.", "6"],
    ["Hello World!!", "5"],
    "",
]

count = 0
for x in TESTS:
    print("Test:", count)

    if type(x).__name__ == "list":
        for i in x:
            CMD.append(i)
        sp.run(CMD)
        for i in x:
            CMD.pop()
    else:
        CMD.append(x)
        sp.run(CMD)
        CMD.pop()
    count += 1

