# 📌 Trader Behavior Analysis on market sentiment

##  🚀 Project Overview

This project analyzes trader behavior using historical trading data and the Fear & Greed sentiment index. The goal is to understand how market sentiment affects trading performance and behavior.

## Objectives

* Analyze trader performance during Fear vs Greed sentiment.
* Study behavioral patterns such as trade frequency and position size.
* Segment traders based on leverage, trading activity, and consistency.
* Build a predictive model to estimate trade profitability.

## 🗂️ Dataset


The one dataset is too large to store directly on GitHub.

Download it from Google Drive:

It's has one one csv file and pkl file 

https://drive.google.com/file/d/1Tu_GOECw3_bI_8Y2DBGvqcX-6UbX6wwg/view?usp=drive_link,
https://drive.google.com/file/d/1MbjylR8XuHToV-aMxsrejy45Yh0lDlN5/view?usp=drive_link
 
## 🔍 Key Analysis

The project includes:

* Sentiment-based performance analysis
* Trader behavior analysis
* Trader segmentation
* Predictive modeling

## 🚀 Key Insights

1. Traders tend to achieve higher profits during Fear sentiment periods.
2. Long positions dominate during Greed sentiment.
3. High leverage traders exhibit larger PnL volatility.

## 💡Strategy Ideas

* Increase trading activity during Fear periods where volatility is higher.
* Reduce leverage during Greed periods to avoid overconfident market positioning.

## 📊Machine Learning Model

A Decision Tree classifier was trained to predict trade profitability using features such as:

* Position size
* Execution price
* Trade direction
* Market sentiment

## 🛠️ Technologies Used

* Python
* Pandas
* Seaborn / Matplotlib
* Scikit-learn
* Streamlit

## 🌐 Streamlit app
 The training model is deployed using streamlit.
 
 To Run the App:
 ```
 streamlit run app.py
```
## 🗂️ Project Structure

``` markdown
Analysis_Market/
│
├── data
├── Analysis_Market_Sentiment.ipynb
├── app.py
├── model.pkl
└── README.md
```

## 💡Final Recommendation
- Include More Market Features: 
Incorporate additional market indicators such as volatility indices, trading volume, or price trends to improve the analysis and predictive models.

- Time-Series Analysis:
Incorporate time-based patterns such as hourly or daily trading trends to understand how trader behavior changes over time.

- Advanced Trader Segmentation: 
Apply clustering algorithms (e.g., K-Means or DBSCAN) to automatically identify behavioral trader groups instead of manually defining segments.

### 👨‍💻 Author

Suman Singh

Aspiring Data Scientist/ Data Analyst

Gmail : esuman065@gmail.com 

Linkedln : https://www.linkedin.com/in/suman-singh-70262b280/