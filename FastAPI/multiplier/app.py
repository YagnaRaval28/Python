from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Multiplication Table</title>
</head>
<body>
    <h2>Multiplication Table Generator</h2>

    <form method="post">
        <label>Enter a number:</label>
        <input type="number" name="number" required>
        <button type="submit">Generate</button>
    </form>

    {table_section}
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
def read_form():
    return HTML_TEMPLATE.format(table_section="")

@app.post("/", response_class=HTMLResponse)
def generate_table(number: int = Form(...)):
    table = ""
    for i in range(1, 11):
        table += f"<li>{number} x {i} = {number * i}</li>"

    table_section = f"""
    <h3>Table of {number}</h3>
    <ul>
        {table}
    </ul>
    """

    return HTML_TEMPLATE.format(table_section=table_section)
