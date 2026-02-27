# Simple AI Resume Analyzer (Beginner Version)

# Career skills database
cybersecurity_skills = ["networking", "linux", "security", "python", "wireshark", "nmap"]
data_science_skills = ["python", "statistics", "machine learning", "data", "numpy", "pandas"]
web_dev_skills = ["html", "css", "javascript", "web", "frontend", "backend"]
software_dev_skills = ["python", "java", "c++", "algorithms", "git", "debugging"]

# Function to count matching skills
def calculate_score(user_text, skills_list):
    count = 0
    for skill in skills_list:
        if skill in user_text:
            count += 1
    score = (count / len(skills_list)) * 100
    return score, count, len(skills_list)

# Main program
print("\n===== Simple Resume Analyzer =====\n")

print("Paste your resume text below (Press ENTER twice when finished):")

lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

resume_text = " ".join(lines).lower()

if resume_text == "":
    print("No resume entered. Program exiting.")
    exit()

# Calculate scores
cyber_score, c_match, c_total = calculate_score(resume_text, cybersecurity_skills)
data_score, d_match, d_total = calculate_score(resume_text, data_science_skills)
web_score, w_match, w_total = calculate_score(resume_text, web_dev_skills)
soft_score, s_match, s_total = calculate_score(resume_text, software_dev_skills)

# Show results
print("\n===== Analysis Result =====\n")

print("Cybersecurity Score:", round(cyber_score, 2), "%  (", c_match, "/", c_total, "skills matched )")
print("Data Science Score:", round(data_score, 2), "%  (", d_match, "/", d_total, "skills matched )")
print("Web Development Score:", round(web_score, 2), "%  (", w_match, "/", w_total, "skills matched )")
print("Software Development Score:", round(soft_score, 2), "%  (", s_match, "/", s_total, "skills matched )")

# Find best career
scores = {
    "Cybersecurity Analyst": cyber_score,
    "Data Scientist": data_score,
    "Web Developer": web_score,
    "Software Developer": soft_score
}

best_career = max(scores, key=scores.get)
best_score = scores[best_career]

print("\n>>> Recommended Career:", best_career)
print(">>> Resume Strength:", round(best_score, 2), "%")

# Simple suggestion
if best_score < 40:
    print(">>> Suggestion: Add more skills to improve your resume.")
elif best_score < 70:
    print(">>> Suggestion: Good resume, but can be better.")
else:
    print(">>> Excellent resume for this career!")

print("\nProgram Finished.")
