from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    extra = ""
    expression = ""

    if request.method == "POST":
        a = int(request.form["num1"])
        b = int(request.form["num2"])
        op = request.form["operation"]

        if op == "+":
            result = a + b

        elif op == "-":
            result = a - b

        elif op == "x":
            result = a * b

        elif op == "%":
            if b != 0:
                result = a / b
                extra = f"Quotient = {a//b} | Remainder = {a%b}"
            else:
                result = "Cannot divide by zero"

        else:
            result = "Invalid Operation"

        # Create expression line
        if op == "%":
            symbol = "/"
        else:
            symbol = op

        expression = f"{a} {symbol} {b} = {result}"

    return render_template(
        "index.html",
        result=result,
        extra=extra,
        expression=expression
    )

if __name__ == "__main__":
    app.run(debug=True)

"""
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    extra = ""

    if request.method == "POST":
        a = int(request.form["num1"])
        b = int(request.form["num2"])
        op = request.form["operation"]

        if op == "+":
            result = a + b

        elif op == "-":
            result = a - b

        elif op == "x":
            result = a * b

        elif op == "%":
            if b != 0:
                result = a / b
                extra = f"Quotient = {a//b} | Remainder = {a%b}"
            else:
                result = "Cannot divide by zero"

        else:
            result = "Invalid Operation"

    return render_template("index.html", result=result, extra=extra)

if __name__ == "__main__":
    app.run(debug=True)


a = int(input("Enter 1st number : "))
b = int(input("Enter 2nd number : "))
print("add = '+' ; sub = '-' ; mul = 'x' ; div = '%'")
op = input("Enter operion symbol : ")

if(op == "+"):
    print(a+b)
elif(op == "-"):
    print(a-b)
elif(op == "x"):
    print(a*b)
elif(op == "%"):
    print(a/b)
    print("q=",a//b,": r",a%b)
else:
    print("Invalid Operation")
"""

