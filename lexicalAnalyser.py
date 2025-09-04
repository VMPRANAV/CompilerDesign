import re

# Maximum identifier length
MAX_ID_LEN = 31

# Define token patterns
token_specification = [
    ("NUMBER",   r"\d+(\.\d+)?"),          # Integer or decimal number
    ("ID",       r"[A-Za-z_]\w*"),         # Identifiers
    ("OP",       r"[+\-*/=]"),             # Arithmetic operators
    ("SYMBOL",   r"[();{}]"),              # Symbols
    ("SKIP",     r"[ \t\n]+"),             # Skip spaces, tabs, newlines
    ("MISMATCH", r"."),                    # Any other character (error)
]

# Build the master regex
token_regex = "|".join(f"(?P<{name}>{pattern})" for name, pattern in token_specification)


def remove_comments(code: str) -> str:
    """Remove // and /* */ comments from the input code"""
    # Remove multi-line comments
    code = re.sub(r"/\*.*?\*/", "", code, flags=re.S)
    # Remove single-line comments
    code = re.sub(r"//.*", "", code)
    return code


def lexical_analyzer(code: str):
    """Lexical analyzer implementation"""
    code = remove_comments(code)

    for match in re.finditer(token_regex, code):
        kind = match.lastgroup
        value = match.group()

        if kind == "ID":
            if len(value) > MAX_ID_LEN:
                value = value[:MAX_ID_LEN]  # Truncate identifier
            print(f"Identifier: {value}")

        elif kind == "NUMBER":
            print(f"Number: {value}")

        elif kind == "OP":
            print(f"Operator: {value}")

        elif kind == "SYMBOL":
            print(f"Symbol: {value}")

        elif kind == "SKIP":
            continue  # Ignore whitespace

        elif kind == "MISMATCH":
            print(f"Unexpected: {value}")


# ---------------- Simulation ----------------
if __name__ == "__main__":
    sample_code = """
    // Single-line comment
    int   main   ( )  {   
       int   value123   =  100 ; 
       /* multi-line
          comment */
       result = value123 + 20 ;
    }
    """

    print("Lexical Analysis Output:\n")
    lexical_analyzer(sample_code)
