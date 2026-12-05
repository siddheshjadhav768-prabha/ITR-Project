# 🍎 AI Food Nutrition Analyzer

## 📌 About the Project

**AI Food Nutrition Analyzer** is a simple Python project that provides nutrition information about Indian foods.

The user enters a food name, and the program shows:

* Calories
* Protein
* Carbohydrates
* Fat
* Fiber
* Sugar
* Nutrition graph
* Macronutrient chart
* Similar foods

The project uses a CSV file containing nutrition data for 100 Indian foods.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

---

## ✨ Features

### 🍽️ 1. Food Information

Enter a food name to see its nutrition information per 100 grams.

### 📊 2. Nutrition Graph

The program creates a graph to show the nutrition values.

### 🥧 3. Macronutrient Chart

A pie chart shows:

* Protein
* Carbohydrates
* Fat

### 🔍 4. Similar Foods

The program finds foods with similar nutrition values using **Cosine Similarity**.

### 💡 5. Food Suggestions

If the food is not found, the program gives some suggestions.

---

## 📂 Project Files

```text
AI-Food-Nutrition-Analyzer/
│
├── analyzer.py
├── indian_food_nutrition_100.csv
├── AI FOOD NUTRITION ANALYZER.docx
└── README.md
```

---

## 📊 Dataset

The project uses:

```text
indian_food_nutrition_100.csv
```

The dataset contains:

* Food Name
* Category
* Region
* Serving Size
* Calories
* Protein
* Carbohydrates
* Fat
* Fiber
* Sugar

---

## ⚙️ Installation

First, install Python.

Then install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

---

## ▶️ How to Run

Open the project folder in VS Code or another Python editor.

Run:

```bash
python analyzer.py
```

The program will ask:

```text
Enter food name:
```

Enter a food name, for example:

```text
Enter food name: Biryani
```

The program will show the nutrition information and graphs.

To close the program, type:

```text
exit
```

---

## 🧠 How It Works

The project works like this:

```text
CSV Dataset
     ↓
Clean Data
     ↓
User Enters Food
     ↓
Show Nutrition
     ↓
Show Graphs
     ↓
Find Similar Foods
```

---

## 🔍 Cosine Similarity

**Cosine Similarity** is used to find foods that have similar nutrition values.

For example:

```text
Food A → High Protein + Low Fat
Food B → High Protein + Low Fat
```

These two foods may be similar.

---

## 🎯 Project Purpose

This project helps to understand:

* Python
* Pandas
* NumPy
* Data cleaning
* Data analysis
* Data visualization
* Food recommendation

---

## 🔮 Future Improvements

In the future, we can add:

* A web application
* More Indian foods
* Food comparison
* High-protein food recommendations
* Weight-loss food recommendations
* Personalized diet recommendations

---

## ⚠️ Disclaimer

This project is made for **educational purposes**.

The nutrition values are based on the dataset and may be different from actual food values.

---

## 👨‍💻 Author

**Your Name**

GitHub: **siddheshjadhav768-prabha**

---

## ⭐ Thank You

If you like this project, please give it a ⭐ on GitHub!
