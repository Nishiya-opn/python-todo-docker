from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def index():
    html_tasks = ""
    for i, task in enumerate(tasks):
        status = "✔️" if task["done"] else "❌"
        style = "text-decoration: line-through;" if task["done"] else ""
        
        html_tasks += f"""
        <div class="task">
            <span style="{style}">{task['text']}</span>
            <div>
                <a href="/complete/{i}">✅</a>
                <a href="/delete/{i}">🗑️</a>
            </div>
        </div>
        """

    return f"""
    <html>
    <head>
        <title>To-Do App</title>
        <style>
            body {{
                font-family: Arial;
                background: #f0f8ff;
                text-align: center;
            }}
            h1 {{
                color: #333;
            }}
            .box {{
                background: white;
                padding: 20px;
                width: 300px;
                margin: auto;
                border-radius: 15px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }}
            input {{
                padding: 8px;
                width: 70%;
                border-radius: 5px;
                border: 1px solid #ccc;
            }}
            button {{
                padding: 8px;
                border: none;
                background: #4CAF50;
                color: white;
                border-radius: 5px;
            }}
            .task {{
                display: flex;
                justify-content: space-between;
                background: #e6f2ff;
                margin: 10px 0;
                padding: 10px;
                border-radius: 10px;
            }}
            a {{
                text-decoration: none;
                margin-left: 5px;
            }}
        </style>
    </head>
    <body>
        <h1>🌸 To-Do List 🌸</h1>
        <div class="box">
            <form method="POST" action="/add">
                <input name="task" placeholder="Enter task...">
                <button>Add</button>
            </form>
            {html_tasks}
        </div>
    </body>
    </html>
    """

@app.route('/add', methods=['POST'])
def add():
    tasks.append({"text": request.form['task'], "done": False})
    return redirect('/')

@app.route('/delete/<int:i>')
def delete(i):
    tasks.pop(i)
    return redirect('/')

@app.route('/complete/<int:i>')
def complete(i):
    tasks[i]["done"] = True
    return redirect('/')

app.run(host="0.0.0.0", port=5000)