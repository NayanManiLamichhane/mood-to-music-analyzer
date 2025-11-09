🎵 Mood2MusicAnalyzer

Mood2MusicAnalyzer is a beginner-friendly Python project that analyzes songs based on their mood, genre, energy, and tempo.
It provides personalized music recommendations based on a user’s current mood using Pandas and NumPy, without any visualization libraries.

🚀 Features

🔹 Sorts songs by Energy levels

🔹 Calculates average Tempo and Energy per mood

🔹 Counts how many songs belong to each mood

🔹 Finds the most common genre for every mood

🔹 Detects songs with very high or very low energy

🔹 Recommends songs matching the user’s current mood

🧠 Concepts Used

Pandas

groupby()

sort_values()

reset_index()

size()

Conditional filtering

NumPy

np.mean() for averages

np.std() for standard deviation

📁 Dataset

The project uses music_mood_data.csv with the following columns:

Column	Description
Song	Name of the song
Artist	Artist name
Genre	Song genre
Mood	Mood category (Happy, Sad, Calm, Angry, Romantic, Excited)
Energy	Energy level (numeric)
Tempo	Tempo of the song

⚠️ You can expand or modify the CSV to include your favorite songs.

🧩 How It Works

Loads the CSV file into a Pandas DataFrame

Sorts the songs by Energy

Groups by Mood and calculates average tempo & energy

Finds the most common genre for each mood

Computes mean and standard deviation of Energy

Detects songs with unusually high or low energy

Asks the user for their mood and prints matching song recommendations

💻 Example Run
Enter your mood (Happy, Sad, Calm, Angry, Romantic, Excited): Happy

Recommendations are:
       Song                Artist           Genre
0   Sunshine Days      The Dreamers         Pop
1   Smile Again        Taylor Lush          Pop

🧰 Requirements

Python 3.8 or higher

Pandas

NumPy

Install dependencies using:

pip install pandas numpy

🧠 Learning Outcomes

By completing this project, you’ll learn:

Data cleaning and filtering with Pandas

Grouping and aggregation logic

Basic statistical calculations using NumPy

How to structure and analyze tabular data

🌟 Future Improvements

Add automatic mood detection from text or webcam

Connect to Spotify API for real song recommendations

Export recommendations or analysis to CSV

Add energy or tempo-based song sorting in recommendations

🧑‍💻 Author

Nayan Lamichhane
Beginner Data & AI Enthusiast | Learning Python, Pandas, and NumPy