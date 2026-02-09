import pandas as pd
import numpy as np
from wordcloud import WordCloud
import emoji
from collections import Counter
from urlextract import URLExtract
extractor=URLExtract()
def fetch_stats(selected_user,df):
    if selected_user!='Overall':
        df = df[df['users'] == selected_user]
    num_messages = df.shape[0]
    words = []
    for i in df['message']:
        words.extend(i.split())
    total_words = len(words)
    no_of_media_msg=df[df['message'] == '<Media omitted>'].shape[0]
    link = []
    for i in df['message']:
        link.extend(extractor.find_urls(i))
    link_no=len(link)

    return  num_messages,total_words,no_of_media_msg,link_no
def fetch_most_busy(df):
    x = df['users'].value_counts().head()
    df=round((df['users'].value_counts()/df.shape[0])*100,2).reset_index().rename(columns={'index':'name','users':'percent'})
    return x,df
def wordcloud(selected_user,df):
    with open('stop_hinglish.txt','r',encoding='utf-8') as f:
         stopwords = f.read().splitlines()
    if selected_user != 'Overall':
      df = df[df['users'] == selected_user]
    temp = df[df['users'] != 'group-notification']
    temp = temp[temp['message'] != '<Media omitted>']
    def remove_stopwords(text):
        y=[]
        for word in text.lower().split():
            if word not in stopwords:
                y.append(word)
        return " ".join(y)


    wc=WordCloud(width=500,height=500,background_color='white',min_font_size=10)
    temp['message']=temp['message'].apply(remove_stopwords)
    df_wc=wc.generate(temp['message'].str.cat(sep=" "))
    return df_wc


def most_common_words(selected_user,df):
    with open('stop_hinglish.txt','r',encoding='utf-8') as f:
         stopwords = f.read().splitlines()
    if selected_user != 'Overall':
      df = df[df['users'] == selected_user]
    temp = df[df['users'] != 'group-notification']
    temp = temp[temp['message'] != '<Media omitted>']
    w=[]
    for i in temp['message']:
        for word in i.lower().split():
            if word not in stopwords:
                w.append(word)
    most_common_df=pd.DataFrame(Counter(w).most_common(20)).rename(columns={0: 'msg', 1: 'count'})
    return most_common_df
def emoji_analysis(selected_user,df):
    if selected_user != 'Overall':
      df = df[df['users'] == selected_user]
    emojis = []
    for msg in df['message']:
        emojis.extend([c for c in msg if c in emoji.EMOJI_DATA])
    emoji_df=pd.DataFrame(Counter(emojis).most_common(20)).rename(columns={0: 'emoji', 1: 'count'})
    return emoji_df
def monthly_timeline(selected_user,df):
    if selected_user != 'Overall':
      df = df[df['users'] == selected_user]
    timeline = df.groupby(['year', 'month_num', 'month']).count()['message'].reset_index()
    time = []
    for i in range(timeline.shape[0]):
        time.append(str(timeline['month'][i]) + "-" + str(timeline['year'][i]))
    timeline['time'] = time
    return timeline
def daily_timeline(selected_user,df):
    if selected_user != 'Overall':
      df = df[df['users'] == selected_user]
    daily = df.groupby(['only_date']).count()['message'].reset_index()
    return daily
def days_timeline(selected_user,df):
    if selected_user != 'Overall':
      df = df[df['users'] == selected_user]
    return df['days_name'].value_counts().reset_index()
def months_timeline(selected_user,df):
    if selected_user != 'Overall':
      df = df[df['users'] == selected_user]

    return df['month'].value_counts().reset_index()



