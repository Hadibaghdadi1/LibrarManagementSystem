import csv


def read_csv_file(filename):

    try:
        with open(filename, 'r') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return ""
    except Exception as e:
        print(f"Error reading file: {e}")
        return ""


def save_to_csv(filename, content):
    try:
        with open(filename, 'w') as file:
            file.write(content)
        return True
    except Exception as e:
        print(f"Error saving file: {e}")
        return False


def caesar_decrypt(text, shift):
    decrypted = ""
    shift_alpha = "abcdefghijklmnopqrstuvwxyz "

    i = 0
    while i < len(text):
        char = text[i]
        if char in ['!', ',']:
            decrypted += char
        elif char.lower() in shift_alpha:
            position = shift_alpha.find(char.lower())
            new_position = (position - shift) % len(shift_alpha)
            new_char = shift_alpha[new_position]
            if char.isupper():
                decrypted += new_char.upper()
            else:
                decrypted += new_char
        else:
            decrypted += char
        i += 1

    return decrypted


def main():
    correct_shift_value = 11

    input_file = "message.csv"
    encrypted_message = read_csv_file(input_file)

    if not encrypted_message:
        print("No message to decrypt.")
        return

    print("\n" + "=" * 50)
    print("ENCRYPTED MESSAGE")
    print("=" * 50)
    print(encrypted_message)
    print("-" * 50)

    shift = None
    while shift is None:
        try:
            shift_input = input("Enter shift value: ")
            shift = int(shift_input)
            if shift != correct_shift_value:
                print(f"The shift value is {correct_shift_value}.")
                shift = None  # Allow retry
        except ValueError:
            print("Please enter a valid number.")

    decrypted_message = caesar_decrypt(encrypted_message, shift)

    print("\n" + "=" * 50)
    print("DECRYPTION RESULT")
    print("=" * 50)
    print(decrypted_message)

    output_file = "decrypted_file.csv"
    if save_to_csv(output_file, decrypted_message):
        print(f"\nDecrypted message saved to {output_file}")
    else:
        print("\nFailed to save decrypted message to file.")


if __name__ == "__main__":
    main()