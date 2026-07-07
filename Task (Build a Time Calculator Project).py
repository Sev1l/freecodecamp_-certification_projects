##Build a Time Calculator Project

'''

def add_time(start, duration, day=None):
    dictionary = ['Monday','Tuesday','Wednesday', 'Thursday','Friday','Saturday','Sunday']
    
    new_time = ''
    am_or_pm = ''
    hour_start = ''
    hour_duration = ''
    minute_start = ''
    minute_duration = ''
    j = 0
    for i in range(len(start)):
        if start[i] != ':':
            hour_start += start[i]
        else:
            j = i
            break
    minute_start = start[j+1:j+3]
    am_or_pm = start[j+4:]
    j = 0
    for i in range(len(duration)):
        if duration[i] != ':':
            hour_duration += duration[i]
        else:
            j = i
            break
    m = 0
    minute_duration = duration[j+1:j+3]
    if minute_duration == "0" and hour_duration == '00':
        return start
    minute = int(minute_duration) + int(minute_start)
    hour = int(hour_start) + int(hour_duration)
    extra_hour = minute // 60
    minute %= 60
    hour += extra_hour
    m = hour // 12
    hour = hour % 12
    if hour == 0:
        hour = 12
    if am_or_pm == 'AM' and m % 2 == 1:
        new_am_or_pm = "PM"
    elif am_or_pm == "PM" and m % 2 == 1:
        new_am_or_pm = "AM"
    else:
        new_am_or_pm = am_or_pm

    n = 0
    new_hour = 11 - int(hour_start)
    new_minute = 60 - int(minute_start)
    new_minute += new_hour * 60

    new_minute_duration = int(minute_duration) + int(hour_duration)*60
    
    if am_or_pm == "PM" and new_minute_duration >= new_minute:
        new_minute_duration -= new_minute
        n += 1
    
    elif am_or_pm == "AM" and new_minute_duration-720 >= new_minute:
        new_minute_duration = new_minute_duration- new_minute - 720
        n += 1


    if new_minute_duration >= 60*24:
        n = n + (new_minute_duration // (60*24))
    
    hour = str(hour)
    minute = str(minute)
    
    if len(minute) == 1:
        minute = "0" + minute
    
    if n  == 0:
        if day is None:
            new_time = hour + ":" + minute + " " + new_am_or_pm
        else:
            day = day.capitalize()
            new_time = hour + ":" + minute + " " + new_am_or_pm + ', ' + day
    elif n == 1:
        if day is None:
            new_time = hour + ":" + minute + " " + new_am_or_pm + ' ' + '(next day)'
        else:
            day = day.capitalize()
            for k in range(len(dictionary)):
                if dictionary[k] == day:
                    new_time = hour + ":" + minute + " " + new_am_or_pm + ', ' + dictionary[(k+1)%7] + ' ' + '(next day)'
    else:
        if day is None:
            new_time = hour + ":" + minute + " " + new_am_or_pm + ' ' + f'({n} days later)'
        else:
            day = day.capitalize()
            for k in range(len(dictionary)):
                if dictionary[k] == day:
                    new_time = hour + ":" + minute + " " + new_am_or_pm + ', ' + dictionary[(k+n)%7] + ' ' + f'({n} days later)' 
                
    return new_time


print(add_time('6:30 PM', '205:12'))


'''




