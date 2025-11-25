#data preprocessing
import pandas as p 
da=p.read_csv("matches.csv") 
da.info() 
 
#PRE_PROCESSING 
miss=da.isna().sum() 
print("\nMissing Values:\n",miss) 
 
da.drop('umpire3', axis=1, inplace=True) 
da.dropna(axis=0,inplace=True) 
# da.drop('date',axis=1,inplace=True) 
 
print("\nMissing Values:\n",da.isna().sum())

#Data Exploration
import matplotlib.pyplot as m 
import seaborn as s 
 
# Function to create a histogram 
def histo(da, col, title, xlabel): 
    m.figure(figsize=(8, 6)) 
    s.histplot(da[col], bins=20, kde=True) 
    m.title(title) 
    m.xlabel(xlabel) 
    m.ylabel('Frequency') 
    m.show() 
 
# Function to create a count plot 
def count_plo(da, x, title, xlabel): 
    m.figure(figsize=(15, 7)) 
    s.countplot(x=x, data=da, palette='Set2') 
    m.title(title) 
    m.xlabel(xlabel) 
    m.ylabel('Count') 
    m.xticks(rotation=90) 
    m.tight_layout() 
    m.show() 
 
# Function to create a stacked bar chart 
def sta_bar(da, x, y, title, xlabel, ylabel, legend_title=None): 
    dp = da.groupby([x, y]).size().unstack() 
    dp.plot(kind='bar', stacked=True, figsize=(10, 6)) 
    m.title(title) 
    m.xlabel(xlabel) 
    m.ylabel(ylabel) 
    if legend_title: 
        m.legend(title=legend_title) 
    m.show() 
 
 
#DATA_EXPLORATION 
histo(da, 'win_by_runs', 'Distribution of Win by Runs', 'Win by Runs') 
histo(da, 'win_by_wickets', 'Distribution of Win by Wickets', 'Win by Wickets') 
count_plo(da, 'city', 'Count of Matches at Each City', 'City') 
count_plo(da, 'winner', 'Count of Winning of Each Team', 'Team') 
sta_bar(da, 'toss_decision', 'result', 'Toss Decision vs. Match Result', 'Toss Decision', 'Count', legend_title='Match Result') 
sta_bar(da, 'season', 'toss_decision', 'Season-wise Toss Decision', 'Season', 
'Count', legend_title='Toss Decision') 

#Splitting 
from sklearn.preprocessing import LabelEncoder 
from sklearn.model_selection import train_test_split 
 
#Transformation 
categorical_columns = ['city', 'team1', 'team2', 'toss_winner', 
'toss_decision', 'result', 'player_of_match', 'venue', 'umpire1', 
'umpire2','winner','date'] 
label_encoders = {} 
 
for column in categorical_columns: 
    label_encoders[column] = LabelEncoder() 
    da[column] = label_encoders[column].fit_transform(da[column]) 
 
X = da.drop('winner', axis=1)   
y = da['winner'] 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, 
random_state=42) 
print("Train set:", X_train.shape, y_train.shape) 
print("Test set:", X_test.shape, y_test.shape) 