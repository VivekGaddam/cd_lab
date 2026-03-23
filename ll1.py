grammar = {
    "E":[["T","E'"]],
    "E'":[["+","T","E'"],["ε"]],
    "T":[["F","T'"]],
    "T'":[["*","F","T'"],["ε"]],
    "F":[["(","E",")"],["id"]]
}
non_terminals = list(grammar.keys())
terminals = ["id","+","*","(",")","$"]
FIRST, FOLLOW, table = {}, {}, {}

def first(sym):
    if sym not in grammar: return {sym}
    if sym in FIRST: return FIRST[sym]
    FIRST[sym] = set()
    for prod in grammar[sym]:
        if prod[0]=="ε": FIRST[sym].add("ε")
        else:
            for s in prod:
                f = first(s)
                FIRST[sym].update(f-{"ε"})
                if "ε" not in f: break
            else: FIRST[sym].add("ε")
    return FIRST[sym]

for nt in non_terminals: first(nt)

for nt in non_terminals: FOLLOW[nt]=set()
FOLLOW["E"].add("$")
changed=True
while changed:
    changed=False
    for A in grammar:
        for prod in grammar[A]:
            for i,B in enumerate(prod):
                if B in non_terminals:
                    beta=prod[i+1:]
                    before=len(FOLLOW[B])
                    fb=set()
                    for s in beta:
                        fb.update(first(s)-{"ε"})
                        if "ε" not in first(s): break
                    else: fb.add("ε")
                    FOLLOW[B].update(fb-{"ε"})
                    if "ε" in fb or not beta: FOLLOW[B].update(FOLLOW[A])
                    if len(FOLLOW[B])>before: changed=True

for nt in non_terminals: table[nt]={}
for A in grammar:
    for prod in grammar[A]:
        f=set()
        if prod[0]=="ε": f.add("ε")
        else:
            for s in prod:
                f.update(first(s)-{"ε"})
                if "ε" not in first(s): break
            else: f.add("ε")
        for t in f-{"ε"}: table[A][t]=prod
        if "ε" in f:
            for t in FOLLOW[A]: table[A][t]=prod

print("\nLL(1) Parsing Table:")
print("    ", end="")
for t in terminals: print(f"{t:8}", end="")
print()
for nt in non_terminals:
    print(f"{nt:4}", end="")
    for t in terminals:
        if t in table[nt]:
            prod = " ".join(table[nt][t])
            print(f"{prod:8}", end="")
        else:
            print(f"{'-':8}", end="")
    print()

def tokenize(s):
    tokens = []
    i = 0
    while i < len(s):
        if s[i].isalpha():
            while i < len(s) and s[i].isalpha(): i += 1
            tokens.append("id")
        elif s[i] in "+*()":
            tokens.append(s[i])
            i += 1
        else: i += 1
    return tokens

def parse(s):
    tokens = tokenize(s) + ["$"]
    stack = ["E"]
    idx = 0
    
    print("\nParsing Steps:")
    print("{:<35}{:<35}{:<35}".format("Stack", "Input", "Action"))
    
    while stack:
        top = stack.pop()
        cur = tokens[idx]
        
        stack_str = " ".join(stack) if stack else " "
        input_str = " ".join(tokens[idx:])
        
        if top == cur == "$":
            print("{:<35}{:<35}{:<35}".format(stack_str, input_str, "Accept"))
            return True
        elif top in terminals:
            if top == cur:
                print("{:<35}{:<35}{:<35}".format(stack_str, input_str, "Match "+cur))
                idx += 1
            else:
                print("{:<35}{:<35}{:<35}".format(stack_str, input_str, "Error"))
                return False
        elif top in non_terminals and cur in table[top]:
            prod = table[top][cur]
            action = top + " → " + " ".join(prod)
            print("{:<35}{:<35}{:<35}".format(stack_str, input_str, action))
            if prod != ["ε"]:
                for sym in reversed(prod):
                    stack.append(sym)
        else:
            print("{:<35}{:<35}{:<35}".format(stack_str, input_str, "Error"))
            return False
    return False

inp = input("\nEnter expression: ")
print("Result:", "Valid" if parse(inp) else "Invalid")