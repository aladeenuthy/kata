def rot13(message):
    alphabets = "abcdefghijklmnopqrstvuwxyz"
    res = ""
    for ch in message:
        convert = 0
        if ch.lower() in alphabets:
            if ch.isupper():
                convert = ord(ch) + 13
                if convert > 90:
                    convert = (convert - 90) + 64
                    res += chr(convert)
                else:
                    res += chr(convert)
            else:
                convert = ord(ch) + 13
                if convert > 122:
                    convert = (convert - 122) + 96
                    res += chr(convert)
                else:
                    res += chr(convert)
        else:
            res += ch
    else:
        return res


print(rot13("Test!"))
