import nltk  

nltk.download('stopwords')
import matplotlib.pyplot as m 
import pandas as p 
from nltk.tokenize import word_tokenize 
from nltk.probability import FreqDist 
 
f=open("smartphone_analysis.txt") 
text=f.read() 
w=word_tokenize(text) 
print("Before Removal of Stopwords words count:",len(w)) 
from wordcloud import STOPWORDS 
stop_w=set(STOPWORDS)
removed_stopw = [] 
 
for i in w: 
    if i not in stop_w: 
        removed_stopw.append(i) 
     
print("\nAfter Removal of StopWords:",len(removed_stopw)) 
freq = FreqDist(removed_stopw) 
freq_series = p.Series(dict(freq)) 
 
m.figure(figsize=(18, 10)) 
freq_series.plot(kind='bar') 
m.show()