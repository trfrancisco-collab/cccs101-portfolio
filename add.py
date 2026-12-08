from pathlib import Path
from html import escape
import re

img = Path("assets/images")

def card(title, meta, evidence, did, learned):
    return f"""                <article class="card">
                    <h3>{title}</h3>
                    <p class="artifact-meta">{meta}</p>
{evidence}
                    <p><strong>What I did:</strong> {did}</p>
                    <p><strong>What I learned:</strong> {learned}</p>
                </article>"""

def code(file, label):
    text = escape((img / file).read_text().strip(), quote=False)
    return f'<pre tabindex="0" role="region" aria-label="{label}"><code>{text}</code></pre>'

def figure(file, h, alt, caption):
    assert (img / file).exists(), file + " is missing"
    return f"""                    <figure>
                        <img src="assets/images/{file}" width="800" height="{h}" alt="{alt}">
                        <figcaption>{caption} <a href="assets/images/{file}">Open full-size image of the {title_of[file]}</a></figcaption>
                    </figure>"""

title_of = {"clearance-flowchart.webp": "clearance flowchart", "attendance-flowchart.webp": "attendance flowchart"}

cards = [
 card("CCS CSC and JPCS Fee Payment and Clearance Pseudocode",
      "Source: CCS Fee Payment Activity | Type: Pseudocode | Skills: If-Else Logic, Basic Math, Clearance Rules",
      code("fee-clearance-pseudocode.txt", "Fee payment pseudocode"),
      "I wrote a pseudocode that computes the 75.00 PHP fee per semester for CCS CSC and JPCS. It lets the student pay for one semester or the whole school year, computes any balance, and shows separate receipts for each group.",
      "I learned that checking each group and each semester separately prevents signing a student's clearance when they only paid for half the school year."),
 card("Student Clearance and Enrollment Flowchart",
      "Source: Clearance &amp; Enrollment Activity | Type: Flowchart | Skills: Decision Making, Step-by-Step Flow",
      figure("clearance-flowchart.webp", 1245, "Flowchart that inputs student information, then checks in order whether the student passed the semester, completed subjects and documents, and paid CSC and JPCS fees. Any No holds clearance and blocks enrollment. If all are Yes, clearance is signed and enrollment approved. The status is then displayed.", "How a student gets cleared to enroll."),
      "I made a flowchart that checks if a student passed the semester, submitted all required documents, and paid their CCS CSC and JPCS fees before signing their clearance and approving enrollment.",
      "I learned that checking grades and missing documents first makes it easy to spot problems early before checking payments."),
 card("Hands-On Exercises Grading and Late Penalty Pseudocode",
      "Source: Hands-On Activity Grading | Type: Pseudocode | Skills: Rubric Scoring, If-Else Conditions, Score Calculation",
      code("grading-penalty-pseudocode.txt", "Grading pseudocode"),
      "I made a 100-point grading rubric for hands-on coding exercises and wrote pseudocode to check if the work was passed on time. If it is late, the program deducts 10 points for 1 day late, 20 points for 2 days late, and 25 points for up to 1 week late.",
      "I learned that using a clear rubric and set late deductions keeps grading fair and easy to follow for every student."),
 card("Class Attendance, Final Exam Eligibility, and Semester Grade Flowchart",
      "Source: Attendance &amp; Grade Checker Activity | Type: Flowchart | Skills: Decision Branches, Rate Math, Grade Computation",
      figure("attendance-flowchart.webp", 2353, "Flowchart that computes the attendance rate. A student with the midterm done and at least 80 percent attendance is eligible for the final exam. A student who only missed the midterm follows the makeup rule. Below 80 percent requires an appeal letter, and a rejected appeal ends as not eligible. Eligible students enter three grades; if all are submitted, their average is the semester grade, otherwise the result is incomplete.", "Exam eligibility and semester grade computation."),
      "I created a flowchart that checks a student's attendance rate and midterm status. If attendance is below 80%, the student must submit an appeal letter. If only the midterm was missed, the makeup rule applies. Once all three grades are complete, it averages them to get the semester grade.",
      "I learned how to handle special cases, like requiring an approval letter for low attendance, before computing a student's semester grade."),
]

section = """<section id="computational-thinking" class="project-group">
            <h2>Computational Thinking</h2>
            <div class="cards-grid">
""" + "\n".join(cards) + """
            </div>
        </section>"""

page = Path("projects.html")
new, n = re.subn(r'<section id="computational-thinking".*?</section>', lambda m: section, page.read_text(), flags=re.S)
assert n == 1, "section not found"
page.write_text(new)

css = Path("css/style.css")
if "13. Computational" not in css.read_text():
    with css.open("a") as f:
        f.write("""
/* 13. Computational thinking cards */
pre { max-height: 20rem; overflow: auto; }
pre:focus-visible { outline: 3px solid var(--color-focus); outline-offset: 2px; }
@media (min-width: 769px) {
    #computational-thinking .card { flex-basis: 45%; }
}
""")
for t in img.glob("*-pseudocode.txt"):
    t.unlink()
print("Done: 4 artifacts added")
