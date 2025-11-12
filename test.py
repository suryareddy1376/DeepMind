import pandas as pd
df = pd.read_csv('https://raw.githubusercontent.com/codebasics/py/refs/heads/master/ML/9_decision_tree/Exercise/titanic.csv')
df.drop(['PassengerId','Name','Parch','SibSp','Ticket','Cabin','Embarked'],axis = 'columns',inplace=True)
