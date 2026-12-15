
import requests
import matplotlib.pyplot as plt
from statistics import mean

API_URL = "https://jsonplaceholder.typicode.com/users"

# Assumption:
# The public API provides student names but not test scores.
# We assign sample marks based on student IDs for this demonstration.
SAMPLE_SCORES = {
    1: 85,
    2: 72,
    3: 90,
    4: 65,
    5: 78,
    6: 88,
    7: 92,
    8: 74,
    9: 81,
    10: 95
}


def fetch_student_data():
    """Fetch student information from the API."""

    try:
        response = requests.get(API_URL, timeout=15)
        response.raise_for_status()

        students = response.json()

        if not isinstance(students, list):
            raise ValueError("Expected a list of students.")

        print(f"Fetched {len(students)} student records.")

        return students

    except (requests.RequestException, ValueError) as error:
        print(f"Error fetching student data: {error}")
        return []


def process_scores(students):
    """Prepare student names and their test scores."""

    names = []
    scores = []

    for student in students:
        student_id = student.get("id")
        name = student.get("name")

        if student_id not in SAMPLE_SCORES or not name:
            continue

        names.append(name)
        scores.append(SAMPLE_SCORES[student_id])

    return names, scores


def calculate_average(scores):
    """Calculate the average test score."""

    if not scores:
        return 0

    return mean(scores)


def create_bar_chart(names, scores, average):
    """Visualize student scores using a bar chart."""

    plt.figure(figsize=(11, 6))

    bars = plt.bar(names, scores)

    plt.axhline(
        y=average,
        linestyle="--",
        label=f"Average: {average:.2f}"
    )

    plt.xlabel("Students")
    plt.ylabel("Test Scores")
    plt.title("Student Test Score Analysis")

    plt.xticks(rotation=30, ha="right")
    plt.ylim(0, 110)

    for bar, score in zip(bars, scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            score + 1,
            str(score),
            ha="center"
        )

    plt.legend()
    plt.tight_layout()

    plt.savefig("student_scores.png")
    plt.show()


def main():
    students = fetch_student_data()

    if not students:
        print("No student data available.")
        return

    names, scores = process_scores(students)

    if not scores:
        print("No valid test scores available.")
        return

    average = calculate_average(scores)

    print("\nStudent Test Scores:")

    for name, score in zip(names, scores):
        print(f"{name}: {score}")

    print(f"\nAverage Score: {average:.2f}")

    create_bar_chart(names, scores, average)


if __name__ == "__main__":
    main()
