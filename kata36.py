song = "WUBAWUBBWUBCWUB"
song = song.replace("WUB", " ")
song = song.split(" ")
print(song)
res = [x for x in song if x != " " and x != ""]
print(" ".join(res))
