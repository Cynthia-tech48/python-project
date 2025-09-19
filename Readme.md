# CORD-19 Research Data Explorer

This project is about analyzing the **CORD-19 research dataset** and building an interactive **Streamlit app** to explore information about COVID-19 research papers.

## Project Files

* `analysis.ipynb` → my Jupyter Notebook with all the analysis steps and visualizations.
* `app.py` → my Streamlit app for interactive exploration.
* `requirements.txt` → the list of Python libraries needed to run the project.
* `README.md` → documentation of my project.

## Objectives

In this assignment I:

* Loaded and explored the dataset.
* Cleaned and prepared the data.
* Created useful visualizations.
* Built a Streamlit app.
* Practiced the data science workflow.

## Installation

To run the project, first clone the repo:

```bash
git clone https://github.com/your-username/Frameworks_Assignment.git
cd Frameworks_Assignment
```

Then install the dependencies:

```bash
pip install -r requirements.txt
```

## How to Use

Run the Jupyter Notebook:

```bash
jupyter notebook analysis.ipynb
```

Run the Streamlit app:

```bash
streamlit run app.py
```

## Features of the Project

1. Data preview
2. Dataset overview
3. Missing values analysis
4. Publications by year
5. Top journals
6. Word cloud of titles
7. Top authors
8. Correlation heatmap

## Dataset

I used the **metadata.csv** file from the [CORD-19 dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).

## Requirements

```
pandas
matplotlib
seaborn
streamlit
wordcloud
jupyter
```

## Expected Outcomes

* A Jupyter Notebook with my analysis.
* Visualizations showing patterns in the data.
* A Streamlit app for interactive data exploration.

## Reflection

Through this project, I learned how to:

* Handle real-world datasets.
* Do data cleaning and visualization.
* Build a simple interactive dashboard with Streamlit.
