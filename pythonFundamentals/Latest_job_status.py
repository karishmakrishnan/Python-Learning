# Q01. Latest status per job
# Difficulty: Medium  |  Python 3
# Given events=[(101,"queued","09:00"),(101,"running","09:05"),(102,"failed","09:02"),(101,"done","09:10")],
#  return a dictionary mapping each job ID to its latest status. Times are same-day HH:MM. Expected: {101:"done",102:"failed"}.
import datetime as d


def str_to_time(s):

    new_time = d.datetime.strptime(s, '%H:%M')

    return new_time

events=[(101,"queued","09:00"),(101,"running","09:05"),(102,"failed","09:02"),(101,"done","09:10")]

id_status = {}
# print(events[0][0])
for  event in events:
    # print(event)
    # print(index)
    # print(event[1])
    if event[0] not in id_status:
        id_status[event[0]] = event
        # print(id_status)
    else:
        # print("Value:", repr(id_status[event[0]][2]))
        # print("Type:", type(id_status[event[0]][2]))
        # converted_time = id_status[event[0]][2]
        # print(converted_time)
        converted_time = d.datetime.strptime(id_status[event[0]][2], "%H:%M")
        # print(converted_time)
        # print(id_status[event[0]][2])
        # print(event[2])
        # previous_time = d.datetime.strptime((id_status[event[0]][2]), "%H:%M")
        # print("previous time: ", previous_time)
        current_time = str_to_time(event[2])
        # print("Current time: ", current_time)
        if current_time > converted_time:
            id_status[event[0]] = event
    # else:
    #     # print(id_status[event[0]][2])
    #     previous_time = str_to_time(id_status[event[0]][2])
    #     current_time = str_to_time(event[2])
    #     if current_time > previous_time:
    #         id_status[event[0]] = event[index][1]
    #     else:
    #         print(id_status[event[0][1]])
    #         id_status[event[0]] = id_status[event[0][1]]
print(id_status)

for latest_event in id_status:
    # print(latest_event)
    id_status[latest_event] = id_status[latest_event][1]
print(id_status)


