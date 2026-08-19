# ============================================================
# AI FOOD NUTRITION ANALYZER
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ------------------------------------------------------------
# 1. LOAD DATASET
# ------------------------------------------------------------

FILE_NAME = "indian_food_nutrition_100.csv"

try:
    df = pd.read_csv(FILE_NAME)

    print("Dataset loaded successfully!")
    print(f"Total foods available: {len(df)}")

except FileNotFoundError:

    print("CSV file not found!")
    print()
    print("Make sure this file is in the same folder as your notebook:")
    print("indian_food_nutrition_100.csv")

    raise


# ------------------------------------------------------------
# 2. CLEAN DATA
# ------------------------------------------------------------

df.columns = df.columns.str.strip()

df["Food_Name"] = df["Food_Name"].astype(str).str.strip()


# ------------------------------------------------------------
# 3. CONVERT NUTRITION VALUES TO NUMBERS
# ------------------------------------------------------------

nutrition_columns = [
    "Calories_kcal",
    "Protein_g",
    "Carbohydrates_g",
    "Fat_g",
    "Fiber_g",
    "Sugar_g"
]

for column in nutrition_columns:

    if column in df.columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )


# ------------------------------------------------------------
# 4. CHECK AVAILABLE COLUMNS
# ------------------------------------------------------------

available_nutrition_columns = []

for column in nutrition_columns:

    if column in df.columns:
        available_nutrition_columns.append(column)


# ------------------------------------------------------------
# 5. REMOVE MISSING VALUES
# ------------------------------------------------------------

df_clean = df.dropna(
    subset=available_nutrition_columns
).copy()


# ------------------------------------------------------------
# 6. NORMALIZE NUTRITION DATA
# ------------------------------------------------------------

nutrition_data = df_clean[
    available_nutrition_columns
].to_numpy(dtype=float)


mean_values = np.mean(
    nutrition_data,
    axis=0
)

std_values = np.std(
    nutrition_data,
    axis=0
)


# Avoid division by zero
for i in range(len(std_values)):

    if std_values[i] == 0:
        std_values[i] = 1


nutrition_scaled = (
    nutrition_data - mean_values
) / std_values


# ------------------------------------------------------------
# 7. CALCULATE FOOD SIMILARITY
# ------------------------------------------------------------

def calculate_cosine_similarity(data):

    magnitudes = np.linalg.norm(
        data,
        axis=1,
        keepdims=True
    )

    magnitudes[magnitudes == 0] = 1

    normalized_data = data / magnitudes

    similarity = np.dot(
        normalized_data,
        normalized_data.T
    )

    return similarity


similarity_matrix = calculate_cosine_similarity(
    nutrition_scaled
)


# ------------------------------------------------------------
# 8. SHOW FOOD GRAPH
# ------------------------------------------------------------

def show_food_graph(food):

    labels = []
    values = []


    if "Calories_kcal" in df.columns:
        labels.append("Calories")
        values.append(food["Calories_kcal"])


    if "Protein_g" in df.columns:
        labels.append("Protein")
        values.append(food["Protein_g"])


    if "Carbohydrates_g" in df.columns:
        labels.append("Carbs")
        values.append(food["Carbohydrates_g"])


    if "Fat_g" in df.columns:
        labels.append("Fat")
        values.append(food["Fat_g"])


    if "Fiber_g" in df.columns:
        labels.append("Fiber")
        values.append(food["Fiber_g"])


    if "Sugar_g" in df.columns:
        labels.append("Sugar")
        values.append(food["Sugar_g"])


    values = np.array(
        values,
        dtype=float
    )


    sns.set_theme(
        style="whitegrid"
    )


    plt.figure(
        figsize=(10, 6)
    )


    bars = sns.barplot(
        x=labels,
        y=values,
        hue=labels,
        palette="viridis",
        legend=False
    )


    for i in range(len(values)):

        bars.text(
            i,
            values[i],
            f"{values[i]:.1f}",
            ha="center",
            va="bottom",
            fontsize=11,
            fontweight="bold"
        )


    plt.title(
        f"Nutrition Profile - {food['Food_Name']}",
        fontsize=16,
        fontweight="bold"
    )

    plt.xlabel("Nutrition")
    plt.ylabel("Value per 100 g")

    plt.tight_layout()

    plt.show()


# ------------------------------------------------------------
# 9. SHOW MACRONUTRIENT CHART
# ------------------------------------------------------------

def show_macronutrient_chart(food):

    labels = []
    values = []


    if "Protein_g" in df.columns:

        labels.append("Protein")
        values.append(food["Protein_g"])


    if "Carbohydrates_g" in df.columns:

        labels.append("Carbohydrates")
        values.append(food["Carbohydrates_g"])


    if "Fat_g" in df.columns:

        labels.append("Fat")
        values.append(food["Fat_g"])


    values = np.array(
        values,
        dtype=float
    )


    if len(values) == 0:
        return


    if values.sum() <= 0:
        return


    plt.figure(
        figsize=(7, 7)
    )


    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        colors=sns.color_palette(
            "Set2",
            len(values)
        )
    )


    plt.title(
        f"Macronutrient Distribution - "
        f"{food['Food_Name']}",
        fontsize=15,
        fontweight="bold"
    )


    plt.tight_layout()

    plt.show()


# ------------------------------------------------------------
# 10. FIND SIMILAR FOODS
# ------------------------------------------------------------

def find_similar_foods(
    food_name,
    number_of_foods=5
):

    matches = df_clean[
        df_clean["Food_Name"].str.lower()
        == food_name.strip().lower()
    ]


    if matches.empty:
        return


    food_index = matches.index[0]


    position = df_clean.index.get_loc(
        food_index
    )


    scores = similarity_matrix[position]


    similar_positions = np.argsort(
        scores
    )[::-1]


    print()
    print("=" * 60)
    print("              SIMILAR FOODS")
    print("=" * 60)


    count = 0


    for similar_position in similar_positions:

        if similar_position == position:
            continue


        similar_food = df_clean.iloc[
            similar_position
        ]


        similarity_percentage = (
            scores[similar_position] * 100
        )


        print(
            f"{count + 1}. "
            f"{similar_food['Food_Name']} "
            f"({similarity_percentage:.1f}% similar)"
        )


        count += 1


        if count >= number_of_foods:
            break


    print("=" * 60)


# ------------------------------------------------------------
# 11. FOOD INFORMATION
# ------------------------------------------------------------

def show_food_information(food_name):

    result = df[
        df["Food_Name"].str.lower()
        == food_name.strip().lower()
    ]


    # --------------------------------------------------------
    # FOOD NOT FOUND
    # --------------------------------------------------------

    if result.empty:

        print()
        print("Food not found.")


        suggestions = df[
            df["Food_Name"]
            .str.lower()
            .str.contains(
                food_name.strip().lower(),
                na=False
            )
        ]


        if not suggestions.empty:

            print()
            print("Did you mean:")


            for name in suggestions[
                "Food_Name"
            ].head(5):

                print("   •", name)


        return


    # --------------------------------------------------------
    # GET FOOD
    # --------------------------------------------------------

    food = result.iloc[0]


    # --------------------------------------------------------
    # DISPLAY FOOD INFORMATION
    # --------------------------------------------------------

    print()
    print("=" * 60)
    print("          FOOD NUTRITION INFORMATION")
    print("=" * 60)


    print(
        f"Food Name : {food['Food_Name']}"
    )


    if "Category" in df.columns:

        print(
            f"Category  : {food['Category']}"
        )


    if "Region" in df.columns:

        print(
            f"Region    : {food['Region']}"
        )


    if "Serving_Size_g" in df.columns:

        print(
            f"Serving   : {food['Serving_Size_g']} g"
        )


    print()
    print("NUTRITION PER 100 GRAMS")
    print("-" * 60)


    if "Calories_kcal" in df.columns:

        print(
            f"Calories       : "
            f"{food['Calories_kcal']} kcal"
        )


    if "Protein_g" in df.columns:

        print(
            f"Protein        : "
            f"{food['Protein_g']} g"
        )


    if "Carbohydrates_g" in df.columns:

        print(
            f"Carbohydrates  : "
            f"{food['Carbohydrates_g']} g"
        )


    if "Fat_g" in df.columns:

        print(
            f"Fat            : "
            f"{food['Fat_g']} g"
        )


    if "Fiber_g" in df.columns:

        print(
            f"Fiber          : "
            f"{food['Fiber_g']} g"
        )


    if "Sugar_g" in df.columns:

        print(
            f"Sugar          : "
            f"{food['Sugar_g']} g"
        )


    print("=" * 60)


    # --------------------------------------------------------
    # SHOW GRAPH
    # --------------------------------------------------------

    print()
    print("Generating nutrition graph...")

    show_food_graph(food)


    # --------------------------------------------------------
    # SHOW MACRONUTRIENT CHART
    # --------------------------------------------------------

    print(
        "Generating macronutrient chart..."
    )

    show_macronutrient_chart(food)


    # --------------------------------------------------------
    # FIND SIMILAR FOODS
    # --------------------------------------------------------

    print()
    print(
        "Finding nutritionally similar foods..."
    )

    find_similar_foods(
        food_name
    )


# ------------------------------------------------------------
# 12. MAIN PROGRAM
# ------------------------------------------------------------

print()
print("=" * 60)
print("       AI FOOD NUTRITION ANALYZER")
print("=" * 60)

print(
    "Enter a food name to get its nutrition information."
)

print(
    "Graphs and similar-food recommendations "
    "will be displayed."
)

print(
    "Type 'exit' to close the program."
)

print("=" * 60)


while True:

    print()

    food_name = input(
        "Enter food name: "
    ).strip()


    # --------------------------------------------------------
    # EXIT
    # --------------------------------------------------------

    if food_name.lower() == "exit":

        print()
        print(
            "Thank you for using"
        )

        print(
            "AI Food Nutrition Analyzer!"
        )

        break


    # --------------------------------------------------------
    # EMPTY INPUT
    # --------------------------------------------------------

    if food_name == "":

        print(
            "Please enter a food name."
        )

        continue


    # --------------------------------------------------------
    # SHOW INFORMATION
    # --------------------------------------------------------

    show_food_information(
        food_name
    )