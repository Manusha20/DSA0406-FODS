import numpy as np

# Create a 4x4 matrix of student marks
student_scores = np.array([
    [85, 90, 78, 88],
    [75, 80, 85, 70],
    [90, 95, 88, 92],
    [80, 85, 90, 75]
])
subjects = ["Math", "Science", "English", "History"]
subject_avg = np.mean(student_scores, axis=0)
for i in range(len(subjects)):
    print(subjects[i], "Average:", subject_avg[i])
highest_index = np.argmax(subject_avg)
print("Highest Average Subject:", subjects[highest_index])
print("Highest Average Score:", subject_avg[highest_index])
