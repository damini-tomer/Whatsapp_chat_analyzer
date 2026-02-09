import streamlit as st
from matplotlib import pyplot as plt
import matplotlib.pyplot as plt
from streamlit import dataframe

plt.rcParams['font.family'] = 'Segoe UI Emoji'

import preprocess,helper
# from io import StringIO
st.sidebar.title('Whatsapp Chat Analyzer')


uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    # To read file as bytes:
    bytes_data = uploaded_file.getvalue()
    data=bytes_data.decode('utf-8')
    df=preprocess.process(data)

    users_list=df['users'].unique().tolist()
    users_list.remove('group-notification')
    users_list.sort()
    users_list.insert(0,'Overall')
    selected_user=st.sidebar.selectbox('Select Users',users_list)
    if st.sidebar.button('Analyze'):

        num_msg, word, no_of_media, no_of_links=helper.fetch_stats(selected_user,df)
        st.title('Top Statistics of Project')
        c1,c2,c3,c4=st.columns(4)

        with c1:
            st.header('Total Messages')
            st.title(num_msg)
        with c2:
            st.header('Total Words')
            st.title(word)
        with c3:
            st.header('No of Media Messages')
            st.title(no_of_media)
        with c4:
            st.header('No of Link Messages')
            st.title(no_of_links)
# showing timeline
#         monthly
        st.title('Monthly Timeline')
        timeline=helper.monthly_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(timeline['time'], timeline['message'],color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)
#         daily
        st.title('Daily Timeline')
        timeline = helper.daily_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(timeline['only_date'], timeline['message'], color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)
#         days
        st.title('Activity Status for Days And Months')
        c1,c2=st.columns(2)
        with c1:
         st.title('Activity Status of Days')
         timeline = helper.days_timeline(selected_user, df)
         fig, ax = plt.subplots()
         ax.bar(timeline['days_name'],timeline['count'], color='brown')
         st.pyplot(fig)
#         montlywise
        with c2:
         st.title('Activity Status of Months')
         timeline = helper.months_timeline(selected_user, df)
         fig, ax = plt.subplots()
         ax.bar(timeline['month'], timeline['count'], color='green')
         plt.xticks(rotation='vertical')
         st.pyplot(fig)

#       finding the busiest user or who is active
        if selected_user=='Overall':
            st.title('Most busy users')
            x,new_df=helper.fetch_most_busy(df)
            fig,ax=plt.subplots()
            c1,c2=st.columns(2)
            with c1:
                ax.bar(x.index, x.values,color='red')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)
            with c2:
                st.dataframe(new_df)

        df_wc=helper.wordcloud(selected_user,df)
        st.title('Word cloud')
        fig,ax=plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        most_common_df=helper.most_common_words(selected_user,df)
        fig, ax = plt.subplots()
        ax.barh(most_common_df['msg'],most_common_df['count'],color='yellow')
        plt.xticks(rotation='vertical')
        st.title('Most Common Words')
        st.pyplot(fig)
        emojis_df=helper.emoji_analysis(selected_user,df)
        st.title('Emoji Analysis')
        c1,c2=st.columns(2)
        with c1:
         st.dataframe(emojis_df)
        with c2:
            fig, ax = plt.subplots()
            ax.bar(emojis_df['emoji'],emojis_df['count'])
            st.pyplot(fig)




