games = {
    "cricket": "baseball bat and ball",
    "football": "round ball you kick with your foot",
    "basketball": "ball you hold and thorw through hoops"
    
}

gn = input("Enter game name:")

if gn in games:
    print("discription:" + games[gn])

else:
    print("game not found")

games["chess"] = "board game about moving pieces on the board til you kil the enemy king"

games["football"] = "a running sport about kicking a ball passing it to teammates to shoot it through the enemy goal"

for key, values in games.items():
    print(key, ":", values)