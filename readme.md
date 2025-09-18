# CORD-19 Data Explorer

An interactive Streamlit web app for exploring COVID-19 research paper metadata.

---

## 🚀 Features

* Load and explore COVID-19 metadata CSV (`metadata.csv`) or upload your own.
* Clean and filter dataset by year.
* View top journals and most common words in titles.
* Interactive plots:

  * Publications over time
  * Top journals by paper count
  * Top words in titles
  * Wordcloud visualization of paper titles
* Download a sample of the filtered dataset.

---

## 💾 Project Structure

```
week8_Assignment_Python/
│
├─ CORD-19_Explorer.py     # Main Streamlit app
├─ cleaned_covid.py        # Dataset cleaning script
├─ covid_data.csv          # Original dataset
└─ cleaned_metadata.csv    # Output cleaned dataset (generated)
```

---

## ⚡️ Prerequisites

* Python 3.11+
* Streamlit
* Pandas
* Matplotlib
* Wordcloud (optional, for wordcloud visualization)

Install dependencies:

```bash
pip install streamlit pandas matplotlib wordcloud
```

---

## 📓 How to Run

1. Make sure you are in the project folder:

```powershell
cd C:\Users\Juliet\Desktop\week8_Assignment_Python
```

2. Clean the dataset (optional, generates `cleaned_metadata.csv`):

```powershell
python cleaned_covid.py
```

3. Run the Streamlit app:

```powershell
streamlit run CORD-19_Explorer.py
```

4. The app will open in your default browser automatically.

---

## ⚙️ Notes

* If you get a `streamlit: command not found` error, make sure the Python `Scripts` folder is in your PATH:

```
C:\Users\Juliet\AppData\Roaming\Python\Python313\Scripts
```

* The app works with a subset of 10,000 rows by default for faster loading.

---

## 📝 License

This project is open-source and free to use.
