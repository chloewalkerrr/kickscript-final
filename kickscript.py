import sys

programLines = []

try:
    programFile = sys.argv[1]
    file = open(programFile)
    programLines = file.read().split("\n")
    file.close()
except Exception as e:
    print("Error while opening file:")
    print(e)
    sys.exit(0)

variables = {}
currentLine = 0
loopStartState = None
loopCounterVar = None

def showError(message):
    print("\n" + message + f" at line {currentLine}")
    sys.exit(0)

while currentLine >= 0 and currentLine < len(programLines):
    lineText = programLines[currentLine].strip()
    if lineText == "":
        currentLine += 1
        continue
    parts = lineText.split(" ")
    command = parts[0]

    if command == "COMMENTARY":
        # just a comment
        pass
    elif command == "SCOREBOARD":
        #print a 
        pieces = []
        for token in parts[1:]:
            if token in variables:
                pieces.append(str(variables[token]))
            else:
                pieces.append(token)
        message = " ".join(pieces)
        print(message)
    elif command == "FULLTIME":
        break
    elif command == "RECIEVE":
        #get user input
        if len(parts) < 2:
            showError("RECIEVE command requires a variable name")
        varName = parts[1]
        userInput = input("")
        variables[varName] = userInput
    elif command == "PASS":
        #assign/store a variable
        if len(parts) < 3:
            showError("PASS command requires a variable name and a value")
        varName = parts[1]
        valueText = parts[2]
        variables[varName] = valueText
    elif command == "SHOOT":
        #multiply two numbers
        if len(parts) < 4:
            showError("SHOOT command requires a variable name and two values")
        leftText = variables.get(parts[1], parts[1])
        rightText = variables.get(parts[2], parts[2])
        resultVar = parts[3]
        try:
            leftNum = int(leftText)
            rightNum = int(rightText)
        except:
            showError("SHOOT command requires numeric values")
        product = leftNum * rightNum
        variables[resultVar] = product
    elif command == "KICKOFF":
        # start an if-condition block
        if len(parts) < 2:
            showError("KICKOFF command requires a condition")
        conditionVar = parts[1]

        # Treat 0, "0", and "" as false; everything else as true
        value = variables.get(conditionVar, 0)
        text = str(value).strip()
        isTrue = (text != "" and text != "0")

        if not isTrue:
            # Condition is false: skip the THEN block.
            # Stop at HALFTIME (else) if it exists, otherwise at WHISTLE.
            searchLine = currentLine + 1
            while searchLine < len(programLines):
                searchText = programLines[searchLine].strip()
                if searchText == "":
                    searchLine += 1
                    continue
                searchParts = searchText.split(" ")
                searchCommand = searchParts[0]
                if searchCommand == "HALFTIME" or searchCommand == "WHISTLE":
                    break
                searchLine += 1

            # Jump directly to HALFTIME or WHISTLE;
            # the main loop will execute that line next.
            currentLine = searchLine
            continue
    elif command == "HALFTIME":
        # else block
        searchLine = currentLine + 1
        while searchLine < len(programLines):
            searchText = programLines[searchLine].strip()
            if searchText == "":
                searchLine += 1
                continue
            searchParts = searchText.split(" ")
            searchCommand = searchParts[0]
            if searchCommand == "WHISTLE":
                break
            searchLine += 1
        currentLine = searchLine
        continue
    elif command == "WHISTLE":
        # end a block
        if loopStartState is None:
            pass
        else:
            countValue = variables.get(loopCounterVar, 0)
            try:
                countNum = int(countValue)
            except:
                showError("Loop counter variable is not numeric")
            countNum -= 1
            if countNum > 0:
                variables[loopCounterVar] = countNum
                currentLine = loopStartState
                continue
            else:
                loopStartState = None
                loopCounterVar = None
    elif command == "DRILL":
        # repeat block
        if len(parts) < 2:
            showError("DRILL command requires a counter variable")
        countVar = parts[1]
        countValue = variables.get(countVar, 0)
        try:
            countNum = int(countValue)
        except:
            showError("DRILL command requires a numeric counter variable")

        if countNum <= 0:
            searchLine = currentLine + 1
            while searchLine < len(programLines):
                searchText = programLines[searchLine].strip()
                if searchText == "":
                    searchLine += 1
                    continue
                searchParts = searchText.split(" ")
                searchCommand = searchParts[0]
                if searchCommand == "WHISTLE":
                    break
                searchLine += 1
            currentLine = searchLine
            continue
        if countNum > 0:
            loopStartState = currentLine
            loopCounterVar = countVar
    elif command == "BACKHEEL":
        # reverse a string
        if len(parts) < 3:
            showError("BACKHEEL command requires a variable name and a value (source and destination)")
        sourceVar = parts[1]
        destVar = parts[2]
        value = variables.get(sourceVar, "")
        reversed_value = str(value)[::-1] #AI helped with this line as had no clue what to do here
        variables[destVar] = reversed_value
    elif command == "TACKLE":
        # even check
        if len(parts) < 3:
            showError("TACKLE command requires a variable name and a destination variable")
        numVar = parts[1]
        destVar = parts[2]
        numValue = variables.get(numVar, 0)
        try:
            num = int(numValue)
        except:
            showError("TACKLE command requires a numeric variable")
        isEven = (num % 2 == 0)
        variables[destVar] = 1 if isEven else 0
    elif command == "BICYCLEKICK":
        # palindrome check
        if len(parts) < 3:
            showError("BICYCLEKICK command requires a variable name and a destination variable")
        sourceVar = parts[1]
        destVar = parts[2]
        text = str(variables.get(sourceVar, ""))
        isPalindrome = (text == text[::-1]) #AI helped with this line as had no clue what to do here
        variables[destVar] = 1 if isPalindrome else 0
    elif command == "REPLAY":
        # read and print a file
        if len(parts) < 2:
            showError("REPLAY command requires a filename")
        fileVar = parts[1]
        filename = variables.get(fileVar, "")
        try:
            f = open(filename, "r")
            contents = f.read()
            f.close()
        except Exception as e:
            showError(f"REPLAY error opening file: {e}") # ai helped with this line lowkey too
        print(contents, end="") # ai suggested end="" to avoid adding extra newline after file contents
    else:
        showError(f"Unknown command: {command}")    

    currentLine += 1

print("")
