import xml.etree.ElementTree as ET

class Node:
    def __init__(self, value, children=None):
        self.value = value
        self.children = children or []

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def eat(self, token_type):
        token = self.peek()
        if token and token['type'] == token_type:
            self.pos += 1
            return token
        else:
            raise ValueError(f"Expected {token_type}, got {token}")

    def factor(self):
        token = self.peek()
        if token['type'] == 'IDENT':
            self.eat('IDENT')
            return Node(token['value'])
        elif token['type'] == 'LPAREN':
            self.eat('LPAREN')
            node = self.expr()
            self.eat('RPAREN')
            return node

    def term(self):
        node = self.factor()
        while self.peek() and self.peek()['type'] == 'MULTIPLY':
            self.eat('MULTIPLY')
            node = Node('*', [node, self.factor()])
        return node

    def expr(self):
        node = self.term()
        while self.peek() and self.peek()['type'] == 'PLUS':
            self.eat('PLUS')
            node = Node('+', [node, self.term()])
        return node

def parse_xml(filename):
    tree = ET.parse(filename)
    root = tree.getroot()
    tokens = []
    for t in root.findall('token'):
        tokens.append({'type': t.get('type'), 'value': t.text})
    return tokens

def print_tree(node, prefix=""):
    print(prefix + str(node.value))
    for child in node.children:
        print_tree(child, prefix + "  ")

if __name__ == "__main__":
    tokens = parse_xml('tokens.xml')
    parser = Parser(tokens)
    tree = parser.expr()
    print("Parse Tree:")
    print_tree(tree)