import ATi_Commands as C
import ATi_UI as ui
import ATi_Scenarios as Scen

UI_1 = ui.UI()

UI_1.mainUI()

# Declaring the first Interpreter Object
ATi_1 = C.ATiCommands(UI_1.INS_SEQ, UI_1.GRB_REG, UI_1.debug)

passed = True
if UI_1.eval_mode and passed: #Eval Mode

    for i in range(len(Scen.scenarios[UI_1.scen_number].test_cases)):
        ATi_1.GRB_REG = Scen.scenarios[UI_1.scen_number].test_cases[i].case
        ATi_1.GRB_REG_init = Scen.scenarios[UI_1.scen_number].test_cases[i].case
        ATi_1.reset()
        
        print("")

        while ATi_1.get_function():
            pass
        
        if Scen.scenarios[UI_1.scen_number].test_cases[i].expected == ATi_1.OUT_REG:
            print("--- --- --- --- --- --- ---")
            print("Test Passed")
            print("--- --- --- --- --- --- ---")
            
        else:
            print("--- --- --- --- --- --- ---")
            print("Test Failed")
            print("--- --- --- --- --- --- ---")
            passed = False

        print("Expected / Actual")

        print(Scen.scenarios[UI_1.scen_number].test_cases[i].expected)
        print(ATi_1.OUT_REG)
        

    if passed:
        print("--- --- --- --- --- --- ---")
        print("Scenario Passed.")
        print("--- --- --- --- --- --- ---")
    else:
        print("--- --- --- --- --- --- ---")
        print("Scenario Failed.")
        print("--- --- --- --- --- --- ---")


else: #Interpreter Mode
    while ATi_1.get_function():
        pass

    print("--- --- --- --- --- --- ---")
    print("Output:")
    print(ATi_1.OUT_REG)
    print("--- --- --- --- --- --- ---")