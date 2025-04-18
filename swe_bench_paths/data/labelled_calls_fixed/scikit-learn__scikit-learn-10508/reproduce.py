from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
le.fit([1,2])
le.transform([])
le.fit(["a","b"])
le.transform([])
