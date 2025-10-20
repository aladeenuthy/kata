class Warrior:
    rank_list = ["Pushover", "Novice", "Fighter", "Warrior", "Veteran", "Sage", "Elite", "Conqueror",
                 "Champion",
                 "Master", "Greatest"]

    def __init__(self, ):
        self.experience = 100
        self.level = 1
        self.rank = "Pushover"
        self.achievements = []

    def battle(self, enemy_level):
        if 1 <= enemy_level <= 100:
            if (enemy_level - self.level) >= 5 and self.rank in self.rank_list[0:self.rank_list.index(self.rank_checker(enemy_level))]:
                return "You've been defeated"
            if enemy_level == self.level:
                self.experience += 10
            elif (self.level - enemy_level) == 1:
                self.experience += 5
            elif (enemy_level - self.level) >= 1:
                self.experience += (20 * (enemy_level - self.level) * (enemy_level - self.level))
            if self.level > 100 or self.experience > 10000:
                self.level = 100
                self.experience = 10000
                self.rank = "Greatest"
            if (self.level - enemy_level) >= 2:
                self.level = self.experience // 100
                self.rank = self.rank_checker(self.level)
                return "Easy fight"
            elif (self.level - enemy_level) == 1 or self.level == enemy_level:
                self.level = self.experience // 100
                self.rank = self.rank_checker(self.level)
                return "A good fight"
            elif self.level < enemy_level:
                self.level = self.experience // 100
                self.rank = self.rank_checker(self.level)
                return "An intense fight"
        else:
            return "Invalid level"

    def rank_checker(self, level):
        if 1 <= level < 10: return self.rank_list[0]
        elif 10 <= level < 20: return self.rank_list[1]
        elif 20 <= level < 30: return self.rank_list[2]
        elif 30 <= level < 40: return self.rank_list[3]
        elif 40 <= level < 50: return self.rank_list[4]
        elif 50 <= level < 60: return self.rank_list[5]
        elif 60 <= level < 70: return self.rank_list[6]
        elif 70 <= level < 80: return self.rank_list[7]
        elif 80 <= level < 90: return self.rank_list[8]
        elif 90 <= level < 100: return self.rank_list[9]
        elif level == 100: return self.rank_list[10]

    def training(self, training_spec):
        if self.level >= training_spec[2]:
            if self.level == 100:
                self.experience = 10000
                self.rank = self.rank_checker(self.level)
                self.achievements.append(training_spec[0])
                return training_spec[0]
            else:
                self.experience += training_spec[1]
                self.achievements.append(training_spec[0])
                self.level = self.experience//100
                self.rank = self.rank_checker(self.level)
                if self.level > 100 or self.experience > 10000:
                    self.level = 100
                    self.experience = 10000
                    self.rank = "Greatest"
                return training_spec[0]
        else:
            return "Not strong enough"


bruce_lee = Warrior()
