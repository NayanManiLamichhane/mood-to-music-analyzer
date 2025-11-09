import pandas as pd
import numpy as np

df=pd.read_csv('music_mood_data.csv')
print(df)
# print(df.head(0))

# print(df.isnull().sum())
# print(df.info())
# print(df.describe())

df.sort_values(by="Energy",inplace=True)
print(df)

avg_features=df.groupby("Mood")[["Tempo","Energy"]].mean()
print(avg_features)

count_songs_from_mood=df.groupby("Mood")["Song"].size()
print(count_songs_from_mood)

genre_count=df.groupby(["Mood","Genre"]).size().reset_index(name="count")
print(genre_count)

most_common_genre=genre_count.loc[genre_count.groupby('Mood')['count'].idxmax()]
print(most_common_genre)

mean_energy=np.mean(df['Energy'])
print("Mean of energy of every songs ",mean_energy)

std_energy=np.std(df['Energy'])
print("Standard deviation of energy of every songs ",std_energy)

much_high_energy=df[df['Energy']>np.mean(df['Energy'])+np.std(df['Energy'])]
print("songs with energy much higher than average ",much_high_energy)

much_low_energy=df[df['Energy']<np.mean(df['Energy'])-np.std(df['Energy'])]
print("songs with energy much lower than average ",much_low_energy)

user_mood=input("Enter your mood (Happy, Sad, Calm, Angry, Romantic, Excited): ")
result=df[df["Mood"].str.lower()==user_mood.lower()]
if result.empty:
    print("Sorry There are no recommendation")
else:
    print("Recoomendation are \n ",result[['Song','Artist','Genre']])







