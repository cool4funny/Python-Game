import keyboard, time, os, json, sys, random
os.system('cls')

class Player:

	def __init__(self, Name="", Savepoint="0", Gold=100,  Class_points=0, Class="", Title="", Speed=10, Hp=100, Defense=1, Attack=1, Exp=0, Level=1,  Class_bonus=0, Heals = 1):
		self.Heals = Heals
		self.Class_points = Class_points
		self.Class_bonus = Class_bonus
		self.Savepoint = Savepoint

		self.Class = Class
		self.Name = Name
		self.Title = Title

		self.Attack = Attack
		self.Speed = Speed
		self.Hp = Hp
		self.Defense = Defense
		self.Exp = Exp
		self.Level = Level
		self.Gold = Gold
	

	def attack(enemyDefense):
		if loaded_player.Class == "Ranger":
			randomint = random.randint(1,2)
			if randomint == 2:
				randomint -= 0.5
			Rdamaged = int((loaded_player.Attack * loaded_player.Attack / (loaded_player.Attack + enemyDefense)) + (loaded_player.Speed / 2) * randomint) 
			return Rdamaged
			
		else:
			Cdamaged = int(loaded_player.Attack * loaded_player.Attack / (loaded_player.Attack + enemyDefense))
			return Cdamaged
		# Damage Calculation Method/Formula: damage = att * att / (att + def)  
		# For Ranger Damage = (att * att / (att + def)) + (Speed/2) * {random.ranint(1, 2) if == 2: -= 0.5}




class Enemy:

	def __init__(self, Name = str, Hp = int, Speed = int, Defense = int, Attack = int, Exp = int, Gold = int):
		self.Name = Name
		self.Hp = Hp
		self.Speed = Speed
		self.Defense = Defense
		self.Attack = Attack
		self.Exp = Exp
		self.Gold = Gold
	
	
		
	
#Speed will be the first thing checked in each battle.

#There will be 4 Classes, Mage, Melee, Range and Summoner (No This is not terraria lmfao)
#Each class will have it's own skill tree, players would be able to go and choose their paths by spending class_points, which are
#obtained after leveling up.
				
def type_text_smooth(text, speed=0.03):
    for char in text:
        sys.stdout.write(char) #.write -> writes anything straight into the consol/terminal without causing a newline like print() 
        sys.stdout.flush() #stdout #std =>Standard #out output # .flush -> display the buffered data, without it, it may cause the text
        time.sleep(speed) # to appear all at once instantly, ruining the animation.
    print()

player = Player()
    
def SaveFile(player):
	with open("player.json", "w") as f:
		json.dump(player.__dict__, f, indent=4)

def load_player():
    try:
        with open("player.json", "r") as f:
            data = json.load(f)
            # Load existing values into Player object
            return Player(**data)
    except FileNotFoundError:
        # File doesn’t exist yet > new player
        return Player("")
loaded_player = load_player()



type_text_smooth("Getting things ready...")
#time.sleep(5)
os.system('cls')
type_text_smooth("Fighing bananas")
#time.sleep(1)
os.system('cls')
type_text_smooth("Finalizing system")
#time.sleep(0.5)
os.system('cls')
type_text_smooth("Ah!")
#time.sleep(0.5)
os.system('cls')
type_text_smooth("Loading...")
#time.sleep(3)


for i in range(3):
    time.sleep(1)
    os.system('cls' if os.name == 'nt' else 'clear')

type_text_smooth("Press any key to begin.")
keyboard.read_event()
while True:
	os.system('cls')


	if loaded_player.Name == "":

			while True:
					type_text_smooth("Name your character, 16 Characters Maximum: ")
					player_name = input()
					if len(player_name) <= 16:
						os.system('cls')
						type_text_smooth(f"Are you satisfied with the name: {player_name}?")
						type_text_smooth("(Write) Y/N (Your name *cannot* be changed later.)")
						PCInput = input() #PNCInput = Player Choice Input
						if PCInput.lower() == "y" or PCInput.lower() == "yes":
								os.system('cls')
								type_text_smooth(f"Very well, safe travels! {player_name}.")
								break
						elif PCInput.lower() == "n" or PCInput.lower() == "no":
								type_text_smooth(f"The name '{player_name}' will be discarded...")
								time.sleep(2.5)
								os.system('cls') 
						else:
								type_text_smooth("Wrong Input, Name Will Be Discarded Because I'm Too Lazy To Code A Feature In.")
								time.sleep(2.5)
								os.system('cls')
					else:
						os.system('cls')
						type_text_smooth("Your Character Name Is Invalid, > 16 Won't Be Accepted")
						time.sleep(2)
						os.system('cls')
			time.sleep(1)
			os.system('cls')
			

			loaded_player.Name = player_name
			SaveFile(loaded_player)
	else:
			while True:
				type_text_smooth(f"Greetings {loaded_player.Name}!\nLevel: {loaded_player.Level}.")

				type_text_smooth("\nWhat would you like to do? \n1 | Play Game \n2 | Create New Account")
				PCInput = input()
				if PCInput == "1" or PCInput == "2":
					break 
				
				elif PCInput != "1" and PCInput != "2":
					type_text_smooth("Invalid input.")
					time.sleep(2)
					os.system('cls')
				else:
					type_text_smooth("Something went wrong... Error 001")
					UserWarning("Error 001")
			
			if PCInput == "1":
				break
			elif PCInput == "2":
				type_text_smooth("Loading...")
				time.sleep(2)
				os.system('cls')
				type_text_smooth("Are you sure? You'll overwrite your current savefile.\nY/N")
				PCInput = input()
				if PCInput.lower() == "y" or PCInput.lower() == "yes":
					loaded_player = Player()
					SaveFile(loaded_player)
				
					type_text_smooth("Account has been Erased.")
					time.sleep(2)
					os.system('cls')
				else: 
					continue
				
			else:
				type_text_smooth("Something went wrong... Error 001")
				UserWarning("Error 001")

while True:
	time.sleep(2)
	os.system('cls')
	if loaded_player.Savepoint == "0":
		type_text_smooth(f"Greetings {loaded_player.Name}, welcome to Shindoli! A small town\n", 0.02)
		time.sleep(1)
		type_text_smooth("In this world, there are 4 main classes. Melee, Ranger, Mage and Summoner", 0.02)
		time.sleep(2)
		while True:
			type_text_smooth("What class might you be?")
			time.sleep(1)
			type_text_smooth("Select for class information:")
			type_text_smooth("1 | Melee \n2 | Ranger \n3 | Mage \n4 | Summoner")

			#Melee: mid attack and high defense but low speed : Starting ATK: 8, DEF: 12, SPD: 4

			#Range: very low Attack and mid defense but Very high speed : Starting ATK: 4, DEF: 8, SPD: 14

			#Mage: high Attack and mid defense but low speed : Starting ATK: 12, DEF: 8, SPD: 4

			#Summoner: mid attack and high speed but low defense : Starting ATK: 8, DEF: 4, SPD: 12

			PCInput = input()
			if PCInput == "1":
				os.system('cls')
				type_text_smooth("Melee: \nMelee focuses on a range of different weapons but it's main advantage is it's high \ndefense and average attack but you're much slower.")
				type_text_smooth(f"Stat Bonus: \nATK | 8 \nDEF | 12 \nSPEED | 4")
				type_text_smooth("Do you wish to select this class? Y/N")
				PCInput = input()
				if PCInput.lower() == "y" or PCInput.lower() == "yes":
					loaded_player.Class = "Melee"
					loaded_player.Speed = 4
					loaded_player.Defense = 12
					loaded_player.Attack = 8
					SaveFile(loaded_player)
					break
				else:
					time.sleep(0.5)
					os.system('cls')
			elif PCInput == "2":
				os.system('cls')
				type_text_smooth("Ranger: \nRangers may have low ATK but it's speciality is being able to attack multiple times\n sometimes it may depend on the arrow or bow, or your speed.")
				type_text_smooth(f"Stat Bonus: \nATK | 5 \nDEF | 8 \nSPEED | 14")
				type_text_smooth("Do you wish to select this class? Y/N")
				PCInput = input()
				if PCInput.lower() == "y" or PCInput.lower() == "yes":
					loaded_player.Class = "Ranger"
					loaded_player.Speed = 12
					loaded_player.Defense = 8
					loaded_player.Attack = 5
					SaveFile(loaded_player)
					break
				else:
					time.sleep(0.5)
					os.system('cls')
			
			elif PCInput == "3":
				os.system('cls')
				type_text_smooth("Mage: \nMages are very effective with their magic and damage but aren't the fastest\n Due to their incantations but it's damage makes them worth the while.")
				type_text_smooth(f"Stat Bonus: \nATK | 12 \nDEF | 8 \nSPEED | 4")
				type_text_smooth("Do you wish to select this class? Y/N")
				PCInput = input()
				if PCInput.lower() == "y" or PCInput.lower() == "yes":
					loaded_player.Class = "Mage"
					loaded_player.Speed = 4
					loaded_player.Defense = 8
					loaded_player.Attack = 12
					SaveFile(loaded_player)
					break
				else:
					time.sleep(0.5)
					os.system('cls')
			
			elif PCInput == "4":
				os.system('cls')
				type_text_smooth("Summoner: \nSummoners were almost classified as magic of the evil, though that was cleared out\n after knowing how useful they could be, summoners won't have to do constant incantations\n since the summon will need to be summoned once, the speed may often rely on the summoned creature\n")
				type_text_smooth("We Will provide you with a new summon, it's a bird, well a type of birds that roam in the plains\n their speed is acceptable, due to your summoner support their speed has greatly increased.")
				type_text_smooth(f"Stat Bonus: \nATK | 8 \nDEF | 4 \nSPEED | 8+4")
				type_text_smooth("Do you wish to select this class? Y/N")
				PCInput = input()
				if PCInput.lower() == "y" or PCInput.lower() == "yes":
					loaded_player.Class = "Summoner"
					loaded_player.Speed = 12
					loaded_player.Defense = 4
					loaded_player.Attack = 8
					SaveFile(loaded_player)
					break
				else:
					time.sleep(0.5)
					os.system('cls')
			else:
				type_text_smooth("Invalid Option")
				time.sleep(2)
				os.system('cls')


		type_text_smooth(f"Ah! The {loaded_player.Class} class, hopefully a choice you won't come to regret.")
		type_text_smooth("Say, let's try sparring to get you used to the way of battle.")
		type_text_smooth("[----------]", 0.2)
		time.sleep(2)

		 #There's a saving issue, the class and properties aren't being saved and keeps on causing mistakes

		senseiHp = 50
		#Section 1
		while True:
			os.system('cls')
			type_text_smooth("* ??? Has attacked, What do you wish to do?")
			type_text_smooth(f"HP: {senseiHp}")
			type_text_smooth(f"Your Hp: {loaded_player.Hp}")
			type_text_smooth("1 | Attack\n2 | Heal\n3 | Run\n4 | Check\n")
			type_text_smooth("Alright!, Let's try the basics! We have Attack, Heal, Run and Check. Let's try something simple like Check")
			PCInput = input()
			if PCInput == "4":
				os.system('cls')
				type_text_smooth("Name: Jall\nLevel: ???\nDEF: 5\nSpeed: 2\n* He seems to be holding back just for you.\n")
				type_text_smooth("\nPress Enter to continue.")
				PCInput = input()
				time.sleep(2)
				type_text_smooth("* Jall used (Basic Punch)")
				type_text_smooth("* Jall Did -8 Damage")
				loaded_player.Hp -= 8
				time.sleep(2)
				break
			else:
				type_text_smooth("Please write 4, let's try checking first.")

		#Section 2
		while True:
			os.system('cls')
			type_text_smooth("* Jall Has attacked, What do you wish to do?")
			type_text_smooth(f"HP: {senseiHp}")
			type_text_smooth(f"Your Hp: {loaded_player.Hp}")
			type_text_smooth(f"Heals: {loaded_player.Heals}")
			type_text_smooth("1 | Attack\n2 | Heal\n3 | Run\n4 | Check\n")
			type_text_smooth("Well, now I have damaged you, your heals are still basic so they'll heal for 10 Hp, try using your heal, it may prove to be useful and shift the tides in\nbattle in a major way, though you have to be strategic with your heals, you'll cap out at 3 heals for now.")
			PCInput = input()
			if PCInput == "2":
				os.system('cls')
				loaded_player.Hp += 8
				loaded_player.Heals -= 1
				type_text_smooth(f"* You have healed +10, Hp: {loaded_player.Hp}")
				type_text_smooth("\nPress Enter to continue.")
				PCInput = input()
				type_text_smooth("* Jall used (Wait)")
				time.sleep(2)
				break
			else:
				type_text_smooth("Please write 2, let's try healing.")
		
		#Section 3
		# Damage Calculation Method/Formula: damage = att * att / (att + def)  
		# For Ranger Damage = (att * att / (att + def)) + (Speed/2) * random(1, 1.5)
		while True:
			os.system('cls')
			type_text_smooth("* Jall Has attacked, What do you wish to do?")
			type_text_smooth(f"HP: {senseiHp}")
			type_text_smooth(f"Your Hp: {loaded_player.Hp}")
			type_text_smooth(f"Heals: {loaded_player.Heals}")
			type_text_smooth("1 | Attack\n2 | Heal\n3 | Run\n4 | Check\n")
			type_text_smooth("Let's try attacking now! come on bring it on! attack me back! use Attack.")
			PCInput = input()
			if PCInput == "1":
				os.system('cls')
				Damage = player.attack(5) #Issue to be looked for later, Here.
				senseiHp -= Damage
				type_text_smooth(f"* You dealt -{Damage}")

				type_text_smooth("\nPress Enter to continue.")
				PCInput = input()
				type_text_smooth("* Jall used (Wait)")
				time.sleep(2)
				break
			else:
				type_text_smooth("Please write 1, let's try attacking.")


		#Section 4
		while True:
			os.system('cls')
			type_text_smooth("* Jall Has attacked, What do you wish to do?")
			type_text_smooth(f"HP: {senseiHp}")
			type_text_smooth(f"Your Hp: {loaded_player.Hp}")
			type_text_smooth(f"Heals: {loaded_player.Heals}")
			type_text_smooth("1 | Attack\n2 | Heal\n3 | Run\n4 | Check\n")
			type_text_smooth("Alright, you can hit pretty hard (for your level), I'll give you that. Now try running, \nsince my speed is very low you should have a higher chance running.")
			PCInput = input()
			if PCInput == "3":
				os.system('cls')
				type_text_smooth("* Attempting Escape...", 0.2)
				time.sleep(2.5)
				os.system('cls')
				type_text_smooth("* You successfully escaped!")
				type_text_smooth("* You Earned -Nothing-")
				type_text_smooth("\nPress Enter to continue.")
				PCInput = input()
				time.sleep(2)
				break
			else:
				type_text_smooth("Please write 3, let's try Running.")
		loaded_player.Savepoint = "1"

		SaveFile(loaded_player)
		
	if loaded_player.Savepoint == "1":
		os.system('cls')
		type_text_smooth("You did great! Now it's time to see how you'll go against a basic slime that I totally didn't just kidnap from the wild, we'll uhh.....................\nwe'll talk about morality later yeah?")

					

				
				

				
		



