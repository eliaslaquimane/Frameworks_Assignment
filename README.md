# Frameworks Assignment

This project demonstrates the use of popular Python data science frameworks, including Streamlit for web apps, Jupyter for notebooks, and common data analysis libraries.

## Project Structure

- `app/streamlit_app.py` — Main Streamlit application.
- `notebooks/analysis.ipynb` — Jupyter notebook for data analysis and exploration.
- `data/metadata.csv` — Example dataset (not tracked by git).
- `requirements.txt` — List of required Python packages.

## Setup Instructions

1. **Clone the repository:**
	```bash
	git clone <repo-url>
	cd Frameworks_Assignment
	```
2. **(Optional) Create a virtual environment:**
	```bash
	python3 -m venv venv
	source venv/bin/activate
	```
3. **Install dependencies:**
	```bash
	pip install -r requirements.txt
	```

## Usage

### Run the Streamlit App
```bash
streamlit run app/streamlit_app.py
```

### Work with the Jupyter Notebook
```bash
jupyter notebook notebooks/analysis.ipynb
```

## Data
- Place your data files in the `data/` directory. The `data/` folder is gitignored by default to avoid committing large or sensitive datasets.

### Download the Dataset
You can download the CORD-19 dataset from Kaggle:
[CORD-19 Research Challenge on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)

## Requirements
- Python 3.7+
- See `requirements.txt` for all dependencies.

## License
This project is for educational purposes.

## Author
Elias Alberto Laquimane
