import pandas as p 
import matplotlib.pyplot as m 
from nltk.probability import FreqDist
from nltk.tokenize import word_tokenize

f=open("smartphone_analysis.txt") 
text=f.read() 
w=word_tokenize(text)  
freq=FreqDist(w) 
print("Count of and word:",freq['and']) 
 
freq=p.Series(dict(freq))  
freq.plot(kind='bar') 
m.show()