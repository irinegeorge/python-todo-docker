from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

tasks = []

HTML = """
<h2>To-Do List</h2>
<form method="POST" action="/add">
    <input type="text" name="task" required>
    <button>Add</button>
</form>

<ul>
{% for task in tasks %}
<li>{{task}} <a href="/delete/{{loop.index0}}">Delete</a></li>
{% endfor %}
</ul>
"""

@app.route('/')
def home():
    return render_template_string(HTML, tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    tasks.append(request.form.get('task'))
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    tasks.pop(index)
    return redirect('/')

app.run(host='0.0.0.0', port=5000)