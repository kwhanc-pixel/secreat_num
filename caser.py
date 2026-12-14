##word = "PYTHON"
##key = 3
##result = ""
##
##for char in word:
##    num = ord(char) - ord('A') # 'Z'값은 90으로 65를 빼봤자 25이다.
##    shifted = (num + key) % 26 # 26의 나머지를 하는 이유는 26을 넘지 않기때문 알파뱃은 0부터25로 26개이다.
##    result += chr(shifted + ord('A'))
##
##print(result)    


##word = "WYTHON"
##key = 3
##result = ""
##
##for char in word:
##    result += chr(ord(char) + key)
##
##print(result)
##
##print(ord('W'))


##word = "PYTHON"
##key = 3
##result = ""
##
##for char in word:
##    num = ord(char) - ord('A') # 'Z'값은 90으로 65를 빼봤자 25이다. char문자가 A는 0, B는 1, C는 2...Z는 25이다. 26개
##    shifted = (num + key) % 26 # 알파벳은 26개야 26의 나머지를 하는 이유는 26을 넘지 않기때문 알파뱃은 0부터25로 26개이다.
##    result += chr(shifted + ord('A'))
##
##print(result)  



def caesar(word, key):
    result = ""
    for char in word:
        num = ord(char) - ord('A')
        shifted = (num+key) % 26
        result += chr(shifted + ord('A'))
    return result

word = input("문자열을 입력하세요: ").upper()
key = int(input("밀 칸 수를 입력하세요: "))

print(f"암호화: {caesar(word, key)}")

