import sys

   
class DialogCharacter: 
    attributes = {}
    
    #def speak(line):

#So line splitting is kind of not as efficient as what we could be doing, which is essentially just pretending the entire script is one big line of code.
class UtalkInterpreter:
    
    
    def print_all_timelines(self):
        for t in self.timelines:
            t.print_contents()
    
    def __init__(self):
        self.timelines = []
        
    def random_function(self):
        print("Function")
        
    def parse(self, code):
        lines = code.split("\n")
        timeline = None
        for line in lines:
            line = line.strip()
            if line.startswith("HEADER"):
                content = line[6::]
                timeline = UtalkTimeline()
                timeline.timeline_name = content
                self.timelines.append(timeline)
            elif line.startswith("use(") and line.endswith(")"):
                content = line[4:-1]
                use_statement = UtalkUseStatement("use", content)
                timeline.add_statement(use_statement)
    
            elif line.startswith("set "):
                content = line[::]
                #arithmetic = content[4::]
                var_statement = UtalkVarStatement("var", content)
                timeline.add_statement(var_statement)
            
            elif line.startswith("if ") and line.endswith("{"):
                content = line
                opener, closer = self.find_parenthesis(line)
                conditional = line[opener:closer]
                conditional_statement = UtalkConditionalStatement("if", conditional)
                timeline.add_statement(conditional_statement)
            
            elif line.endswith("}"):
                pop_statement = UtalkPopStatement("pop", None)
                timeline.add_statement(pop_statement)
            
            elif line.startswith("else"):
                else_statement = UtalkElseStatement("else", None)
                timeline.add_statement(else_statement)
        if timeline == None:
            print("No Header Statement in this file. Could not start parsing.")
                
    #Do a lot of try statements. 
    #Replace the cascading if statements with either a switch statement or just a lot of elifs instead
    def execute(self, code):
        variables = {}
        lines = code.split("\n")

        #We'd end up stacking conditionals on top of each other, so we need to treat it like a stack.
        #Important, just go ahead and make this into a list of booleans instead of a list of strings that have to be reprocessed.
        conditionals = []
        for line in lines:
            line = line.strip()
        
            if line.startswith("use(") and line.endswith(")"):
                content = line[4:-1]
                #print(content)
                """should_proceed = True
                for condition in conditionals:
                    if process_conditional(condition) == False:
                        should_proceed = False
                        break
                if should_proceed:"""
                if False not in conditionals:
                    print(content)
            
            elif line.startswith("set "):
                self.add_variable(line, variables)
            elif line.startswith("if ") and line.endswith("{"):
                content = line
                opener, closer = self.find_parenthesis(line)
                conditional = line[opener:closer]
                #print(conditional)
                #print(process_conditional(conditional))
                conditionals.append(self.process_conditional(conditional, variables))
                """content = line.split()
                print(content[3::], "AH")
                print(content)
                variables[content[1]] = content[3]
                print("This is the variable line, we are going to add it to the variables dictionary")
                print(variables)
                """
            #elif
            elif line.endswith("}"):
                conditionals.pop()
    
    #def new
    def greatest_execute(self, timeline):
        variables = {}
        conditionals = []
        for statement in timeline.statements:
            statement.execute(variables, conditionals)
    
    @staticmethod
    def find_parenthesis(line):
        try:
            opener_parenthesis = line.index("(") + 1
            closing_parenthesis = line.index(")")
        except ValueError:
            raise SyntaxError("Malformed if statement")
        #print("Parentheses starts at index ", opener_parenthesis, " and ends on ", closing_parenthesis)
        return opener_parenthesis, closing_parenthesis
     
    def determine_type(variable):
        try:
            return int(variable)
        except ValueError:
            if variable.lower() == "true":
                return True
            elif variable.lower() == "false":
                return False
            return variable
    #We can dissolve this into two functions, one that does the actual arithmetic and one that does the variably stuff

    def process_arithmetic(self, ):
        pass

class UtalkTimeline:
    timeline_name = ""
    
    def __init__(self):
        self.statements = []
    #def add_statement(self, operation, content):
        #statement = UtalkStatement(operation, content)
        #self.statements.append(statement)
    def add_statement(self, statement):
        self.statements.append(statement)
    
    def print_contents(self):
        print(self.timeline_name)
        for statement in self.statements:
            statement.print_statement()
    
    
class UtalkStatement:
    operation = ""
    content = ""
    #agent = ""
    #, agent
    def __init__(self, operation, content):
        self.operation = operation  # Instance attribute
        self.content = content    # Instance attribute
        #self.agent = agent 
    
    def print_statement(self):
        print(self.operation, self.content)
    
    def execute(self, variables, conditionals):
        pass

class UtalkUseStatement(UtalkStatement):
    
    def execute(self, variables, conditionals):
        #print("Trying to speak")
        if False not in conditionals:
            print(self.content)

class UtalkVarStatement(UtalkStatement):

    def execute(self, variables, conditionals):
        self.add_variable(self.content, variables)
        print(variables)
        
    def add_variable(self, line, variables):
        math_symbols = ["+", "-", "*", "/"]
        variable_value = 0
        content = line.split()
        variable_value = content[3]
        arithmetic = content[4::]
        next_operation = ""
        #Immediate first thought; We could just add negatives and multiply by fractions.
        #Look I thought it was cool I think it works for subtraction.
        for item in arithmetic:
            #print("We are checking the arithmetic")
            if next_operation != "":
                if next_operation == "+" or next_operation == "-":
                    #print("Trying to add")
                    #if isinstance(variable_value, int) and isinstance(item, int):
                    try:
                        variable_value = int(variable_value) + (int(item) * -1 if next_operation == "-" else 1)
                    except:
                        print("One or more values were incorrect")
                """if next_operation == "-":
                    print("Trying to subtract")
                    #if isinstance(variable_value, int) and isinstance(item, int):
                    try:
                        variable_value = int(variable_value) - int(item)
                    except:
                        print("One or more values were incorrect")"""
                #variable_value = int(variable_value) * (1 if next_operation == "/" else 0 / int(item))
                if next_operation == "*":
                    #print("Trying to multiply")
                    #if isinstance(variable_value, int) and isinstance(item, int):
                    try:
                        variable_value = int(variable_value) * int(item)
                    except:
                        print("One or more values were incorrect")
                #Now for division, we need to change it to a fraction
                if next_operation == "/":
                    #print("Trying to divide")
                    #if isinstance(variable_value, int) and isinstance(item, int):
                    try:
                        variable_value = int(variable_value) / int(item)
                    except:
                        print("One or more values were incorrect")
                next_operation == ""
            if item in math_symbols:
                #print("This is a math operation. Setting it to ", item)
                next_operation = item
                
        variables[content[1]] = variable_value
        #print("This is the variable line, we are going to add it to the variables dictionary")
        #print(variables)

class UtalkConditionalStatement(UtalkStatement):
    def execute(self, variables, conditionals):
        conditionals.append(self.process_conditional(self.content, variables))
        
    def process_conditional(self, conditional, variables):
        #symbols = ["==", ">=", "<=", "!="]
        content = conditional.split()
        operation = content[1]
        operand_1 = content[0]
        operand_2 = content[2]
        if operand_1 in variables:
            operand_1 = variables[operand_1]
        if operand_2 in variables:
            operand_2 = variables[operand_2]
        #print(operand_1, operand_2)
        #print(type(operand_2))
        try:
            operand_1 = int(operand_1)
            operand_2 = int(operand_2)
        except:
            pass
        if operation == "==":
            #print("We are doing an equals operation")
            return operand_1 == operand_2
        if operation == ">=":
            return operand_1 >= operand_2
        if operation == "<=":
            return operand_1 <= operand_2
        if operation == "!=":
            return operand_1 != operand_2

class UtalkElseStatement(UtalkStatement):
    def execute(self, variables, conditionals):
        if conditionals.pop() == True:
            conditionals.append(False)
        else:
            conditionals.append(True)

class UtalkPopStatement(UtalkStatement):
    
    def execute(self, variables, conditionals):
        conditionals.pop()

def insert_variable(line):
    pass

#Mathery mathery math
#This run file doesn't need to create a Timeline. What could happen is that parse goes in, and then...
#What do we do with new timelines?
def run_file(filename):
    with open(filename, "r") as f:
        code = f.read()

    interpreter = UtalkInterpreter()
    #print(interpreter)
    #interpreter.random_function()
    timeline = interpreter.parse(code)
    #timeline.print_contents()
    #interpreter.print_all_timelines()
    #interpreter.execute(code)
    for t in interpreter.timelines:
        interpreter.greatest_execute(t)
    #use_statement = UtalkUseStatement("use", "I am saying words")
    #var_statement = UtalkVarStatement("var", "set x = 2 + 2")
    #conditional_statement = UtalkConditionalStatement("if", "2 == 2")
    
    #conditional_statement.execute({}, [])
    
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python utalk.py script.utalk")
    else:
        run_file(sys.argv[1])
