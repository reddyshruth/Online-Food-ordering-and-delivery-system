from pymongo import MongoClient
import config

client = MongoClient(config.MONGO_URI)
db = client["food_order_app1"]

usersColl = db["usersCollection"]
foodsColl = db["foodsCollection"]

# Insert Users
usersColl.insert_many([
    {"email": "user1@example.com", "password": "pass123", "role": "customer"},
    {"email": "delivery1@example.com", "password": "pass123", "role": "delivery"}
])

# Insert Food Items
foodsColl.insert_many([
    {"name": "Pizza", "price": 133, "image_url": "https://thumbs.dreamstime.com/z/cheese-pizza-5281517.jpg"},
    {"name": "Burger", "price": 108, "image_url": "https://i.etsystatic.com/8486323/r/il/b0ff8f/1585141093/il_1588xN.1585141093_s4jg.jpg"},
    {"name": "Biryani", "price": 97, "image_url": "https://charminarhotel.com/wp-content/uploads/2024/07/Untitled-design-9.jpg"},
    {"name": "Noodles", "price": 105, "image_url": "https://cdn.mygingergarlickitchen.com/images_webp/800px/800px-veg-chezwan-noodles-recipe-9.webp"},
    {"name": "Pasta", "price": 267, "image_url": "https://images.pexels.com/photos/1437267/pexels-photo-1437267.jpeg"},
    {"name": "Tacos", "price": 119, "image_url": "https://danosseasoning.com/wp-content/uploads/2022/03/Beef-Tacos-1024x767.jpg"},
    {"name": "Sushi", "price": 145, "image_url": "https://i0.wp.com/www.craftycookbook.com/wp-content/uploads/2024/03/img_4829-1.jpg"},
    {"name": "Fried Rice", "price": 296, "image_url": "https://as2.ftcdn.net/jpg/06/09/35/79/1000_F_609357995_9f5MTF73kiu6UYAtpJZRT9BFWet4l3fX.jpg"}
])

print("Data Seeded Successfully")
