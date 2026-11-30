
# GreenLeaf Plant Nursery

BUSINESS_NAME = "GreenLeaf Plant Nursery"

# Business catalogue
CATALOGUE = {
    "money plant": 150,
    "aloe vera": 100,
    "rose plant": 200,
    "snake plant": 250
}

# Business policy
DELIVERY_THRESHOLD = 500

# Ten customer questions
CUSTOMER_QUESTIONS = [
    "What is the price of a Money Plant?",
    "What plants do you sell?",
    "How much do 3 Snake Plants cost?",
    "I want to order 2 Rose Plants.",
    "Do you deliver to Kakinada?",
    "Is home delivery available for a Rs 600 order?",
    "Can you deliver my plants within one hour?",
    "Do you sell Mango Plants?",
    "How often should I water Aloe Vera?",
    "The plant I received was damaged. What should I do?"
]

print("BUSINESS:", BUSINESS_NAME)

print("\nPLANT CATALOGUE")
print("-------------------------")

for plant, price in CATALOGUE.items():
    print(plant.title(), "- Rs", price)

print("\nCUSTOMER QUESTIONS")
print("-------------------------")

for i, question in enumerate(CUSTOMER_QUESTIONS, 1):
    print(i, question)
