class Character: 

    def __init__(self,name,role,attack_power):
        self.name = name
        self.role = role.lower()
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2

    def show_info(self):
        print(f"{self.name} | {self.role} | {self.attack_power} | {self.potions} |  {self.health}")


    def attack(self, target):
        if self.health == 0:
         print(f"{self.name} is knocked out! They need to rest")

        if target.health == 0:
           print(f"{target.name} is already knocked out! {target.name} can't be attacked! ")

        if target.health > 0:
           target.health -= self.attack_power

        if target.health < 0:
            target.health = 0

        print(f"{self.name} attacks {target.name} for {self.attack_power} damage")
        print(f"{target.name} has {target.health}/100 health remaining")

        if target.health == 0:
           print(f"{target.name} has been knocked out!")
    # Allows the character to gain health using a potion
    def use_potion(self):
        if self.health == 0:
          print(f"{self.name} is knocked out and can't use a potion.")
        elif self.health == 100:
          print(f"{self.name} is at full health and doesn't need a potion.")
        elif self.potions == 0:
           print(f"{self.name} doesn't have any potions left.")
        else:
            self.potions -= 1
            self.health += 25
            
            if self.health > 100:
              self.health = 100
            print(f"Health: {self.health}/100")
            print(f"Remaining Potions: {self.potions}")

    # Allows the character to gain attack power by training
    def train(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and needs to rest before training")
        else:
            self.attack_power += 5
            if self.attack_power > 50:
               self.attack_power = 50
            print(f"Attack Power {self.attack_power}/50")

    # Allows the character to gain health by resting
    def rest(self):
       self.health += 30
       if self.health > 100:
           self.health = 100
       print(f"Health: {self.health}/100")

    # Allows the user to change a character's name
    def change_name(self, new_name):
       if new_name.strip() == "":
          print(f"Health: {self.health}/100")

    # Allows the user to change a character's role
    def change_role(self, new_role):
        if new_role.lower().strip() != "warrior" or new_role.lower().strip() != "archer":
          print("That's not a role. Role not updated.")
          print(":Choose warrior, mage, or archer.")
        else:
          self.role = new_role.lower().strip()

    # Allows the user to change the character's attack power
    def change_attack_power(self, new_power):
        if new_power >= 1 and new_power <= 50:
          self.attack_power = new_power
        else:
          print("invalid value! Attack power not updated.")
          return 
