import subprocess as sp

CMD = ["python3", "whatis.py"]
TESTS = [
    "0",
    "1",
    "11",
    "-10",
    "",
    "ciao",
    ["10", "420"],
    ["1", "10", "900"]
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