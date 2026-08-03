from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Mock data for demonstration
PROJECTS = [
    {"id": 1, "title": "Flask Dashboard", "status": "Active", "progress": 85},
    {"id": 2, "title": "API Gateway Integration", "status": "In Progress", "progress": 40},
    {"id": 3, "title": "User Authentication UI", "status": "Completed", "progress": 100},
]

@app.route('/')
def home():
    # Pass project stats and list directly to the HTML template
    stats = {
        "total": len(PROJECTS),
        "completed": sum(1 for p in PROJECTS if p['status'] == 'Completed'),
        "active": sum(1 for p in PROJECTS if p['status'] != 'Completed'),
    }
    return render_template('index.html', projects=PROJECTS, stats=stats)

@app.route('/add-project', methods=['POST'])
def add_project():
    title = request.form.get('title')
    if title:
        new_project = {
            "id": len(PROJECTS) + 1,
            "title": title,
            "status": "In Progress",
            "progress": 10
        }
        PROJECTS.append(new_project)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)