from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")
db = client["gaming"]

while True:
    print("1 Add game")
    print("2 Show games")
    print("3 Update game price")
    print("4 Delete game")
    print("5 Add stats")
    print("6 Show stats")
    print("7 Update hours played")
    print("8 Delete stats")
    print("0 Exit")

    choice = input("Choice: ")

    if choice == "1":
        db.games.insert_one({
            "_id": int(input("Game ID: ")),
            "name": input("Name: "),
            "price": int(input("Price: ")),
            "genre": input("Genre: "),
            "purchase_date": datetime.fromisoformat(input("Purchase date (YYYY-MM-DD): "))
        })

    elif choice == "2":
        for game in db.games.find():
            print(game)

    elif choice == "3":
        game_id = int(input("Game ID: "))
        price = int(input("New price: "))
        db.games.update_one({"_id": game_id}, {"$set": {"price": price}})

    elif choice == "4":
        game_id = int(input("Game ID: "))
        db.games.delete_one({"_id": game_id})

    elif choice == "5":
        db.game_stats.insert_one({
            "game_id": int(input("Game ID: ")),
            "achievements": input("Achievements: "),
            "hours_played": int(input("Hours played: ")),
            "played": input("Played (y/n): ") == "y"
        })

    elif choice == "6":
        for stats in db.game_stats.find():
            print(stats)

    elif choice == "7":
        game_id = int(input("Game ID: "))
        hours = int(input("New hours played: "))
        db.game_stats.update_one({"game_id": game_id}, {"$set": {"hours_played": hours}})

    elif choice == "8":
        game_id = int(input("Game ID: "))
        db.game_stats.delete_one({"game_id": game_id})

    elif choice == "0":
        break

client.close()
