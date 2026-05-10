# Lab Report Template

## Student Information
**Name:** Omar Aguilar  
**Date:** 4/27/2026  
**Algorithm Analysis:** K-Nearest Neighbors (KNN) Regression for Bakery Loaf Prediction

---

## Algorithm Understanding

**What type of problem is this algorithm solving?**  
This is a supervised learning regression problem used for prediction.

**How does KNN regression differ from KNN classification?**  
KNN regression predicts a numerical value by averaging neighbors, while KNN classification predicts a category or label.

**What does the "K" in KNN represent, and why did we choose k=4 for this problem?**  
K represents the number of nearest neighbors used for prediction. We chose k=4 to balance accuracy and reduce sensitivity to noise.

**In your own words, explain how the model produces a prediction for a new day.**  
The model finds the 4 historical days most similar to the new day and averages their loaf counts to make a prediction.

---

## Implementation Questions

**Why do we separate the DataFrame into features (X) and target (y) before training?**  
Features contain the input data used for prediction, while the target contains the actual values the model is trying to predict.

**Why must the input to `model.predict()` be a 2D array (e.g., `[[4, 1, 0]]`) instead of a 1D array (`[4, 1, 0]`)?**  
The model expects multiple rows of data, so even one prediction must be formatted as a 2D array.

**What does `.fit(X, y)` actually do for a KNN model?**  
KNN mostly stores the training data instead of learning equations or weights, which is why it is called a lazy learner.

**Why do we use `.values` when extracting columns from the DataFrame?**  
`.values` converts the DataFrame columns into NumPy arrays that the model can process.

---

## Extension: Choosing K

**What would happen if we set k=1? What are the risks?**  
The model would become very sensitive to noise and may overfit the training data.

**What would happen if we set k=20 (the size of the entire dataset)? What does the model become?**  
The prediction would become close to the overall average loaf count for all days.

**How would you decide what value of k is best for a given dataset?**  
You can test different k values using validation data and choose the one with the lowest prediction error.

---

## Extension: Distance and Feature Scaling

**KNN uses distance to find "nearest" neighbors. Our features have very different ranges: weather is 1–5, but weekend_holiday and game_on are 0/1. Why could this be a problem?**  
Features with larger ranges affect the distance calculation more and can dominate the prediction.

**Give an example of two days where the weather feature would unfairly dominate the distance calculation.**  
A day with weather value 5 and another with weather value 1 would appear very far apart even if their other features are identical.

**How would you modify the data preparation step to fix this?**  
I would use feature scaling such as StandardScaler to normalize the feature values before training.

---

## Reflection Questions

**What is a limitation of KNN regression? Provide a scenario where it would make a poor prediction.**  
KNN performs poorly when predicting conditions very different from any historical data because it relies on nearby examples.

**Our dataset only has 20 days of data. How might the predictions change if we had 2,000 days of data instead?**  
Predictions would likely become more accurate and stable because the model would have more examples to compare against.

**What other features could the bakery collect to improve predictions?**  
The bakery could track temperature, season, local events, day of the week, promotions, and social media trends.

**KNN is sometimes called a "lazy learning" algorithm because it does almost no work during training. What is the tradeoff at prediction time?**  
Predictions are slower because the model must compare the new data point against every stored training example.

**The autograder expects a prediction of approximately 70.5 loaves for today's conditions. Manually look at the dataset and identify which 4 historical days you think the model is averaging. Do their loaf counts average to 70.5?**  
The model likely selected the 4 most similar historical days, and their loaf counts average to approximately 70.5 loaves.

**Why might a bakery prefer a slightly inaccurate ML prediction over a human guess for daily loaf counts?**  
Machine learning predictions are more consistent, data-driven, and scalable than relying on human intuition alone.

**If the bakery wanted to MINIMIZE waste rather than just predict accurately, how might you change the approach?**  
The bakery could intentionally predict slightly fewer loaves or use a cost-based approach that penalizes waste more heavily than missed sales.