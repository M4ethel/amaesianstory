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
    """},

    {"title": "Page 3", "content": """You like posts as you scroll, sometimes going back up to take back your like when you feel you didn’t make the right decision. If your dominant hand grew sore, you’d switch to the other one, offering them an equal amount of charge time. 
     
Of course you never would do as much as “posting”, because there just isn’t a lot to say about yourself.
 
    """},

     {"title": "Page 4", "content": """You once tried documenting your performance at a hobby you don’t remember having, but it might not have worked out too well, so that idea flew through the nearest window.
      
       It still soars around your bathroom window, next to the mirror, from time to time though. 
       
    Regardless, it is far more amusing to vicariously enjoy it through a rigorous daily analysis of your favorite pages.

    """},
    {"title": "Page 5", "content": """When describing this mundane quotidian routine, it may not seem like going out is ever part of it,
      but it's only because, more often than not, the most enjoyable moments take place in the subway. Where you can finally wear your headphones and observe the world through the window, wondering about the lives of everyone passing by. 
     
Except for the times you render your day as depressing by forgetting to charge them.

    """},

    {"title": "Page 6", "content": """As your music plays and reaches its sequential peak of absolute genius playlist-crafting, an aggravating voice giving out the name of your station robotically ruins the fun,
     
    only delaying your 80s-obscure-garage-acid-punk-rock induced tinnitus"""},

    {"title": "Page 7", "content": """You also force yourself to go out on days you don’t particularly want to, mechanically moving your right foot up and bringing it down to lift its opposite all the way to the park. 
     
     They say it’s good to take walks, when you don’t feel so good about the big Everything. 
     But it continually serves as a reminder that wherever you go, there you are. 
    """},

    {"title": "Page 8", "content": """At the end of the day, an outdated monitor will always be waiting for you, 
     
     and unlike a metro card, throwing yourself into niche earthman discourse is low-cost, high-reward.
     
     You often think about the inevitable collapse of capitalism."""},

     {"title": "Page 9", "content": """ Today, it is still Sunday, and something unusual happened as you went to the messenger. Your camera randomly opened. Your heart skipped a beat as you quickly closed it, which could say a lot more about you than you might like to know.
      
       Anyway, muscle memory makes you quickly pick back up your pace, 
      
      opening the messenger, to opening new posts, to checking your page."""},

      {"title": "Page 9", "content": """ Does your page look different?"""},

      {"title": "Page 10", "content": """ Now, whoever’s running this surely has fun with details. It never goes unnoticed, but you’re pretty sure no one would stop using the site if it underwent earth shattering changes. Well at least you wouldn’t."""},

     {"title": "Page 11", "content": """A while back, you were prompted to answer a personality test. You found the mechanic intriguing, and having results at the end of a series of oddly specific questions is hamster fuel, makes you feel like spinning in the little red wheel thingy. And you even get a nice badge for it. So much dopamine."""},


     {"title": "Page 12", "content": """But when looking at the page, with the badge, you get the flummoxing and unshakeable feeling that something changed, yet it is impossible to grasp. You decide to pretend to go back to your usual activities, only to straight off go back as if to catch a ghost. And YES, you were not crazy something DID change ! There is a brand new, state of the art, shiny button and NOTHING calls for your attention like a polished button. There’s an arrow next to it saying “you should totally click on it”. And oh, have no fear, developer, you were going to click on it alright. """},




    {"title": "Page 13", "content": """You feel your eyes opening so wide you could almost see the shine in your irises reflecting on the screen, your vision pulsing and pulling at your nerves. You wonder if you’re the first to have ever seen this. Are you the first ? Do you want to be the first ? Do you recall ever being the first ? Is the mouse growing resistance or are you having a hard time clicking on this ???????"""},

    {"title": "Page 14", "content": """ A chatroom opens. """},


]

@app.route('/')
def home():
    return render_template('maesian.html.jinja', pages= pages)
if __name__ == '__main__':
    app.run(debug=True)



