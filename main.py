import os
import csv
import json

INPUT_FILE = "students.csv"
OUTPUT_FOLDER = "output"
OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, "result.json")

class FileManager:
    def __init__(self, filename: str):
        self.filename = filename

    def check_file(self) -> bool:
        """Check if input file exists."""
        print("Checking file...")

        if not os.path.exists(self.filename):
            print(f"Error: {self.filename} not found.")
            return False

        print(f"File found: {self.filename}")
        return True

    def ensure_output_folder(self, folder: str = OUTPUT_FOLDER) -> None:
        """Ensure output folder exists."""
        print("Checking output folder...")

        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")

class DataLoader:
    def __init__(self, filename: str):
        self.filename = filename
        self.students: list[dict] = []

    def load(self) -> list:
        """Load CSV data into memory."""
        print("Loading data...")

        try:
            with open(self.filename, encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.students = list(reader)

            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students

        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
            return []

        except Exception as e:
            print(f"Unexpected error: {e}")
            return []

    def preview(self, n: int = 5) -> None:
        """Print first n rows."""
        print(f"First {n} rows:")
        print("-" * 29)

        for s in self.students[:n]:
            print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")

        print("-" * 29)

class DataAnalyser:
    def __init__(self, students: list[dict]):
        self.students = students
        self.result: dict = {}

    def analyse(self) -> dict:
        """Calculate GPA statistics."""
        gpas = []
        high_performers = 0

        for s in self.students:
            try:
                gpa = float(s['GPA'])
                gpas.append(gpa)

                if gpa > 3.5:
                    high_performers += 1

            except (ValueError, KeyError):
                print(f"Warning: invalid GPA for student {s.get('student_id', 'UNKNOWN')}")
                continue

        if not gpas:
            print("No valid GPA data found.")
            return {}

        self.result = {
            "analysis": "GPA Statistics",
            "total_students": len(self.students),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": high_performers
        }

        return self.result

    def print_results(self) -> None:
        """Print formatted analysis results."""
        if not self.result:
            print("No results to display.")
            return

        print("-" * 29)
        print("GPA Analysis")
        print("-" * 29)

        print(f"Total students : {self.result['total_students']}")
        print(f"Average GPA : {self.result['average_gpa']}")
        print(f"Highest GPA : {self.result['max_gpa']}")
        print(f"Lowest GPA : {self.result['min_gpa']}")
        print(f"Students GPA>3.5 : {self.result['high_performers']}")

        print("-" * 29)

class ResultSaver:
    def __init__(self, result: dict, output_path: str):
        self.result = result
        self.output_path = output_path

    def save_json(self) -> None:
        """Save results to JSON file."""
        try:
            with open(self.output_path, "w", encoding="utf-8") as f:
                json.dump(self.result, f, indent=4)

            print(f"Result saved to {self.output_path}")

        except Exception as e:
            print(f"Error saving file: {e}")

def main():
    fm = FileManager(INPUT_FILE)

    if not fm.check_file():
        print("Stopping program.")
        return

    fm.ensure_output_folder()

    dl = DataLoader(INPUT_FILE)
    students = dl.load()

    if not students:
        print("No data loaded. Stopping.")
        return

    dl.preview()

    analyser = DataAnalyser(students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, OUTPUT_FILE)
    saver.save_json()


if __name__ == "__main__":
    main()