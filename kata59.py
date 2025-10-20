st = "This is an example string"
n = 5
st = st.replace(" ", "")
res = ""
count = 0
for ch in st:
    count += 1
    res += ch
    if count == n:
        res += "\n"
        count = 0
print(res)