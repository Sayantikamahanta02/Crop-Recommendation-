import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import warnings
warnings.filterwarnings('ignore')
df=pd.read_csv("Crop_recommendation.csv")
print(df)
print(df.info())
print(df.describe())
print(df.dropna())
ld=LabelEncoder()
df["label"]=ld.fit_transform(df["label"])
print(df)
x=df.drop(["label"],axis=1)
y=df[['label']]
print(x)
print(y)
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.25,random_state=45)
model=RandomForestClassifier(n_estimators=4)
model.fit(x_train,y_train)
predict_result=model.predict(x_test)
# print(predict_result)
acc_result=accuracy_score(y_test,predict_result)
print("Accuracy score:",acc_result)
N =int(input("Enter the Nitrogen (N):"))
P=int(input("Enter the Phosphorus (P):"))
K=int(input("Enter the Potassium (K):"))
temperature=float(input("Enter the temperature:"))
humidity=float(input("Enter the humidity:"))
ph=float(input("Enter the ph:"))
rainfall=float(input("Enter the rainfall:"))
user=[[N,P,K,temperature,humidity,ph,rainfall]]
result=model.predict(user)
decoded_grade =ld.inverse_transform(result)
print("Predicted Grade:", decoded_grade[0])

