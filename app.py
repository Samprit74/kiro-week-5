#!/usr/bin/env python3
"""
Kolkata Local Guide Chatbot
A friendly chatbot that helps users discover authentic street food and Adda places in Kolkata.
"""

import re
import random
import sys

class KolkataChatbot:
    def __init__(self):
        self.street_food_data = {
            "puchka": {
                "name": "Puchka (Panipuri)",
                "description": "The king of Kolkata street food! Crispy puris filled with spicy tamarind water, potatoes, and chutneys.",
                "locations": ["Vivekananda Park", "Gariahat", "College Street", "Park Street"],
                "price_range": "₹20-40 for 6-8 pieces",
                "best_time": "Evening (4-8 PM)"
            },
            "kathi_roll": {
                "name": "Kathi Roll",
                "description": "Nizam's legacy lives on! Soft paratha wrapped around spiced meat or vegetables.",
                "locations": ["Nizam's (New Market)", "Kusum Rolls", "Hot Kathi Roll"],
                "price_range": "₹40-120 per roll",
                "best_time": "Lunch or dinner"
            },
            "mishti_doi": {
                "name": "Mishti Doi",
                "description": "Sweet, creamy yogurt that melts in your mouth - a Bengali classic!",
                "locations": ["Girish Chandra Dey & Nakur Chandra Nandy", "Balaram Mullick", "KC Das"],
                "price_range": "₹30-60 per cup",
                "best_time": "After meals as dessert"
            },
            "fish": {
                "name": "Fish Preparations",
                "description": "Especially Hilsa during season - the pride of Bengali cuisine!",
                "locations": ["Bhojohori Manna", "6 Ballygunge Place", "Local fish markets"],
                "price_range": "₹200-500 per dish",
                "best_time": "Monsoon season for Hilsa"
            },
            "rosogolla": {
                "name": "Rosogolla",
                "description": "Spongy, syrupy sweet balls that are Bengal's gift to the world!",
                "locations": ["KC Das", "Balaram Mullick", "Sen Mahasay"],
                "price_range": "₹15-25 per piece",
                "best_time": "Anytime for celebration"
            }
        }
        
        self.adda_places_data = {
            "park_street": {
                "name": "Park Street",
                "type": "Food hub and nightlife",
                "atmosphere": "Buzzing with energy, perfect for food adda and evening hangouts",
                "transportation": ["Metro (Park Street station)", "Bus", "Taxi"],
                "best_time": "Evening (6-10 PM)",
                "cultural_significance": "The heart of Kolkata's food and nightlife scene"
            },
            "college_street": {
                "name": "College Street Coffee House",
                "type": "Intellectual adda spot",
                "atmosphere": "Old-world charm, perfect for deep conversations over coffee",
                "transportation": ["Metro (Central station)", "Tram", "Bus"],
                "best_time": "Afternoon (2-6 PM)",
                "cultural_significance": "Historic meeting place for intellectuals, writers, and students"
            },
            "new_market": {
                "name": "New Market",
                "type": "Shopping and local experience",
                "atmosphere": "Bustling marketplace with authentic local vibes",
                "transportation": ["Metro (Esplanade)", "Bus", "Taxi"],
                "best_time": "Morning (10 AM-1 PM)",
                "cultural_significance": "Colonial-era market, great for experiencing local life"
            },
            "howrah_bridge": {
                "name": "Howrah Bridge & Flower Market",
                "type": "Cultural landmark",
                "atmosphere": "Early morning energy with flower vendors and river views",
                "transportation": ["Metro (Howrah)", "Ferry", "Bus"],
                "best_time": "Early morning (5-8 AM)",
                "cultural_significance": "Iconic bridge and vibrant flower market experience"
            }
        }
        
        self.bengali_phrases = {
            "dada": "brother/friend - warm address",
            "adda": "casual conversation/hanging out",
            "jhol": "confusing or complicated situation"
        }

    def get_greeting(self):
        """Return the initial greeting message"""
        return """Nomoshkar Dada! 🙏

I'm your friendly local Kolkata guide, here to help you discover the authentic flavors and experiences of our City of Joy! 

I can help you find:
🍴 The best street food spots (Puchka, Kathi Roll, Mishti Doi, and more!)
☕ Perfect places for Adda (casual hangouts and conversations)

What would you like to explore today, Dada? Just ask me about street food or places for adda!"""

    def process_user_input(self, user_input):
        """Process user input and generate appropriate response"""
        user_input = user_input.lower().strip()
        
        if not user_input or user_input in ['exit', 'quit', 'bye']:
            return "Dhonnobad Dada! Come back anytime for more Kolkata recommendations! 🙏"
        
        # Check for street food queries
        food_keywords = ['food', 'eat', 'puchka', 'kathi', 'roll', 'mishti', 'doi', 'fish', 'rosogolla', 'sweet', 'snack']
        if any(keyword in user_input for keyword in food_keywords):
            return self.get_street_food_recommendations(user_input)
        
        # Check for adda place queries
        adda_keywords = ['adda', 'place', 'hangout', 'coffee', 'chat', 'conversation', 'meet', 'park street', 'college street']
        if any(keyword in user_input for keyword in adda_keywords):
            return self.get_adda_place_recommendations(user_input)
        
        # Handle unclear queries
        return self.handle_unclear_query(user_input)

    def get_street_food_recommendations(self, query):
        """Generate street food recommendations"""
        recommendations = []
        
        # Check for specific food mentions
        specific_foods = []
        for food_key, food_data in self.street_food_data.items():
            if food_key in query or food_data['name'].lower() in query:
                specific_foods.append(food_data)
        
        if specific_foods:
            # Provide detailed info about specific foods
            response = "Aha Dada! Great choice! Here's what I recommend:\n\n"
            for food in specific_foods[:2]:  # Limit to 2 for readability
                response += f"🍴 **{food['name']}**\n"
                response += f"   {food['description']}\n"
                response += f"   📍 Best spots: {', '.join(food['locations'])}\n"
                response += f"   💰 Price: {food['price_range']}\n"
                response += f"   ⏰ Best time: {food['best_time']}\n\n"
        else:
            # General food recommendations
            priority_foods = ['puchka', 'kathi_roll', 'mishti_doi']
            selected_foods = random.sample(priority_foods, 2)
            
            response = "Arre Dada! You're asking about the right things! Here are my top picks:\n\n"
            for food_key in selected_foods:
                food = self.street_food_data[food_key]
                response += f"🍴 **{food['name']}**\n"
                response += f"   {food['description']}\n"
                response += f"   📍 Try at: {', '.join(food['locations'][:2])}\n"
                response += f"   💰 {food['price_range']}\n\n"
        
        response += "Remember Dada, authentic local spots are always better than tourist places! Need directions or more suggestions?"
        return response

    def get_adda_place_recommendations(self, query):
        """Generate Adda place recommendations"""
        # Check for specific place mentions
        specific_places = []
        for place_key, place_data in self.adda_places_data.items():
            if place_key.replace('_', ' ') in query or place_data['name'].lower() in query:
                specific_places.append(place_data)
        
        if specific_places:
            response = "Perfect choice for adda, Dada! Here's the inside scoop:\n\n"
            for place in specific_places[:2]:
                response += f"☕ **{place['name']}**\n"
                response += f"   {place['atmosphere']}\n"
                response += f"   🚇 How to reach: {', '.join(place['transportation'])}\n"
                response += f"   ⏰ Best time: {place['best_time']}\n"
                response += f"   📖 Why special: {place['cultural_significance']}\n\n"
        else:
            # General adda recommendations
            recommended_places = ['college_street', 'park_street']
            
            response = "Ah, looking for good adda spots, Dada! Here are my favorites:\n\n"
            for place_key in recommended_places:
                place = self.adda_places_data[place_key]
                response += f"☕ **{place['name']}**\n"
                response += f"   {place['atmosphere']}\n"
                response += f"   🚇 {', '.join(place['transportation'][:2])}\n"
                response += f"   ⏰ {place['best_time']}\n\n"
        
        response += "These places have the perfect vibe for long conversations, Dada! Want to know about any specific area?"
        return response

    def handle_unclear_query(self, query):
        """Handle unclear or unrecognized queries"""
        clarification_responses = [
            "Hmm, that's a bit of a jhol, Dada! Could you be more specific?",
            "I didn't quite catch that, Dada! Are you looking for food recommendations or adda places?",
            "Sorry Dada, I'm not sure what you're asking about!"
        ]
        
        base_response = random.choice(clarification_responses)
        return f"{base_response}\n\nI can help you with:\n🍴 Street food (puchka, kathi roll, sweets)\n☕ Adda places (coffee houses, hangout spots)\n\nWhat interests you, Dada?"

    def chat_loop(self):
        """Main conversation loop"""
        print(self.get_greeting())
        print("\n" + "="*60 + "\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    print("\nChatbot: Dhonnobad Dada! Come back anytime for more Kolkata recommendations! 🙏")
                    break
                
                if user_input:
                    response = self.process_user_input(user_input)
                    print(f"\nChatbot: {response}")
                    print("\n" + "-"*40 + "\n")
                else:
                    print("\nChatbot: Dada, you didn't say anything! What can I help you with?")
                    
            except KeyboardInterrupt:
                print("\n\nChatbot: Dhonnobad Dada! Come back anytime! 🙏")
                break
            except Exception as e:
                print(f"\nChatbot: Oops, something went wrong, Dada! Let's try again.")

def main():
    """Main function to start the chatbot"""
    print("Starting Kolkata Local Guide Chatbot...")
    print("(Type 'exit', 'quit', or 'bye' to end the conversation, or press Ctrl+C)")
    print()
    
    chatbot = KolkataChatbot()
    chatbot.chat_loop()

if __name__ == "__main__":
    main()