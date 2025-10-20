def solution(string, markers):
    string = string.splitlines(True)
    res = []
    for element in string:
        for marker in markers:
            if marker in element:
                if "\n" in element:
                    if element[element.find(marker) - 1] == " ":
                        element = element.replace(element[element.find(marker)-1:element.find("\n")], '')
                    else:
                        element = element.replace(element[element.find(marker):element.find("\n")], '')
                else:
                    if element[element.find(marker) - 1] == " ":
                        element = element.replace(element[element.find(marker) - 1:], '')
                    else:
                        element = element.replace(element[element.find(marker):], '')
        else:
            res.append(element)
            print(res)
    return "".join(res)




print(solution(string="apples, pears # and bananas\ngrapes\nbananas !apples", markers=["#", "!"]))