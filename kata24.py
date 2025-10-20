class VigenereCipher(object):
    def __init__(self, key, alphabet):
        self.key = key
        self.alphabet = alphabet

    def encode(self, text):
        final = self.key * len(text)
        final, result = list(final[0:len(text)]), ""
        if "'" not in text:
            for x in range(len(text)):
                if text[x] == " ":
                    final.insert(x, " ")
        print(text)
        print("".join(final[0:len(text)]))
        for x, y in zip(text, "".join(final[0:len(text)])):
            if x in self.alphabet:
                position = self.alphabet.find(x) + self.alphabet.find(y)
                if position > 25:
                    position = position - 26
                result += self.alphabet[position]
            else:
                result += x
        return result

    def decode(self, text):
        final = self.key * len(text)
        final, result = list(final[0:len(text)]), ""
        if "'" not in text:
            for x in range(len(text)):
                if text[x] == " ":
                    final.insert(x, " ")
        for x, y in zip(text, "".join(final[0:len(text)])):
            if x in self.alphabet:
                position = self.alphabet.find(x) - self.alphabet.find(y)
                if position < 0:
                    position = position + 26
                result += self.alphabet[position]
            else:
                result += x
        return result


test = VigenereCipher("password", 'abcdefghijklmnopqrstuvwxyz')
print(test.encode("it's a shift cipher!"))

