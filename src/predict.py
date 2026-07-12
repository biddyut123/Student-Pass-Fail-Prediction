import joblib
model = joblib.load("models/student_pass_fail_model.pkl")
sample = [[6, 85]]
prediction = model.predict(sample)
if prediction[0] == 1:
    print("Prediction: Pass")
else:
    print("Prediction: Fail")



