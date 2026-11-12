class Reverse:
    def __init__(self, stringValue):
        self.stringValue = stringValue

    def reverseString(self):
        return self.stringValue[::-1]


text = input()
obj = Reverse(text)
print(obj.reverseString())