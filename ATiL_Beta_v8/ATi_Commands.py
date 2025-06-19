#Desc: ATi -> Commands

class ATiCommands:
    def __init__(self, INS_SEQ, GRB_REG: list[int] = None, debug=False):
        # Initialize registers and instruction sequence
        self.PV = 0
        self.PV_init = 0

        self.PC_REG = 0
        self.PC_REG_init = 0

        self.GRB_REG = GRB_REG if GRB_REG is not None else []
        self.GRB_REG_init = self.GRB_REG

        self.OUT_REG = []
        self.OUT_REG_init = []

        self.ACC = 0
        self.ACC_init = 0

        self.MEM_REGS = [0] * 256
        self.MEM_REGS_init = [0] * 256

        self.INS_SEQ = INS_SEQ if INS_SEQ is not None else []
        self.INS_SEQ_init = self.INS_SEQ

        self.opcode = None
        self.opcode_init = None

        self.debugMode = debug

        self.GRB_ERR = False

        self.Subroutine = []
        self.Subroutine_init = []

    class GrabError(Exception):
        def __init__(self, message):
            super().__init__(message)

    def GRB(self):
        
        if len(self.GRB_REG) > 0:  # Check if GRB_REG is not empty
            self.ACC = int(self.GRB_REG.pop(0))
        else:
            raise self.GrabError("GRB_REG is empty. Cannot perform \"GRB\" operation.")

    def OUT(self):
        self.OUT_REG.append(self.ACC)

    def ADD(self, operand1):
        if isinstance(operand1, str):
            if operand1 == "ACC":
                self.ACC += self.ACC
            if operand1.startswith("MEM"):
                reg_idx = int(operand1.lstrip("MEM")) - 1
                self.ACC += self.MEM_REGS[reg_idx]

        else:
            self.ACC += operand1

    def SUB(self, operand1):
        if isinstance(operand1, str):
            if operand1 == "ACC":
                self.ACC -= self.ACC
            if operand1.startswith("MEM"):
                reg_idx = int(operand1.lstrip("MEM")) - 1
                self.ACC -= self.MEM_REGS[reg_idx]

        else:
            self.ACC -= operand1

    def NEG(self):
        self.ACC *= -1

    def MOV(self, operand1, operand2):
        if isinstance(operand1, str):
            if operand1 == "ACC" and operand2.startswith("MEM"):
                try:
                    reg_idx = int(operand2.lstrip("MEM")) - 1
                    self.MEM_REGS[reg_idx] = self.ACC
                except IndexError:
                    raise IndexError("Invalid register index for \"MOV\" operation.")
                
            elif operand1.startswith("MEM") and operand2 == "ACC":
                try:
                    reg_idx = int(operand1.lstrip("MEM")) - 1
                    self.ACC = self.MEM_REGS[reg_idx]
                except IndexError:
                    raise IndexError("Invalid register index for \"MOV\" operation.")
            
            elif operand1.startswith("MEM") and operand2.startswith("MEM"):
                try:
                    reg1_idx = int(operand1.lstrip("MEM")) - 1
                    reg2_idx = int(operand2.lstrip("MEM")) - 1
                    self.MEM_REGS[reg2_idx] = self.MEM_REGS[reg1_idx]
                except IndexError:
                    raise IndexError("Invalid register index for \"MOV\" operation.")

            else:
                raise ValueError("Invalid register names for \"MOV\" operation.")

        elif isinstance(operand1, int):    
            if operand2.startswith("MEM"):
                try:
                    reg_idx = int(operand2.lstrip("MEM")) - 1
                    self.MEM_REGS[reg_idx] = operand1
                except IndexError:
                    raise IndexError("Invalid register index for \"MOV\" operation.")

            elif operand2 == "ACC":
                try:
                    self.ACC = operand1
                except IndexError:
                    raise IndexError("Invalid register index for \"MOV\" operation.")
            
            else:
                raise ValueError("Invalid register names for \"MOV\" operation.")

        else:
            raise ValueError("Invalid register names for \"MOV\" operation.")
        
    def SWP(self, operand1):
        if operand1.startswith("MEM"):
            reg_idx = int(operand1.lstrip("MEM")) - 1
            self.ACC, self.MEM_REGS[reg_idx] = self.MEM_REGS[reg_idx], self.ACC
        else:
            raise ValueError("Invalid register name for \"SWP\" operation.")

    def NOP(self):
        pass # No operation

    def JMP(self, operand1):
        try:
            self.PC_REG = self.INS_SEQ.index(operand1 + ":")
        except ValueError:
            raise ValueError(f"\"{operand1}\" is not a valid label.")

    def JEZ(self, operand1):
        try:
            if self.ACC == 0:
                self.PC_REG = self.INS_SEQ.index(operand1 + ":")
            else:
                self.PC_REG += 1
        except ValueError:
            raise ValueError(f"\"{operand1}\" is not a valid label.")

    def JNZ(self, operand1):
        try:
            if self.ACC != 0:
                self.PC_REG = self.INS_SEQ.index(operand1 + ":")
            else:
                self.PC_REG += 1
        except ValueError:
            raise ValueError(f"\"{operand1}\" is not a valid label.")

    def JLZ(self, operand1):
        try:
            if self.ACC < 0:
                self.PC_REG = self.INS_SEQ.index(operand1 + ":")
            else:
                self.PC_REG += 1
        except ValueError:
            raise ValueError(f"\"{operand1}\" is not a valid label.")

    def JGZ(self, operand1):
        try:
            if self.ACC > 0:
                self.PC_REG = self.INS_SEQ.index(operand1 + ":")
            else:
                self.PC_REG += 1
        except ValueError:
            raise ValueError(f"\"{operand1}\" is not a valid label.")
        
    def INC(self, operand1):
        if operand1.startswith("MEM"):
            reg_idx = int(operand1.lstrip("MEM")) - 1
            self.MEM_REGS[reg_idx] += 1
        elif operand1 == "ACC":
            self.ACC += 1
        else:
            raise ValueError("Invalid register name for \"INC\" operation.")
        
    def DEC(self, operand1):
        if operand1.startswith("MEM"):
            reg_idx = int(operand1.lstrip("MEM")) - 1
            self.MEM_REGS[reg_idx] -= 1
        elif operand1 == "ACC":
            self.ACC -= 1
        else:
            raise ValueError("Invalid register name for \"DEC\" operation.")

    #Subroutine (Branch) Jumps
    def SEZ(self, operand1):
        try:
            if self.ACC == 0:
                self.Subroutine.append(self.PC_REG + 1)
                self.PC_REG = self.INS_SEQ.index(operand1 + ":")
            else:
                self.PC_REG += 1
        except ValueError:
            raise ValueError(f"\"{operand1}\" is not a valid label.")

    def SNZ(self, operand1):
        try:
            if self.ACC != 0:
                self.Subroutine.append(self.PC_REG + 1)
                self.PC_REG = self.INS_SEQ.index(operand1 + ":")
            else:
                self.PC_REG += 1
        except ValueError:
            raise ValueError(f"\"{operand1}\" is not a valid label.")

    def SLZ(self, operand1):
        try:
            if self.ACC < 0:
                self.Subroutine.append(self.PC_REG + 1)
                self.PC_REG = self.INS_SEQ.index(operand1 + ":")
            else:
                self.PC_REG += 1
        except ValueError:
            raise ValueError(f"\"{operand1}\" is not a valid label.")

    def SGZ(self, operand1):
        try:
            if self.ACC > 0:
                self.Subroutine.append(self.PC_REG + 1)
                self.PC_REG = self.INS_SEQ.index(operand1 + ":")
            else:
                self.PC_REG += 1
        except ValueError:
            raise ValueError(f"\"{operand1}\" is not a valid label.")
        
    def RFS(self):
        try:
            self.PC_REG = self.Subroutine.pop()
        except IndexError:
            raise IndexError(f"There is no subroutine to return from.")

    def RET(self, operand1):
        self.OUT_REG.append(operand1)
    
    def get_function(self):
        if self.PC_REG > len(self.INS_SEQ) - 1:
            print("No more Instructions.")
            return False
        try:
            try:
                instruction = self.INS_SEQ[self.PC_REG]
            except IndexError:
                print("No more Instructions.")
                return False
            pieces = instruction.split()

            if len(pieces) != 0:
                if pieces[0].startswith("#"):
                    self.opcode = "NOP"
                    return True
                
                elif pieces[0].endswith(":"):
                    self.opcode = "NOP"
                    return True
                else:
                    self.opcode = pieces[0]


                
            else:
                self.opcode = "NOP"
                return True

            if len(pieces) > 1:
                operand1 = int(pieces[1]) if pieces[1].lstrip('-').isdigit() else pieces[1]
            else:
                operand1 = None
            operand2 = pieces[2] if len(pieces) > 2 else None

            match self.opcode:
                # Basic Instructions
                case "NOP":
                    self.NOP()
                case "GRB":
                    self.GRB()
                case "OUT":
                    self.OUT()
                case "MOV":
                    self.MOV(operand1, operand2)
                case "SWP":
                    self.SWP(operand1)
                case "RET":
                    self.RET(operand1)

                # Arithmetic Instructions
                case "ADD":
                    self.ADD(operand1)
                case "SUB":
                    self.SUB(operand1)
                case "NEG":
                    self.NEG()
                case "INC":
                    self.INC(operand1)
                case "DEC":
                    self.DEC(operand1)

                # Conversion Instructions
                case "CHR":
                    self.CHR()
                case "NUM":
                    self.NUM()
                    
                # Jump Instructions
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
                
                # Subroutine Instructions
                case "SEZ":
                    self.SEZ(operand1)
                case "SNZ":
                    self.SNZ(operand1)
                case "SLZ":
                    self.SLZ(operand1)
                case "SGZ":
                    self.SGZ(operand1)
                case "RFS":
                    self.RFS()

                # Unknown Instructions (errors)
                case _:
                    raise SyntaxError(f"Unknown opcode: {self.opcode}")
                
        except self.GrabError as e:
            print(e)
            self.GRB_ERR = True
            return False
        
        finally:
            if self.debugMode and self.opcode not in {"NOP"}:
                if self.GRB_ERR:
                    print("--- --- --- --- --- --- ---")
                    print("\"GRB_ERR\" DEBUG:")
                    print(f"OPCODE = {self.opcode}")
                    print(f"ACC    = {self.ACC}")
                    print(f"PC     = {self.PC_REG}")
                    print("--- --- --- --- --- --- ---")

                else:
                    print("--- --- --- --- --- --- ---")
                    print("DEBUG:")
                    print(f"OPCODE = {self.opcode} {operand1} {operand2}")
                    print(f"ACC    = {self.ACC}")
                    print(f"PC     = {self.PC_REG}")
                    print("--- --- --- --- --- --- ---")

            if self.opcode not in {"JMP", "JEZ", "JNZ", "JLZ", "JGZ", "JRO"}:
                self.PC_REG += 1
        return True



    #EVAL ONLY
    def reset(self):
        self.PV = self.PV_init
        self.PC_REG = self.PC_REG_init
        self.GRB_REG = self.GRB_REG_init
        self.OUT_REG = []
        self.ACC = self.ACC_init
        self.MEM_REGS = self.MEM_REGS_init
        self.INS_SEQ = self.INS_SEQ_init
        self.Subroutine = self.Subroutine_init

        self.opcode = self.opcode_init