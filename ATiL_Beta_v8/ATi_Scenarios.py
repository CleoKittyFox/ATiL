class Test_Case:
    def __init__(self, case, expected):
        self.case = case
        self.expected = expected

class Scenario:
    def __init__(self, name, explanation, test_cases):
        self.name = name
        self.explanation = explanation
        self.test_cases = test_cases
    
scenarios = [
    Scenario("Begin Program", "Take the values in GRB_REG and copy them to OUT_REG", [
        Test_Case(
            [-45, 67, -23, 89, 12, -78, 34, 56, -90, 11, 22, -33, 44, -55, 66, -77, 88, -99, 100, -10], 
            [-45, 67, -23, 89, 12, -78, 34, 56, -90, 11, 22, -33, 44, -55, 66, -77, 88, -99, 100, -10]
        ),
        Test_Case(
            [],
            []
        ),
    ]),
    Scenario("The Fibonacci Seqeunce", "No matter the values in GRB_REG, print fibonacci sequence up to 144", [
        Test_Case(
            [0, 1],
            [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]
        ),
        Test_Case(
            [49, -30, 294, 29, 69, 2, -6, 287, 23, 21, 0, 32, 23, 123],
            [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]
        ),
    ]),

]
