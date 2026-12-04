numpad = [
        ["0", " "],
        ["2", "abc"],
        ["3", "def"],
        ["4", "ghi"],
        ["5", "jkl"],
        ["6", "mno"],
        ["7", "pqrs"],
        ["8", "tuv"],
        ["9", "wxyz"]
]

buttons = input("Tekan Tombol: ").split(" ")

def get_letter(number):
    for i in numpad:
        if i[0] == number[0]:
            number_len = len(number)
            return i[1][number_len - 1]
words = []

for i in buttons:
    words.append(get_letter(i))

print("".join(words))
