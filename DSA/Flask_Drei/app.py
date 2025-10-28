from flask import Flask, render_template, request, redirect, url_for, flash
import math
import re 

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # For flash messages

# Shunting Yard Algorithm Implementation
def get_precedence(operator):
    """Get precedence of operators for Shunting Yard Algorithm"""
    precedence = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '^': 3,
        '%': 2
    }
    return precedence.get(operator, 0)

def is_operator(char):
    """Check if character is an operator"""
    return char in ['+', '-', '*', '/', '^', '%']

def is_operand(char):
    """Check if character is an operand (letter, digit, or variable)"""
    return char.isalnum() or char.isalpha()

def infix_to_postfix(infix_expression):
    """
    Convert infix expression to postfix using Shunting Yard Algorithm
    
    Args:
        infix_expression (str): The infix expression to convert
        
    Returns:
        str: The postfix expression
    """
    # Remove spaces and handle multi-character tokens
    infix = infix_expression.replace(' ', '')
    
    # Stack for operators
    operator_stack = []
    # List for output
    output = []
    
    i = 0
    while i < len(infix):
        char = infix[i]
        
        # If character is an operand, add to output
        if is_operand(char):
            # Handle multi-character operands (like variables or numbers)
            operand = char
            j = i + 1
            while j < len(infix) and is_operand(infix[j]):
                operand += infix[j]
                j += 1
            output.append(operand)
            i = j
            continue
        
        # If character is '(', push to stack
        elif char == '(':
            operator_stack.append(char)
        
        # If character is ')', pop until '('
        elif char == ')':
            while operator_stack and operator_stack[-1] != '(':
                output.append(operator_stack.pop())
            if operator_stack and operator_stack[-1] == '(':
                operator_stack.pop()  # Remove '(' from stack
        
        # If character is an operator
        elif is_operator(char):
            # Handle unary minus (negative numbers)
            if char == '-' and (i == 0 or infix[i-1] == '(' or is_operator(infix[i-1])):
                # This is a unary minus, treat as part of the next operand
                i += 1
                if i < len(infix) and is_operand(infix[i]):
                    operand = '-' + infix[i]
                    j = i + 1
                    while j < len(infix) and is_operand(infix[j]):
                        operand += infix[j]
                        j += 1
                    output.append(operand)
                    i = j
                    continue
            
            # Pop operators with higher or equal precedence
            while (operator_stack and 
                   operator_stack[-1] != '(' and 
                   get_precedence(operator_stack[-1]) >= get_precedence(char)):
                output.append(operator_stack.pop())
            
            # Push current operator to stack
            operator_stack.append(char)
        
        i += 1
    
    # Pop remaining operators from stack
    while operator_stack:
        output.append(operator_stack.pop())
    
    return ' '.join(output)

# Main Pages
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/infix-to-postfix', methods=['GET', 'POST'])
def infix_to_postfix_converter():
    result = None
    error_message = None
    
    if request.method == 'POST':
        infix_expression = request.form.get('infix_expression', '').strip()
        
        if not infix_expression:
            error_message = "Please enter an infix expression."
        else:
            try:
                result = infix_to_postfix(infix_expression)
            except Exception as e:
                error_message = f"Error processing expression: {str(e)}"
    
    return render_template('infix_to_postfix.html', 
                         result=result, 
                         error_message=error_message)

# Sector-based Pages
@app.route('/education')
def education():
    return render_template('education.html')

@app.route('/experience')
def experience():
    return render_template('experience.html')

@app.route('/skills')
def skills():
    return render_template('skills.html')

@app.route('/achievements')
def achievements():
    return render_template('achievements.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # Here you would typically save to database or send email
        flash('Thank you for your message! I\'ll get back to you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

# Keep the old routes for backward compatibility
@app.route('/profile')
def profile():
    return redirect(url_for('about'))

@app.route('/works', methods=['GET', 'POST'])
def works():
    result = None
    circle_result = None
    triangle_result = None
    error_message = None
    
    if request.method == 'POST':
        # Handle string conversion
        if 'inputString' in request.form:
            input_string = request.form.get('inputString', '')
            result = input_string.upper()
        
        # Handle circle area calculation
        elif 'radius' in request.form:
            try:
                radius = float(request.form.get('radius', 0))
                if radius > 0:
                    area = math.pi * (radius ** 2)
                    circle_result = {
                        'radius': radius,
                        'area': round(area, 4),
                        'formula': f"π × r² = π × {radius}² = {round(area, 4)}"
                    }
                else:
                    error_message = "Please enter a valid positive radius value."
            except ValueError:
                error_message = "Please enter a valid number for radius."
        
        # Handle triangle area calculation
        elif 'base' in request.form and 'height' in request.form:
            try:
                base = float(request.form.get('base', 0))
                height = float(request.form.get('height', 0))
                if base > 0 and height > 0:
                    area = 0.5 * base * height
                    triangle_result = {
                        'base': base,
                        'height': height,
                        'area': round(area, 4),
                        'formula': f"½ × base × height = ½ × {base} × {height} = {round(area, 4)}"
                    }
                else:
                    error_message = "Please enter valid positive values for both base and height."
            except ValueError:
                error_message = "Please enter valid numbers for base and height."
    
    return render_template('touppercase.html', 
                         result=result, 
                         circle_result=circle_result, 
                         triangle_result=triangle_result,
                         error_message=error_message)

if __name__ == "__main__":
    app.run(debug=True, port=2000)
