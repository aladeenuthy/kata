states = {
    'AZ': 'Arizona',
    'CA': 'California',
    'ID': 'Idaho',
    'IN': 'Indiana',
    'MA': 'Massachusetts',
    'OK': 'Oklahoma',
    'PA': 'Pennsylvania',
    'VA': 'Virginia'
}
str = """John Daggett, 341 King Road, Plymouth MA
Alice Ford, 22 East Broadway, Richmond VA
Sal Carpenter, 73 6th Street, Boston MA"""
res = ""
for x in states:
    if x in str:
        lis = [el for el in str.split("\n") if x in el]
        lis.sort()
        res += f" {states.get(x)}\r\n"
        for friends in lis:
            res += f"..... {friends[0:-2]}{states.get(x)}\r\n"
res = res.strip(" ")
res = res.replace(",", "")
res = res.rstrip("\r\n")
print(res)