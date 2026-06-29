from flask import Flask, render_template_string

app = Flask(__name__)

# Base HTML layout matching the church's royal purple and gold colors
HTML_LAYOUT = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Covenant Ministry</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 0; text-align: center; background-color: #fcf8ff; color: #333; padding-bottom: 80px; }
        
        /* Royal Purple and Gold Header styling */
        header { background-color: #3A0B52; color: white; padding: 25px 10px; border-bottom: 5px solid #D4AF37; }
        
        /* Logo design */
        .logo-container { margin-bottom: 12px; }
        .church-logo { max-width: 140px; height: auto; border-radius: 8px; border: 2px solid #D4AF37; box-shadow: 0 4px 8px rgba(0,0,0,0.2); }
        
        /* Motto Ribbon styling */
        .motto-banner { background-color: #250338; color: #D4AF37; padding: 10px; font-style: italic; font-weight: bold; font-size: 0.95em; border-bottom: 2px solid #D4AF37; letter-spacing: 0.5px; }
        
        nav { margin-top: 15px; }
        nav a { color: #D4AF37; margin: 0 15px; text-decoration: none; font-weight: bold; font-size: 1.1em; }
        nav a:hover { color: white; }
        
        .container { padding: 40px 20px; max-width: 800px; margin: auto; }
        
        /* Pastor Section Container */
        .pastor-section { background: white; padding: 30px 20px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); margin-top: 40px; border: 1px solid #E6D5EC; }
        .pastor-photo { width: 180px; height: 180px; border-radius: 50%; object-fit: cover; object-position: top; border: 4px solid #3A0B52; margin-bottom: 15px; box-shadow: 0 4px 8px rgba(0,0,0,0.15); }
        
        /* Highlight contact links */
        .contact-info a { color: #3A0B52; text-decoration: none; font-weight: bold; }
        
        footer { background-color: #250338; color: white; padding: 15px; position: fixed; bottom: 0; width: 100%; font-size: 0.9em; box-sizing: border-box; border-top: 3px solid #D4AF37; }
        h1 { margin: 5px 0; font-size: 2em; letter-spacing: 0.5px; }
        h2 { color: #3A0B52; margin-bottom: 20px; }
        h3, h4 { margin: 5px 0; }
        p { line-height: 1.6; font-size: 1.05em; }
    </style>
</head>
<body>
    <header>
        <div class="logo-container">
            <!-- PASTE YOUR LOGO IMAGE URL LINK BELOW -->
            <img src="PASTE_YOUR_UPLOADED_LOGO_IMAGE_URL_HERE" alt="Love Covenant Ministry Logo" class="church-logo">
        </div>
        <h1>Love Covenant Ministry</h1>
        <nav>
            <a href="/">Home</a> | <a href="/about">About Us</a> | <a href="/contact">Contact</a>
        </nav>
    </header>
    
    <div class="motto-banner">
        "..Raising a faithful and obedient generation willing to please God"
    </div>
    
    <div class="container">
        {{ content|safe }}
    </div>
    
    <footer>
        <p>&copy; 2026 Love Covenant Ministry. All Rights Reserved.</p>
    </footer>
</body>
</html>
"""

@app.route('/')
def home():
    page_content = """
    <h2>Welcome to Love Covenant Ministry</h2>
    <p>We are a community dedicated to spreading love, building faith, and raising up believers who live to please God. Join us as we grow together in grace, power, and covenant truth.</p>
    
    <!-- PASTOR PROFILE SECTION -->
    <div class="pastor-section">
        <!-- PASTE YOUR PASTOR IMAGE URL LINK BELOW -->
        <img src="PASTE_YOUR_UPLOADED_PASTOR_IMAGE_URL_HERE" alt="Pastor Collins E. Ohobi" class="pastor-photo">
        <h3>Our General Overseer</h3>
        <h4>Pastor Collins E. Ohobi (G.O.)</h4>
        <p>Welcome to our online home! We are thrilled to have you connect with our ministry family. It is our prayer that your heart is transformed, your faith is anchored, and you walk fully in the covenant blessings of God.</p>
    </div>
    """
    return render_template_string(HTML_LAYOUT, content=page_content)

@app.route('/about')
def about():
    page_content = """
    <h2>About Our Ministry</h2>
    <p>Love Covenant Ministry is established on the unchanging word of God. Our core purpose is captured perfectly in our divine mandate:</p>
    <p><strong>Our Motto:</strong> <em>"..Raising a faithful and obedient generation willing to please God"</em></p>
    <p>Through active fellowship, deep scriptural teaching, and vibrant worship, we cultivate an environment where souls are redeemed, lives are ordered in obedience, and families flourish in faith.</p>
    """
    return render_template_string(HTML_LAYOUT, content=page_content)

@app.route('/contact')
def contact():
    page_content = """
    <h2>Contact Us</h2>
    <p>Have questions, want to join our fellowship, or in need of counseling and prayer support? Reach out directly to the ministry team:</p>
    
    <div class="pastor-section contact-info" style="margin-top: 20px; text-align: left; max-width: 500px; margin-left: auto; margin-right: auto;">
        <p>📞 <strong>Phone Number:</strong> <a href="tel:07031329639">07031329639</a></p>
        <p>✉️ <strong>Official Email:</strong> <a href="mailto:lcministry@gmail.com">lcministry@gmail.com</a></p>
    </div>
    """
    return render_template_string(HTML_LAYOUT, content=page_content)

if __name__ == '__main__':
    app.run(debug=True)
