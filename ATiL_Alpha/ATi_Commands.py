#Desc: ATi -> Commands

class ATiCommands:
    def __init__(self, INS_SEQ, GRB_REG: list[int] = None):
        # Initialize registers and instruction sequence
        self.PV = 0
        self.PC_REG = 0
        self.GRB_REG = GRB_REG if GRB_REG is not None else []
        self.OUT_REG = []
        self.ACC = 0
        self.MEM_REGS = [0] * 8  # Memory Registers 1-8
        self.INS_SEQ = INS_SEQ if INS_SEQ is not None else []

        self.opcode = None

    class GrabError(Exception):
        def __init__(self, message):
            super().__init__(message)

    def GRB(self):
        if len(self.GRB_REG) > 0:  # Check if GRB_REG is not empty
            self.ACC = int(self.GRB_REG.pop(0))
        else:
            raise self.GrabError("GRB_REG is empty. Cannot perform GRB operation.")

    def OUT(self):
        self.OUT_REG.append(self.ACC)

    def ADD(self, operand1):
        if isinstance(operand1, str):
            if operand1 == "ACC":
                self.ACC += self.ACC
            if operand1.startswith("MEM_REG"):
                reg_idx = int(operand1[-1]) - 1
                self.ACC += self.MEM_REGS[reg_idx]
        else:
            self.ACC += operand1

    def SUB(self, operand1):
        if isinstance(operand1, str):
            if operand1 == "ACC":
                self.ACC -= self.ACC
            if operand1.startswith("MEM_REG"):
                reg_idx = int(operand1[-1]) - 1
                self.ACC -= self.MEM_REGS[reg_idx]
        else:
            self.ACC -= operand1

    def NEG(self):
        self.ACC *= -1

    def MOV(self, operand1, operand2):
        if operand1 == "ACC" and operand2.startswith("MEM_REG"):
            reg_idx = int(operand2[-1]) - 1
            self.MEM_REGS[reg_idx] = self.ACC
        elif operand1.startswith("MEM_REG") and operand2 == "ACC":
            reg_idx = int(operand1[-1]) - 1
            self.ACC = self.MEM_REGS[reg_idx]
        elif operand1.startswith("MEM_REG") and operand2.startswith("MEM_REG"):
            reg1_idx = int(operand1[-1]) - 1
            reg2_idx = int(operand2[-1]) - 1
            self.MEM_REGS[reg2_idx] = self.MEM_REGS[reg1_idx]
        else:
            raise ValueError("Invalid register names for MOV operation.")

    def SWP(self, operand1):
        if operand1.startswith("MEM_REG"):
            reg_idx = int(operand1[-1]) - 1
            self.ACC, self.MEM_REGS[reg_idx] = self.MEM_REGS[reg_idx], self.ACC
        else:
            raise ValueError("Invalid register name for SWP operation.")

    def NOP(self):
        pass

    def JMP(self, operand1):
        self.PC_REG = operand1

    def JEZ(self, operand1):
        if self.ACC == 0:
            self.PC_REG = operand1
        else:
            self.PC_REG += 1

    def JNZ(self, operand1):
        if self.ACC != 0:
            self.PC_REG = operand1
        else:
            self.PC_REG += 1

    def JLZ(self, operand1):
        if self.ACC < 0:
            self.PC_REG = operand1
        else:
            self.PC_REG += 1

    def JGZ(self, operand1):
        if self.ACC > 0:
            self.PC_REG = operand1
        else:
            self.PC_REG += 1

    def JRO(self, operand1):
        if isinstance(operand1, str):
            if operand1 == "ACC":
                self.PC_REG += self.ACC
        else:
            self.PC_REG += operand1

    def get_function(self):
        if self.PC_REG > len(self.INS_SEQ) - 1:
            print("No more Instructions.")
            return False
        try:
            instruction = self.INS_SEQ[self.PC_REG]
            pieces = instruction.split()
            self.opcode = pieces[0]
            if len(pieces) > 1:
                operand1 = int(pieces[1]) if pieces[1].lstrip('-').isdigit() else pieces[1]
            else:
                operand1 = None
            operand2 = pieces[2] if len(pieces) > 2 else None

            match self.opcode:
                case "NOP":
                    self.NOP()
                case "GRB":
                    self.GRB()
                case "OUT":
                    self.OUT()
                case "ADD":
                    self.ADD(operand1)
                case "SUB":
                    self.SUB(operand1)
                case "NEG":
                    self.NEG()
                case "MOV":
                    self.MOV(operand1, operand2)
                case "SWP":
                    self.SWP(operand1)
                case "JMP":
                    self.JMP(operand1)
                case "JEZ":
                    self.JEZ(operand1)
                case "JNZ":
                    self.JNZ(operand1)
                case "JLZ":
                    self.JLZ(operand1)
                case "JGZ":
                    self.JGZ(operand1)
                case "JRO":
                    self.JRO(operand1)
                case _:
                    print(f"Unknown opcode: {self.opcode}")
        except self.GrabError as e:
            print(e)
            return False
        except IndexError:
            print("No more Instructions.")
            return False
        finally:
            if self.opcode not in {"JMP", "JEZ", "JNZ", "JLZ", "JGZ", "JRO"}:
                self.PC_REG += 1
        return True
