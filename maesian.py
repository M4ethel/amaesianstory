from flask import Flask, render_template

app = Flask(__name__)
pages = [
    {"title": None, "content": None},
    {"title": "Page 1", "content": """In the beginning, the Universe was created. Some people noticed. Most didn't. A few complained. And here you are as a consequence of this natural disaster. 
    
     
     The Earth has spun a few times, yet you haven't found anything that doesn't make your life feel like a constant.


     
     Today is Sunday, and just like every other "-day" that sounds like the name of a planet, you practiced your usual bed, to desk chair, to turning on your computer, maneuver. Counting every movement between every step, as to avoid disturbing your internal system. 


     
     You considered purchasing a laptop to reduce the motion in your routine. 


     """},

    {"title": "Page 2", "content": """A few days ago, or something, you found a messenger website.
     
    It has an oddly last-decade retro interface despite its recent creation, but it has been just enough to completely captivate your attention.
     
      You enjoy staying on it as the sun goes down and rises up again, talking to a few friends you have never met and reading opinions from like-minded people about your favorite piece of media. Webwide, those users so akin to you call themselves “Earthmans”, not “Earthmen”. 
     

     
      They thought it was far more distinctive, against the current, and sarcastically hilarious to fly in the face of the All Mighty Grammar Rules.
    """}
]

@app.route('/')
def home():
    return render_template('maesian.html.jinja', pages= pages)
if __name__ == '__main__':
    app.run(debug=True)



