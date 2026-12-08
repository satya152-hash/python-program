 
def english_to_binary(text):
    binary = ' '.join(format(byte, '08b') for byte in text.encode('utf-8'))
    return binary


def binary_to_english(binary):
    try:
        binary = binary.replace(" ", "")
        if len(binary) % 8 != 0 or any(bit not in "01" for bit in binary):
            return "Invalid binary input"

        bytes_data = bytes(
            int(binary[i:i+8], 2)
            for i in range(0, len(binary), 8)
        )
        return bytes_data.decode('utf-8')

    except UnicodeDecodeError:
        return "Invalid binary input"


print("1. English to Binary")
print("2. Binary to English")

choice = input("Enter your choice: ")

if choice == "1":
    text = input("Enter English text: ")
    print("Binary:", english_to_binary(text))

elif choice == "2":
    binary = input("Enter Binary: ")
    print("English:", binary_to_english(binary))

else:
    print("Invalid choice")
