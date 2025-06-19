import ATi_Scenarios as Scen

import os
import time

class UI:

    def __init__(self):
        self.ins_seqFilepath = "INS_SEQ.txt"
        self.grb_regFilepath = "GRB_REG.txt"
        self.programDir = "ATiL_Programs/"
        self.ins_seqDirLib = "ATiL_INS_SEQ/"
        self.grb_regDirLib = "ATiL_GRB_REG/"


        self.INS_SEQ = []
        self.GRB_REG = []
        self.scen_number = "0"
        self.eval_mode = False
        self.first_time = True
        self.debug = False

    def mainUI(self):
        if self.first_time:
            os.system('cls' if os.name == 'nt' else 'clear')
        self.mode()


    def mode(self):
        modes = [
            "Interpreter",
            "Evaluation",
            "Debug",
            "Quit",
        ]

        if self.first_time:
            print("Booting up..")
            time.sleep(1.5)
            self.first_time = False

        logo = open("logo.txt")

        for i in logo:
            print(i.strip("\n"))
            time.sleep(0.05)

        time.sleep(0.2)
        print("Welcome to the ATi Main Menu.")

        time.sleep(1)
        print("Modes:")
        time.sleep(0.5)
        x = 1
        for i in modes:
            time.sleep(0.3)
            print(f"{x}. {i}")
            x += 1


        while True:
            time.sleep(0.3)
            print("Choose a Mode:")
            mode = input(">> ")
            if mode.isdigit():
                try:
                    mode = str(int(mode) - 1)
                    modes[int(mode)]

                except TypeError:
                    print("Invalid Mode.")
                    continue

                except IndexError:
                    print("Invalid Mode.")
                    continue
            
            else:
                print("Invalid Mode.")
                continue


            if mode == (str(modes.index("Interpreter"))):
                break

            elif mode == (str(modes.index("Evaluation"))):
                self.eval_mode = True
                self.scenario()
                break

            elif mode == (str(modes.index("Debug"))):
                self.debug = True
                break

            elif mode == (str(modes.index("Quit"))):
                exit()

        self.ins_seq()

        if mode != (str(modes.index("Evaluation"))):
            self.grb_reg()


    def scenario(self):
        time.sleep(1)
        print("Scenarios:")
        time.sleep(0.3)

        x = 1
        for i in Scen.scenarios:
            time.sleep(0.3)
            print(f"{x}. {i.name}")
            x += 1
            
        while True:
            time.sleep(0.3)
            print("Choose a Scenario to run:")
            self.scen_number = input(">> ").strip()

            if self.scen_number.isdigit():
                try:
                    Scen.scenarios[int(self.scen_number) - 1]
                    self.scen_number = int(self.scen_number) - 1
                    break
                except TypeError:
                    time.sleep(0.3)
                    print("Invalid Scenario.")
                except IndexError:
                    time.sleep(0.3)
                    print("Invalid Scenario.")
                
            else:
                time.sleep(0.3)
                print("Invalid Scenario.")
        

    def ins_seq(self):
        #Declaring INS_SEQ
        file_opened = False
        while not file_opened:
            time.sleep(1)
            print("Please enter the file name for INS_SEQ, leave blank to use the default file \"INS_SEQ.txt\":")
            self.ins_seqFilepath = input(">> ")

            self.ins_seqFilepath = self.ins_seqFilepath.replace("\\", "/")

            if self.ins_seqFilepath == "":
                self.ins_seqFilepath = "INS_SEQ.txt"

            try:
                self.INS_SEQ = open(self.ins_seqFilepath)
                file_opened = True
                
            except IsADirectoryError:
                time.sleep(0.3)
                print(f"Invalid filepath: \"{self.ins_seqFilepath.split("/")[-1]}\" is a directory, not a file.")
            except PermissionError:
                time.sleep(0.3)
                print(f"Permission denied: Unable to access the file: \"{self.ins_seqFilepath.split("/")[-1]}\"")
            except FileNotFoundError:
                try:
                    self.ins_seqFilepath = self.ins_seqFilepath.strip() + ".txt"
                    self.INS_SEQ = open(self.ins_seqFilepath)
                    file_opened = True

                except FileNotFoundError:
                    try:
                        self.ins_seqFilepath = self.ins_seqFilepath.strip()[:-4]
                        self.INS_SEQ = open(f"{self.programDir}{self.ins_seqDirLib}{self.ins_seqFilepath}")
                        file_opened = True
                    except FileNotFoundError:
                        try:
                            self.ins_seqFilepath = self.ins_seqFilepath.strip() + ".txt"
                            self.INS_SEQ = open(f"{self.programDir}{self.ins_seqDirLib}{self.ins_seqFilepath}")
                            file_opened = True
                        except FileNotFoundError:
                            time.sleep(0.3)
                            print(f"File does not exist: \"{self.ins_seqFilepath.split("/")[-1]}\"")

        self.INS_SEQ = self.INS_SEQ.read().upper()
        sep = ","
        self.INS_SEQ = self.INS_SEQ.replace("\n", sep)
        self.INS_SEQ = self.INS_SEQ.split(sep)

    def grb_reg(self):
        # Declaring GRB_REG
        file_opened = False
        while not file_opened:
            time.sleep(1)
            print("Please enter the file name for GRB_REG, leave blank to use the default file \"GRB_REG.txt\":")
            self.grb_regFilepath = input(">> ")

            self.grb_regFilepath = self.grb_regFilepath.replace("\\", "/")

            if self.grb_regFilepath == "":
                self.grb_regFilepath = "GRB_REG.txt"

            try:
                self.GRB_REG = open(self.grb_regFilepath)
                file_opened = True
                
            except IsADirectoryError:
                time.sleep(0.3)
                print(f"Invalid filepath: \"{self.grb_regFilepath.split("/")[-1]}\" is a directory, not a file.")
            except PermissionError:
                time.sleep(0.3)
                print(f"Permission denied: Unable to access the file: \"{self.grb_regFilepath.split("/")[-1]}\"")
            except FileNotFoundError:
                try:
                    self.grb_regFilepath = self.grb_regFilepath.strip() + ".txt"
                    self.GRB_REG = open(self.grb_regFilepath)
                    file_opened = True

                except FileNotFoundError:
                    try:
                        self.grb_regFilepath = self.grb_regFilepath.strip()[:-4]
                        self.GRB_REG = open(f"{self.programDir}{self.grb_regDirLib}{self.grb_regFilepath}")
                        file_opened = True
                    except FileNotFoundError:
                        try:
                            self.grb_regFilepath = self.grb_regFilepath.strip() + ".txt"
                            self.GRB_REG = open(f"{self.programDir}{self.grb_regDirLib}{self.grb_regFilepath}")
                            file_opened = True
                        except FileNotFoundError:
                            time.sleep(0.3)
                            print(f"File does not exist: \"{self.grb_regFilepath.split("/")[-1]}\"")

        self.GRB_REG = self.GRB_REG.read()
        self.GRB_REG = self.GRB_REG.split(", ")

        for idx, i in enumerate(self.GRB_REG):
            if not i.lstrip("-").isdigit():
                raise ValueError(f"Invalid GRB_REG value: \"{i}\" at position {idx} contains invalid characters.")