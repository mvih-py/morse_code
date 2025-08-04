MORSE_CODE_DICT = { 'A':'.-', 'B':'-...',
                    'C':'-.-.', 'D':'-..', 'E':'.',
                    'F':'..-.', 'G':'--.', 'H':'....',
                    'I':'..', 'J':'.---', 'K':'-.-',
                    'L':'.-..', 'M':'--', 'N':'-.',
                    'O':'---', 'P':'.--.', 'Q':'--.-',
                    'R':'.-.', 'S':'...', 'T':'-',
                    'U':'..-', 'V':'...-', 'W':'.--',
                    'X':'-..-', 'Y':'-.--', 'Z':'--..',
                    ' ': '/',
                    '1':'.----', '2':'..---', '3':'...--',
                    '4':'....-', '5':'.....', '6':'-....',
                    '7':'--...', '8':'---..', '9':'----.',
                    '0':'-----', ',':'--..--', '.':'.-.-.-',
                    '?':'..--..', '/':'-..-.', '-':'-....-',
                    '(':'-.--.', ')':'-.--.-'
}

def text_to_morse(text):
    encrypted_message = ''
    try:
        text = text.upper().strip()
        for l in text:
            encrypted_message += f'{MORSE_CODE_DICT[l]} '
    except:
        return 'Invalid Input'
    else:
        return encrypted_message


def morse_to_text(text):
    message = ''
    try:
        text = text.split()
        for l in text:
            for k,v in MORSE_CODE_DICT.items():
                if v == l:
                    message+=k
    except:
        return 'Invalid Input'
    else:
        return message


def main():
    print('-'*15)
    print('MORSE CODE')


    while True:
        print('-' * 15)
        print('[1] Text to Morse')
        print('[2] Morse to Text')
        print('[3] Exit')
        print('-'*15)

        choice = input('Choose an option: ').strip()
        if choice not in ['1', '2', '3']:
            print('Invalid option! Choose a valid option please!')
            continue
        elif choice == '1':
            text = input('Type your text: ').strip()
            print(f'Your text in morse code is: {text_to_morse(text)}')
        elif choice == '2':
            text = input('Type your Morse text: ').strip()
            print(f'Your translated text is: {morse_to_text(text)}')
        else:
            break

if __name__ == '__main__':
    main()