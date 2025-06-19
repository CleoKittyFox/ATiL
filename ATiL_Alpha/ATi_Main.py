import ATi_Commands as C


#Declaring INS_SEQ
file_opened = False
while not file_opened:
    print("Please enter the file path for INS_SEQ, leave blank to use the default file \"INS_SEQ\", or type \"exit\" to quit:")
    filepath = input(">> ")
    
    if filepath == "":
        filepath = "INS_SEQ.txt"

    if filepath == "exit":
        file_opened = True
        exit()

    try:
        INS_SEQ = open(filepath)
        file_opened = True
        
    except IsADirectoryError:
        print("Invalid Filepath: The path is a directory, not a file.")
    except PermissionError:
        print("Permission denied: Unable to access the file.")
    except FileNotFoundError:
        print("Invalid Filepath")

INS_SEQ = INS_SEQ.read().upper()
sep = ","
INS_SEQ = INS_SEQ.replace("\n", sep)
INS_SEQ = INS_SEQ.split(sep)

# Declaring GRB_REG
file_opened = False
while not file_opened:
    print("Please enter the file path for GRB_REG, leave blank to use the default file \"GRB_REG\", or type \"exit\" to quit:")
    filepath = input(">> ")

    if filepath == "":
        filepath = "GRB_REG.txt"

    if filepath == "exit":
        file_opened = True
        exit()

    try:
        GRB_REG = open(filepath)
        file_opened = True
        
    except IsADirectoryError:
        print("Invalid Filepath: The path is a directory, not a file.")
    except PermissionError:
        print("Permission denied: Unable to access the file.")
    except FileNotFoundError:
        print("Invalid Filepath")

GRB_REG = GRB_REG.read()
GRB_REG = GRB_REG.split(", ")


# Declaring the first Interpreter Object
ATi_1 = C.ATiCommands(INS_SEQ, GRB_REG)

# <EVAL (OPTIONAL)>
expected = [int(x) for x in GRB_REG]
# </EVAL (OPTIONAL)>

while ATi_1.get_function():
    pass
    
# <EVAL (OPTIONAL)>
if expected == ATi_1.OUT_REG:
    print("Test Passed")
else:
    print("Test Failed")

print("Expected/Actual")

print(expected)
print(ATi_1.OUT_REG)
# </EVAL (OPTIONAL)>