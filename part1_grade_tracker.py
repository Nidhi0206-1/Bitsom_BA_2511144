import sys
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

# raw student data from assignment
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for raw in raw_students:
    
    # 1. clean name
    clean_n = raw["name"].strip().title()
    
    # roll string to int
    r_num = int(raw["roll"])
    
    # splitting marks and converting to intergers
    marks_str_list = raw["marks_str"].split(", ")
    m_list = []
    for m in marks_str_list:
        m_list.append(int(m))
        
    student_dict = {
        "name": clean_n,
        "roll": r_num,
        "marks": m_list
    }
    
    cleaned_students.append(student_dict)
    
    # checking validity of the name
    valid_flag = True
    for w in clean_n.split():
        if not w.isalpha():
            valid_flag = False
            
    if valid_flag == True:
        status_text = "✓ Valid name"
    else:
        status_text = "✗ Invalid name"
        
    print(f"{clean_n} - {status_text}")
    
    # profile card
    print("================================")
    print(f"Student : {clean_n}")
    print(f"Roll No : {r_num}")
    print(f"Marks   : {m_list}")
    print("================================")
    print()

print("--- Print specific name cases for roll 103 ---")
for s in cleaned_students:
    if s["roll"] == 103:
        print("UPPERCASE: " + s['name'].upper())
        print("lowercase: " + s['name'].lower())
        break


print("\n\n------------------------------------------------")
print("Task 2: Marks Analysis Using Loops & Conditionals")
print("------------------------------------------------\n")

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

print(f"Marks Analysis for {student_name}:")

for i in range(len(subjects)):
    subj = subjects[i]
    m = marks[i]
    
    if m >= 90:
        grd = "A+"
    elif m >= 80:
        grd = "A"
    elif m >= 70:
        grd = "B"
    elif m >= 60:
        grd = "C"
    else:
        grd = "F"
        
    print(f"{subj}: {m} (Grade: {grd})")

# metrics
total_m = sum(marks)
avg_m = total_m / len(marks)
avg_m = round(avg_m, 2)

# finding max and min visually by index
max_val = max(marks)
idx_max = marks.index(max_val)
best_sub = subjects[idx_max]

min_val = min(marks)
idx_min = marks.index(min_val)
worst_sub = subjects[idx_min]


print("\n--- Summary ---")
print(f"Total marks: {total_m}")
print(f"Average marks: {avg_m}")
print(f"Highest scoring subject: {best_sub} ({max_val})")
print(f"Lowest scoring subject: {worst_sub} ({min_val})")


print("\n--- Interactive Marks Entry System ---")
print("Enter new subjects and their marks. Type 'done' as the subject name to finish.")

added_count = 0
while True:
    new_sub = input("Enter subject name (or 'done' to stop): ").strip()
    if new_sub.lower() == "done":
        break
        
    new_m_str = input(f"Enter marks for {new_sub} (0-100): ").strip()
    
    try:
        new_val = int(new_m_str)
        if new_val >= 0 and new_val <= 100:
            subjects.append(new_sub)
            marks.append(new_val)
            added_count += 1
            print(f"✓ Added {new_sub} with {new_val} marks.")
        else:
            print("Warning: Marks must be between 0 and 100. Entry not added.")
    except Exception:
        print("Warning: Invalid input. Marks must be a number. Entry not added.")


print("\n--- Final Summary ---")
print(f"New subjects added: {added_count}")
if len(marks) > 0:
    new_avg = sum(marks) / len(marks)
    new_avg = round(new_avg, 2)
    print(f"Updated average marks: {new_avg}")


print("\n\n==================================================")
print("Task 3: Class Performance Summary")
print("==================================================\n")

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]


print("Name              | Average | Status")
print("----------------------------------------")

pass_cnt = 0
fail_cnt = 0
sum_avgs = 0

top_student = ""
top_avg = -1

for person in class_data:
    p_name = person[0]
    p_marks = person[1]
    
    calc_avg = sum(p_marks) / len(p_marks)
    
    if calc_avg >= 60:
        res = "Pass"
        pass_cnt += 1
    else:
        res = "Fail"
        fail_cnt += 1
        
    sum_avgs += calc_avg
    
    if calc_avg > top_avg:
        top_avg = calc_avg
        top_student = p_name
        
    # using ljust and basic string method to look less robotic
    name_padded = p_name.ljust(17, " ")
    avg_str = str(round(calc_avg, 2)).center(7, " ")
    print(f"{name_padded} | {avg_str} | {res}")

final_class_avg = round(sum_avgs / len(class_data), 2)

print(f"\nNumber of students who passed: {pass_cnt}")
print(f"Number of students who failed: {fail_cnt}")
print(f"Class topper: {top_student} ({round(top_avg, 2)})")
print(f"Class average: {final_class_avg}")


print("\n\n==================================================")
print("Task 4: String Manipulation Utility")
print("==================================================\n")

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

clean_essay = essay.strip()
print("1. Cleaned Essay:")
print(clean_essay)
print()

title_case_essay = clean_essay.title()
print("2. Title Case:")
print(title_case_essay)
print()

# count python
p_count = clean_essay.lower().count("python")
print(f"3. Occurrences of 'python': {p_count}")
print()

# replace
rep_essay = clean_essay.replace("python", "Python 🐍")
print("4. Replaced 'python':")
print(rep_essay)
print()

# split by dot space
sentences = clean_essay.split(". ")
print("5. Sentences List:")
print(sentences)
print()

print("6. Numbered Sentences:")
counter = 1
for s in sentences:
    s = s.strip()
    if s.endswith(".") == False:
        s = s + "."
    print(f"{counter}. {s}")
    counter += 1

print("\n-----------------------------------------------------------")
print("All Tasks Completed Successfully!")
print("-----------------------------------------------------------")
