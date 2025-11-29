Real-Time Risk Scoring Engine:

- Develop a lightweight machine learning model using scikit-learn’s simple gradient boosting algorithm.
- Pre-train the model on synthetic historical data.
- Design a REST API endpoint that scores the abandonment risk on a scale of 0 to 100.
- - Return the risk level and the predicted reason for abandonment.
- - Utilize data generated from step #1.
- - Create a module to train the model on the data and generate the model.
- - Implement a REST API endpoint at /api/risk-assessment. 