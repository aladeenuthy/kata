from functools import reduce


def same_structure_as(original, other):
        message = str(original)
        message2 = str(other)
        print(message)
        print(message2)
        res = True
        for ch, char in zip(message, message2):
            if ch != "[" and ch != "]":
                message = message.replace(ch, " ")
            if char != "[" and char != "]":
                message2 = message2.replace(char, " ")
        else:
            print(message)
            print(message2)
            for x, y in zip(message, message2):
                if x != y:
                    res = False
            else:
                return res


print(same_structure_as([1,'[',']'], ['[',']',1]))
