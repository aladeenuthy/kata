def format_duration(seconds):
    def sec(s):
        if s == 0:
            return "now"
        elif s == 1:
            return f'{s} second'
        else:
            return f'{s} seconds'

    def minutes(m):
        minute, sec_m = m // 60, m % 60
        if sec_m > 0:
            if minute > 1:
                return f'{minute} minutes and {sec(sec_m)}'
            elif minute == 1:
                return f'{minute} minute and {sec(sec_m)}'
            else:
                return f'and {sec(sec_m)}'
        else:
            if minute > 1:
                return f'{minute} minutes'
            elif minute == 1:
                return f'{minute} minute'
            else:
                return f'{minute} minute'

    def hours(h):
        hour, minute = h // 3600, h % 3600
        if 0 < minute < 60:
            if hour > 1:
                return f'{hour} hours {minutes(minute)}'
            elif hour == 0:
                return f'{minutes(minute)}'
            else:
                return f"{hour} hour {minutes(minute)}"
        elif 60 <= minute < 3600:
            if hour > 1:
                return f'{hour} hours, {minutes(minute)}'
            elif hour == 0:
                return f"{minutes(minute)}"
            elif hour == 1:
                return f"{hour} hour, {minutes(minute)}"
        else:
            if hour > 1:
                return f'{hour} hours'
            elif hour == 1:
                return f"{hour} hour"

    def days(d):
        day, hour = d // 86400, d % 86400
        if day == 86400:
            return f'{1} day'
        if 0 < hour < 60:
            if day == 1:
                return f"{day} day and {sec(hour)}"
            elif day == 0:
                return f"{hours(hour)}"
            else:
                return f'{day} days and {sec(hour)}'
        elif hour == 0:
            if day == 1:
                return f"{day} day"
            else:
                return f"{day} days"
        else:
            if day == 1:
                return f"{day} day, {hours(hour)}"
            elif day == 0:
                return f"{hours(hour)}"

            else:
                return f"{day} days, {hours(hour)}"

    def years(y):
        year, day = y // 31536000, y % 31536000
        if year == 31536000:
            return f"{year} year"
        if 0 < day < 60:
            if year == 1:
                return f"{year} year and {sec(day)}"
            else:
                return f"{year} years and {sec(day)}"
        elif day == 0:
            if year == 1:
                return f"{year} year"
            else:
                return f"{year} years"
        else:
            if year == 1:
                return f"{year} year, {days(day)}"
            else:
                return f"{year} years, {days(day)}"

    if 0 <= seconds < 60:
        return sec(seconds)
    elif 60 <= seconds < 3600:
        return minutes(seconds)
    elif 3600 <= seconds < 86400:
        return hours(seconds)
    elif 86400 <= seconds < 31536000:
        return days(seconds)
    else:
        return years(seconds)


print(format_duration(86400 + 3662))