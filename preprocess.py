import re
import pandas as pd
def process(data):
    msg = re.split(r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s[APMapm]{2}\s-\s', data)
    dates = re.findall(r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s[APMapm]{2}', data)
    msg = msg[1:]
    df = pd.DataFrame({'user-msg': msg, 'msg-date': dates})
    df['msg-date'] = df['msg-date'].str.replace('\u202f', ' ')
    df['msg-date'] = pd.to_datetime(df['msg-date'], format='%m/%d/%y, %I:%M %p')

    # df['msg-date'] = pd.to_datetime(df['msg-date'], format='%d/%m/%Y,%H:%M -')
    names = []
    messages = []
    for i in df['user-msg']:
        if ':' in i:
            name, msg = i.split(':', 1)
            names.append(name)
            messages.append(msg.strip())
        else:
            names.append('group-notification')
            messages.append(i)
    df['users'] = names
    df['users'] = df['users'].str.strip()
    df['message'] = messages
    df.drop(columns='user-msg', inplace=True)
    df['year'] = df['msg-date'].dt.year
    df['month'] = df['msg-date'].dt.month_name()
    df['month_num']=df['msg-date'].dt.month
    df['day'] = df['msg-date'].dt.day
    df['only_date'] = df['msg-date'].dt.date
    df['days_name'] = df['msg-date'].dt.day_name()
    df['hour'] = df['msg-date'].dt.hour
    df['minute'] = df['msg-date'].dt.minute
    return df

