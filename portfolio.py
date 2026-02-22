import streamlit as st

st.set_page_config(page_title="Poornima Portfolio", layout="wide")

# ---------------- GLOBAL STYLE ----------------
st.markdown("""
<style>

body {
    background-color: #f6f7fb;
}

.hero {
    background: linear-gradient(135deg, #c7d2fe, #bae6fd);
    padding: 50px;
    border-radius: 25px;
    margin-bottom: 35px;
    text-align: center;
}

.hero h1 {
    margin-bottom: 10px;
}

.section-card {
    background: white;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.05);
    margin-bottom: 30px;
    transition: all 0.3s ease;
}

.section-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 15px 40px rgba(0,0,0,0.08);
}

.section-title {
    font-size: 26px;
    font-weight: 600;
    margin-bottom: 20px;
    color: #374151;
}

.skill-pill {
    display: inline-block;
    background: #eef2ff;
    color: #3730a3;
    padding: 10px 18px;
    border-radius: 25px;
    margin: 6px;
    font-weight: 500;
}

.timeline {
    border-left: 4px solid #c7d2fe;
    padding-left: 20px;
    margin-bottom: 15px;
}

.project-card {
    background: #f9fafb;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
    border: 1px solid #e5e7eb;
    transition: 0.3s ease;
}

.project-card:hover {
    background: #eef2ff;
}

.cert-badge {
    display: inline-block;
    background: #dbeafe;
    padding: 10px 16px;
    border-radius: 12px;
    margin: 6px;
    font-weight: 500;
}

.footer {
    text-align: center;
    color: #6b7280;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown("""
<div class="hero">
<h1>Vipparthi Poornima</h1>
<p>Computer Science Undergraduate • Developer • UI/UX Enthusiast</p>
<p>📍 Hyderabad | 📧 poornimavipparthi590@gmail.com | 📞 9515703489</p>
</div>
""", unsafe_allow_html=True)

# ---------------- ABOUT ----------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">About Me</div>', unsafe_allow_html=True)
st.write("""
I am a Computer Science undergraduate graduating in 2026 with hands-on experience in 
web development, mobile app development, and UI/UX design. I enjoy breaking down 
complex problems into structured solutions and building real-world applications.
""")
st.markdown('</div>', unsafe_allow_html=True)

# ---------------- SKILLS ----------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Skills</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

def skill_box(text):
    st.markdown(
        f"""
        <div style="
            background:#eef2ff;
            padding:18px;
            border-radius:14px;
            text-align:center;
            font-weight:600;
            margin-bottom:12px;
            color:#3730a3;
        ">
        {text}
        </div>
        """,
        unsafe_allow_html=True
    )

with col1:
    skill_box("Java")
    skill_box("Python")
    skill_box("C")

with col2:
    skill_box("HTML")
    skill_box("CSS")
    skill_box("JavaScript")

with col3:
    skill_box("Node.js")
    skill_box("Flutter")
    skill_box("Figma")

with col4:
    skill_box("Firebase")
    skill_box("MongoDB")
    skill_box("Git & GitHub")

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- EXPERIENCE ----------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Experience</div>', unsafe_allow_html=True)

def experience_card(role, company, time, points):
    st.markdown(f"""
    <div style="
        border-left:4px solid #c7d2fe;
        padding-left:18px;
        margin-bottom:22px;
    ">
        <b>{role}</b> — {company}<br>
        <span style="color:#6b7280;font-size:14px;">{time}</span><br>
        <ul style="margin-top:8px;">
            {''.join([f'<li>{p}</li>' for p in points])}
        </ul>
    </div>
    """, unsafe_allow_html=True)

experience_card(
    "Web Development Intern",
    "Codveda Technologies",
    "Aug 2025 – Sep 2025",
    [
        "Built responsive UI components for web applications",
        "Resolved frontend bugs and improved usability",
        "Collaborated using Git in a team environment"
    ]
)

experience_card(
    "AI-ML Virtual Intern",
    "Virtual Program",
    "Apr 2025 – Jun 2025",
    [
        "Worked with Python for machine learning fundamentals",
        "Cleaned and processed datasets for model training",
        "Practiced structured problem-solving approaches"
    ]
)

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- PROJECTS ----------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Projects</div>', unsafe_allow_html=True)

st.markdown("""
<div class="project-card">
<b>SMARTBudget – Personal Finance Tracker</b><br>
• Designed UI flows using Figma<br>
• Built Flutter app with Firebase authentication<br>
• Implemented expense tracking and summaries
</div>

<div class="project-card">
<b>WaveToPlay – AI Gesture Music Controller</b><br>
• Built real-time gesture recognition using OpenCV<br>
• Improved recognition accuracy through testing
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- CERTIFICATIONS ----------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Certifications</div>', unsafe_allow_html=True)

certs = [
    "AWS Academy – ML Foundations",
    "Wipro TalentNext – Java Full Stack",
    "Cisco – C Programming",
    "Cambridge English – B2 Level"
]

for c in certs:
    st.markdown(f'<span class="cert-badge">{c}</span>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
GitHub: github.com/Poornima1029 | LinkedIn: linkedin.com/in/poornima-vipparthi
</div>
""", unsafe_allow_html=True)