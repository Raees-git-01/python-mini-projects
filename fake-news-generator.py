import random

subjects = [
    "Shah Rukh Khan",
    "Salman Khan",
    "Aamir Khan",
    "Virat Kohli",
    "MS Dhoni",
    "Sachin Tendulkar",
    "Narendra Modi",
    "Joe Biden",
    "Elon Musk",
    "Bill Gates",
    "A famous Bollywood actor",
    "A well-known cricketer",
    "A senior government official",
    "A popular social media influencer",
    "A foreign tourist",
    "A mysterious businessman",
    "A local politician",
    "A school teacher",
    "A university student",
    "A tech entrepreneur",
    "A startup founder",
    "A famous singer",
    "A movie director",
    "A billionaire investor",
    "A news reporter",
    "A police officer",
    "A doctor",
    "A scientist",
    "A space researcher",
    "A famous YouTuber"
]

actions = [
    "riding a buffalo",
    "dancing happily",
    "giving a secret interview",
    "holding a press conference",
    "enjoying street food",
    "singing loudly",
    "shooting a movie scene",
    "clicking selfies",
    "making a public announcement",
    "walking confidently",
    "celebrating a private party",
    "discussing a new project",
    "launching a new product",
    "sharing an emotional speech",
    "participating in a cultural event",
    "watching a cricket match",
    "attending a secret meeting",
    "traveling without security",
    "performing yoga",
    "riding a bicycle",
    "playing traditional music",
    "reading a newspaper",
    "recording a viral video",
    "promoting a new campaign",
    "testing a new invention",
    "laughing with fans",
    "having tea with locals",
    "exploring the city",
    "wearing traditional clothes",
    "surprising everyone"
]

places = [
    "India Gate",
    "Red Fort",
    "the Taj Mahal",
    "a busy marketplace",
    "Mumbai airport",
    "Delhi railway station",
    "a five-star hotel",
    "a luxury resort",
    "a small village",
    "a shopping mall",
    "a university campus",
    "a cricket stadium",
    "a movie set",
    "a government office",
    "a public park",
    "a roadside tea stall",
    "a famous temple",
    "a historical monument",
    "a private farmhouse",
    "a conference hall",
    "a music concert",
    "a wedding ceremony",
    "a press club",
    "a metro station",
    "a beach",
    "a hill station",
    "a foreign country",
    "a secret location",
    "a charity event",
    "a luxury yacht"
]

while True:

    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)

    sentence = f"{subject} was {action} in front of {place}."
    print(sentence)

    user = input('If you want to continue (yes/no) = ').strip().lower()

    if user == 'no':
        break      


print("Thankyou !")







