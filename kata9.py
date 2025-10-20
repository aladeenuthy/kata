lis = ["a",0,0,"b",None,"c","d",0,1,False,0,1,0,3,[],0,1,9,0,0,{},0,0,9]
newarr = []
zeroarr = []
for item in lis:
    if item != 0 or type(item) == bool:
        newarr.append(item)
    else:
        zeroarr.append(item)

newarr.extend(zeroarr)
print(newarr)
