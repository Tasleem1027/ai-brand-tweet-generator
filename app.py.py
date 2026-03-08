from flask import Flask, render_template, request
import random

app = Flask(__name__)


def analyze_brand_voice(brand, industry):

    brand_lower = brand.lower()

    if brand_lower in ["zomato", "swiggy"] or "food" in industry.lower():
        tone = "funny and casual"
        audience = "young food lovers"
        themes = "food cravings, delivery speed, restaurant discovery"

    elif brand_lower in ["nike", "adidas", "puma"] or "sport" in industry.lower():
        tone = "motivational and energetic"
        audience = "athletes and fitness enthusiasts"
        themes = "performance, training, determination"

    elif brand_lower in ["apple", "samsung", "google"] or "tech" in industry.lower():
        tone = "innovative and premium"
        audience = "tech enthusiasts"
        themes = "innovation, design, performance"

    else:
        tone = "engaging and modern"
        audience = "digital consumers"
        themes = "product benefits and lifestyle"

    return tone, audience, themes


def generate_tweets(brand, industry):

    if "food" in industry.lower():

        tweets = [
            f"Hungry? {brand} delivers your favorite meals in minutes 🍔",
            f"Late night cravings solved with {brand} 😋",
            f"Discover amazing restaurants near you with {brand}",
            f"Your next meal is just a tap away with {brand}",
            f"Food happiness delivered by {brand}",
            f"Cravings → Tap → {brand} → Happiness",
            f"Why cook when {brand} can deliver?",
            f"Good food. Fast delivery. {brand}.",
            f"Taste the best restaurants with {brand}",
            f"Life is better with {brand} deliveries"
        ]

    elif "sport" in industry.lower():

        tweets = [
            f"Push your limits with {brand} 💪",
            f"Champions train with {brand}",
            f"Run faster. Train harder. {brand}",
            f"Every athlete begins with determination and {brand}",
            f"{brand} powers your performance",
            f"Train today. Win tomorrow. {brand}",
            f"Built for athletes. Built for greatness.",
            f"Break your limits with {brand}",
            f"Your fitness journey starts with {brand}",
            f"{brand}: Just Do It."
        ]

    elif "tech" in industry.lower():

        tweets = [
            f"Innovation begins with {brand} 🚀",
            f"Experience smarter technology with {brand}",
            f"{brand} is redefining modern technology",
            f"Upgrade your digital life with {brand}",
            f"Design meets performance with {brand}",
            f"The future of technology is {brand}",
            f"Think smarter. Think {brand}",
            f"Technology that inspires — {brand}",
            f"{brand}: Innovation reimagined",
            f"Next-generation tech powered by {brand}"
        ]

    else:

        tweets = [
            f"Discover the power of {brand}",
            f"Experience something new with {brand}",
            f"{brand} is redefining modern lifestyles",
            f"Upgrade your everyday life with {brand}",
            f"Your journey begins with {brand}",
            f"Better choices start with {brand}",
            f"Smarter living with {brand}",
            f"The future belongs to {brand}",
            f"{brand} makes life easier",
            f"Join the {brand} movement today"
        ]

    random.shuffle(tweets)
    return tweets


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    brand = request.form.get("brand")
    industry = request.form.get("industry")
    objective = request.form.get("objective")
    product = request.form.get("product")

    tone, audience, themes = analyze_brand_voice(brand, industry)

    tweets = generate_tweets(brand, industry)

    output = f"""
Brand Voice Summary:
• Tone: {tone}
• Target Audience: {audience}
• Content Themes: {themes}
• Communication Style: short, engaging social media posts

Tweets:
"""

    for i, tweet in enumerate(tweets, 1):
        output += f"{i}. {tweet}\n"

    return render_template("result.html", result=output, brand=brand)


if __name__ == "__main__":
    app.run(debug=True)