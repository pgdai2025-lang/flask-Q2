from flask import Flask, render_template_string

app = Flask(__name__)

# Portfolio Template (HTML/CSS)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Alpesh Gupta | Portfolio</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; max-width: 800px; margin: auto; padding: 20px; background-color: #f4f4f4; }
        header { background: #2c3e50; color: white; padding: 2rem; text-align: center; border-radius: 8px; }
        .section { background: white; padding: 20px; margin-top: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        h2 { color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 5px; }
        .skill-tag { display: inline-block; background: #3498db; color: white; padding: 5px 12px; margin: 5px; border-radius: 20px; font-size: 0.9em; }
        .contact { margin-top: 10px; font-size: 0.9em; }
        a { color: #ecf0f1; text-decoration: none; }
    </style>
</head>
<body>
    <header>
        <h1>Alpesh Gupta</h1>
        <p>Computer Science & Engineering Graduate</p>
        <div class="contact">
             📧 alpeshgupta01@gmail.com | 📞 +91-8239990380<br>
             <a href="https://linkedin.com/in/alpeshgupta01/">LinkedIn Profile</a>
        </div>
    </header>

    <div class="section">
        <h2>Career Objective</h2>
        <p>As a passionate engineering graduate, eager to apply skills to real-world challenges. Seeking an opportunity in a respected organization to contribute to innovative projects and grow expertise.</p>
    </div>

    <div class="section">
        <h2>Technical Skills</h2>
        <div>
            <span class="skill-tag">Python</span><span class="skill-tag">C++</span>
            <span class="skill-tag">SQL</span><span class="skill-tag">Javascript</span>
            <span class="skill-tag">Machine Learning</span><span class="skill-tag">Deep Learning</span>
            <span class="skill-tag">TensorFlow</span><span class="skill-tag">OpenCV</span>
        </div>
    </div>

    <div class="section">
        <h2>Top Projects</h2>
        <h3>Self-Driving Car</h3>
        <p>Developed a prototype using Python and ML algorithms. Implemented object detection and lane-keeping using OpenCV and TensorFlow.</p>
        <h3>Mental Fitness Tracker</h3>
        <p>AI-driven app to monitor mood patterns and stress levels using data analytics and personalized exercises.</p>
    </div>

    <div class="section">
        <h2>Education</h2>
        <p><strong>B.Tech in Computer Science and Engineering</strong> (CGPA: 8.72)<br>
        Swami Keshvanand Institute of Technology (SKIT), Jaipur (2020-2024)</p>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)
    
@app.route('/favicon.ico')
def favicon():
    return '', 204 # '204 No Content' tells the browser it's fine but there is no icon.

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
