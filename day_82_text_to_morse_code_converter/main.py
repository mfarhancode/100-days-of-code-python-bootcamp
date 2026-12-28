
# make a dictionary {letter:morse code}

MORSE_CODE_DICT = {
    # Letters
    'A': '.-',     'B': '-...',   'C': '-.-.',   'D': '-..',
    'E': '.',      'F': '..-.',   'G': '--.',    'H': '....',
    'I': '..',     'J': '.---',   'K': '-.-',    'L': '.-..',
    'M': '--',     'N': '-.',     'O': '---',    'P': '.--.',
    'Q': '--.-',   'R': '.-.',    'S': '...',    'T': '-',
    'U': '..-',    'V': '...-',   'W': '.--',    'X': '-..-',
    'Y': '-.--',   'Z': '--..',
    
    # Numbers
    '0': '-----',  '1': '.----',  '2': '..---',  '3': '...--',
    '4': '....-',  '5': '.....',  '6': '-....',  '7': '--...',
    '8': '---..',  '9': '----.',
    
    # Punctuation & Symbols
    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
    '!': '-.-.--', '/': '-..-.',  '(': '-.--.',  ')': '-.--.-',
    '&': '.-...',  ':': '---...', ';': '-.-.-.', '=': '-...-',
    '+': '.-.-.',  '-': '-....-', '_': '..--.-', '"': '.-..-.',
    '$': '...-..-','@': '.--.-.', ' ': '/'
}

REVERSE_MORSE_DICT = {value: key for key, value in MORSE_CODE_DICT.items()}

# define decode or encode functions

def encode(text):
    try:
        result = [MORSE_CODE_DICT[t] for t in text.upper()]
        return " ".join(result)
    except KeyError:
        print("Your message has letters which does not have any morse code.")  

def decode(text):
    try:
        result = [REVERSE_MORSE_DICT[t] for t in text.split()]
        return "".join(result)
    except KeyError:
        print("Your morse code has any mistake in it, please write again.")        

# print(encode('farhan i.'))
# print(decode("..-. .- .-. .... .- -. / .. .-.-.-"))


# while loop: ask, decode, encode or stop

while True:
    print(""" WELCOME, ENJOY THE MORSE TRANSLATOR. 
    1. Encoder
    2. Decoder
    3. Stop
    """)
    query = input("Type 1, 2, or 3: ")
    if query == "1":
        message = input("Type your message: ")
        print(encode(message))
    if query == "2":
        code = input("Type your morse code: ")
        print(decode(code))
    if query == "3":
        print("See you again!!")
        break


