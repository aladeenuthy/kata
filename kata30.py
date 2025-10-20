
def make_readable(seconds):
    final = ["00", "00", "00"]

    def hours(sec):
        hour, rem = sec // 3600, sec % 3600
        if len(str(hour)) == 1:
            final[0] = "0" + str(hour)
        else:
            final[0] = str(hour)
        if rem != 0:
            return minutes(rem)
        else:
            return ':'.join(final)

    def minutes(sec):
        minute, rem = sec // 60, sec % 60
        if len(str(minute)) == 1:
            final[1] = "0" + str(minute)
        else:
            final[1] = str(minute)
        if rem != 0:
            return second(rem)
        else:
            return ":".join(final)

    def second(sec):
        if len(str(sec)) == 1:
            final[2] = "0" + str(sec)
            return ":".join(final)
        else:
            final[2] = str(sec)
            return ":".join(final)

    if 0 <= seconds < 60:
        return second(seconds)
    elif 60 <= seconds < 3600:
        return minutes(seconds)
    elif seconds >= 3600:
        return hours(seconds)

print(make_readable(60))
print(make_readable(50))