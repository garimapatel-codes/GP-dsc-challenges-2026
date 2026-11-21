"""Week 0: Python Fundamentals Bootcamp — Beginner Practice Tasks."""

import csv
import json
from typing import Dict, List, Tuple, Any


def evaluate_attendance_status(attended: int, total: int) -> str:
    """Return 'ELIGIBLE' (>=75%), 'WARNING' (65% to <75%), or 'SHORTAGE' (<65%).

    If total <= 0, return 'NO_SESSIONS'.
    """
    if total<= 0:
        return "NO_SESSIONS"
    percent = (attended/total)*100
    if percent >= 75:
        return "ELIGIBLE"
    elif percent >= 65:
        return "WARNING"
    else:
        return "SHORTAGE"
    
    # TODO: Implement conditional attendance check - done
    raise NotImplementedError("Task 1a: Implement evaluate_attendance_status")


def safe_parse_float(raw_value: Any, default: float = 0.0) -> float:
    """Convert raw_value to float safely using try/except. Return default on failure."""
    try:
        return float(raw_value)
    except (ValueError, TypeError):
        return default
    # TODO: Handle ValueError / TypeError cleanly
    raise NotImplementedError("Task 1b: Implement safe_parse_float")
           

def analyze_pod_scores(records: List[Tuple[str, str, float]]) -> Dict[str, Any]:
    """Analyze (usn, pod_name, score) tuples using sets, dicts, and comprehensions.

    Returns a dictionary with keys:
      - 'unique_student_count': int (number of unique USNs via set)
      - 'high_scorers': List[str] (USNs with score >= 80 using a list comprehension)
      - 'pod_averages': Dict[str, float] (average score per pod rounded to 2 decimals)
    """
    unique_students = set()
    for record in records:
        unique_students.add(record[0])
    unique_student_count = len(unique_students)

    high_scorers = [record[0] for record in records if record[2] >= 80]

    pod_scores = {}
    for record in records:
        pod_name = record[1]
        score = record[2]
        if pod_name not in pod_scores:
            pod_scores[pod_name] = []
        pod_scores[pod_name].append(score)

    pod_averages = {}
    for pod_name in pod_scores:
        scores = pod_scores[pod_name]
        pod_averages[pod_name] = round(sum(scores) / len(scores), 2)

    return{
        'unique_student_count': unique_student_count,
        'high_scorers': high_scorers,
        'pod_averages': pod_averages
    }
    # TODO: Implement set deduplication, list comprehension filtering, and dict grouping
    raise NotImplementedError("Task 2: Implement analyze_pod_scores")


def summarize_csv_to_json(csv_path: str, json_path: str) -> Dict[str, Any]:
    """Read cohort CSV using built-in csv module and export summary JSON.

    Summary dictionary must contain:
      - 'total_students': int
      - 'branches': List[str] (sorted unique branch codes)
      - 'average_score': float (rounded to 2 decimals)
    """
    branch = set() #unique list
    total_students = 0
    total_score = 0.0
    with open(csv_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            total_students += 1
            branch.add(row['branch'])
            total_score += safe_parse_float(row['score'], default=0.0)

    if total_students > 0:
        average_score = round(total_score / total_students, 2)
    else:
        average_score = 0.0

    summary = {
        'total_students': total_students,
        'branches': sorted(branch),
        'average_score': average_score,
    }

    with open(json_path, mode='w', encoding='utf-8') as jsonfile:
        json.dump(summary, jsonfile, indent=4)

    return summary

    # TODO: Use `with open(...)`, `csv.DictReader`, and `json.dump`
    raise NotImplementedError("Task 3: Implement summarize_csv_to_json")


class StudentRecord:
    """Tracks weekly evaluation scores for a single DSC recruit."""

    def __init__(self, usn: str, name: str):
        """Initialize record with uppercase USN, name, and empty scores list."""
        self.usn = usn.upper()
        self.name = name
        self.scores = []
        # TODO: Store self.usn, self.name, self.scores = []
        # raise NotImplementedError("Task 4: Initialize StudentRecord") - commented because the function doesnt return

    def add_score(self, score: float) -> None:
        """Append a score (must be between 0 and 100; raise ValueError otherwise)."""
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100.")
        self.scores.append(score)

        # TODO: Validate range and append to self.scores
        # raise NotImplementedError("Task 4: Implement add_score") - commented because the function doesnt return

    def average(self) -> float:
        """Return average score rounded to 2 decimals, or 0.0 if no scores exist."""
        if not self.scores:
            return 0.0
        return round(sum(self.scores) / len(self.scores), 2)
        # TODO: Compute average safely
        raise NotImplementedError("Task 4: Implement average")

    def is_passing(self, threshold: float = 50.0) -> bool:
        """Return True if average() >= threshold, else False."""
        return self.average() >= threshold
        # TODO: Implement threshold check
        raise NotImplementedError("Task 4: Implement is_passing")
