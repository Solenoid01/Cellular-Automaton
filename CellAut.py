import numpy as np
import math

ruleNum = 30 # Cellular Automaton ruleset number
length = 5 # number of iterations/ evolutions
width = (2*length)+1 # width of Cellular Automaton simulation

simSpace = np.zeros([length, width], dtype=bool) # simulation space
simSpace[0,int((width-1)/2)] = True # Defining the starting state (central 1, else 0)
rules = np.zeros(8, dtype=bool) # array of rules to be defined

# finding the ruleset

def setrules(tempRuleNum: int):
    RuleSet = np.zeros(8, dtype=bool)
    if tempRuleNum >= 256: # checks for 8-bit range
        return
    else: # finds 8-bit binary equivalent of tempRuleNum
        for i in range(7, -1, -1):
            if tempRuleNum >= 2**i:
                RuleSet[i] = bool(math.floor(tempRuleNum/(2**i)))
                tempRuleNum = tempRuleNum%(2**i)
        RuleSet = RuleSet[::-1]
        return(RuleSet)

def evolve(gen: int): # function to evolve the simulation to the next step (denoted by 'gen')

    tempCell = np.zeros(3, dtype=bool)

    for j in range(1,width-1):
        tempCell = simSpace[gen, j-1:j+2]

        if tempCell[0] == False and tempCell[1] == False and tempCell[2] == False:
            simSpace[gen+1, j] = rules[7]
        elif tempCell[0] == False and tempCell[1] == False and tempCell[2] == True:    
            simSpace[gen+1, j] = rules[6]
        elif tempCell[0] == False and tempCell[1] == True and tempCell[2] == False:    
            simSpace[gen+1, j] = rules[5]
        elif tempCell[0] == False and tempCell[1] == True and tempCell[2] == True:    
            simSpace[gen+1, j] = rules[4]
        elif tempCell[0] == True and tempCell[1] == False and tempCell[2] == False:    
            simSpace[gen+1, j] = rules[3]
        elif tempCell[0] == True and tempCell[1] == False and tempCell[2] == True:    
            simSpace[gen+1, j] = rules[2]
        elif tempCell[0] == True and tempCell[1] == True and tempCell[2] == False:    
            simSpace[gen+1, j] = rules[1]
        elif tempCell[0] == True and tempCell[1] == True and tempCell[2] == True:    
            simSpace[gen+1, j] = rules[0]

    return

rules = setrules(ruleNum)
#print(rules)
for i in range(0,length-1):
    evolve(i)

print(simSpace)
