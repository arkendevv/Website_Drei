from flask import Flask, render_template, request, redirect, url_for, flash
import math

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # For flash messages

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
