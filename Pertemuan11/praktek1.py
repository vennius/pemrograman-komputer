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
            return i[1][len(number) - 1]
words = ""

for i in buttons:
    words = f"{words}{get_letter(i)}"

print(words)
