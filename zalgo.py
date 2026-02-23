import sys
import random
import io

sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8', errors='replace')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

above_chars = [chr(cp) for cp in range(0x0300, 0x0370) if cp not in {0x0323, 0x0324, 0x0325, 0x0326, 0x0327, 0x0328, 0x0329, 0x032A, 0x032B, 0x032C, 0x032D, 0x032E, 0x032F}]

below_chars = [chr(cp) for cp in [0x0323, 0x0324, 0x0325, 0x0326, 0x0327, 0x0328, 0x0329, 0x032A, 0x032B, 0x032C, 0x032D, 0x032E, 0x032F]]

def add_combining(text, n_above=50, n_below=50):

    result = []
    for ch in text:
        result.append(ch) 
        marks = random.choices(above_chars, k=n_above) + random.choices(below_chars, k=n_below)
        random.shuffle(marks)
        result.extend(marks)
    return ''.join(result)

def main():
    if len(sys.argv) > 1:
        input_text = ' '.join(sys.argv[1:])
    else:
        input_text = sys.stdin.read()

    output_text = add_combining(input_text)
    print(output_text, end='')

if __name__ == '__main__':
    main()