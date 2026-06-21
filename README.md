# 🚀 Social Media Sentiment Dashboard

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green)
![NLP](https://img.shields.io/badge/NLP-Sentiment%20Analysis-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Status](https://img.shields.io/badge/Project-Completed-success)

A professional Machine Learning project that analyzes social media comments, reviews, and user feedback to classify sentiment as **Positive**, **Negative**, or **Neutral** using NLP and an interactive dashboard.


# 📌 Project Overview

Social media platforms generate massive amounts of public opinions every day. Businesses need fast ways to understand customer emotions, complaints, satisfaction, and brand reputation.

This project uses **Natural Language Processing (NLP)** and **Machine Learning** to automatically detect sentiment from text and display insights through a clean dashboard.


# ❗ Problem Statement

Manual review of thousands of customer comments is slow, expensive, and inefficient.

Companies need an automated system that can:

- Detect positive customer reactions  
- Identify complaints quickly  
- Measure campaign response  
- Monitor brand reputation  
- Improve decision-making using data  

This project solves that problem through automated sentiment intelligence.


# 🌍 Industry Relevance

Used across industries such as:

- **Amazon / Flipkart** → Product review analytics  
- **Swiggy / Zomato** → Delivery feedback monitoring  
- **Netflix** → Audience reaction analysis  
- **Banks** → Complaint sentiment tracking  
- **Startups** → Brand growth monitoring  
- **Political Teams** → Public opinion analysis  


# 💼 Business Value

- Faster customer insight extraction  
- Early complaint detection  
- Better customer experience decisions  
- Reputation risk monitoring  
- Reduced manual effort  
- Data-driven strategy planning  

# 🛠 Tech Stack

| Category | Tools |
|--------|------|
| Language | Python |
| Data Processing | Pandas, NumPy |
| NLP | Text Cleaning, TF-IDF |
| Machine Learning | Logistic Regression |
| Visualization | Plotly, Matplotlib |
| Dashboard | Streamlit |
| Model Storage | Joblib |
# 🧠 Project Workflow

Social Media Text / CSV Upload
        ↓
Text Cleaning
        ↓
Preprocessing
        ↓
TF-IDF Vectorization
        ↓
Machine Learning Model
        ↓
Sentiment Prediction
        ↓
Dashboard Visualizations
        ↓
Business Insights

# 📂 Folder Structure
social-media-sentiment-dashboard/
│── app/
│   └── streamlit_app.py
│── data/
│   ├── raw/
│   └── processed/
│── models/
│── src/
│   ├── preprocess.py
│   └── train.py
│── requirements.txt
│── README.md
│── run_project.bat
# ⚙ Installation
1️⃣ Clone Repository
git clone  https://github.com/challakishore-dev/social-media-sentiment-dashboard.git
cd social-media-sentiment-dashboard
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Import Reviewed TweetClaw Exports
python scripts/tweetclaw_to_social_comments_csv.py examples/tweetclaw-export.json data/raw/social_comments.csv
▶ Run Project
Train Model
python src/train.py
Launch Dashboard
streamlit run app/streamlit_app.py

# 📊 Features

✅ Live sentiment prediction
✅ Bulk CSV sentiment analysis
✅ Interactive pie chart
✅ Dashboard interface
✅ Beginner-friendly ML pipeline
✅ GitHub portfolio ready

# 📈 Example Predictions
Input Text	Predicted Sentiment
Amazing service and fast delivery	Positive
Worst support ever	Negative
Product is okay	Neutral
# 📸 Screenshots

Add screenshots inside images/

# dashboard-home

<img width="1920" height="1080" alt="Screenshot (156)" src="https://github.com/user-attachments/assets/2e507fad-f376-4d2f-afcf-10f3df5b432a" />

<img width="1920" height="1080" alt="Screenshot (158)" src="https://github.com/user-attachments/assets/a2b3b6a5-b3ad-4f43-9ba1-a7b5be4e1910" />

# prediction-result
<img width="1920" height="1080" alt="Screenshot (159)" src="https://github.com/user-attachments/assets/2d07a949-bff1-49ba-a623-4d8688ebad91" />

<img width="1920" height="1080" alt="Screenshot (160)" src="https://github.com/user-attachments/assets/69ce4370-17d5-4b1b-9558-3a7544b0bedf" />


<img width="1920" height="1080" alt="Screenshot (161)" src="https://github.com/user-attachments/assets/cf1493d8-9601-453e-a8d6-ab3bc31b3d3c" />

# 📊 Dataset Details

This project uses a synthetic labeled social media dataset with three classes:

Positive
Negative
Neutral

You can replace it with reviewed Twitter, YouTube, or review datasets.
For TweetClaw JSON, JSONL, or CSV exports, use
`scripts/tweetclaw_to_social_comments_csv.py` to create the app's `text,label`
CSV shape. Rows without text are skipped. Rows without sentiment keep an empty
label unless you pass `--default-label neutral`, `positive`, or `negative`.

# 🚀 Future Improvements
Twitter API integration
YouTube comments analysis
Deep Learning (BERT / LSTM)
Multi-language sentiment detection
Real-time streaming dashboard
PDF report generation
Cloud deployment
# 📚 Learning Outcomes

This project demonstrates skills in:

NLP preprocessing
Text vectorization
Classification models
Dashboard development
Data storytelling
GitHub project presentation
# 💻 Git Commands Used
git init
git add .
git commit -m "Initial commit: sentiment dashboard project"
git branch -M main
git remote add origin  https://github.com/challakishore-dev/social-media-sentiment-dashboard.git
git push -u origin main
# 🏆 Best GitHub Topics
python

machine-learning

nlp

sentiment-analysis

streamlit

dashboard

data-science

text-classification

# 👨‍💻 Author

# Challa Kishore
# GitHub: https://github.com/challakishore-dev
# LinkedIn: https://linkedin.com/in/challa-kishore-a817552b4
# ⭐ If You Found This Useful

Please consider starring the repository.
