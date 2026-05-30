import random

class Player:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack

class Boss:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack

    def is_alive(self):
        return self.health > 0

def boss_fight(player, boss):
    while boss.is_alive() and player.health > 0:
        print(f'{player.name}'s turn')
        action = input('Do you want to attack or run? ').lower()
        if action == 'attack':
            boss.health -= player.attack
            print(f'{player.name} attacks {boss.name} for {player.attack} damage. {boss.name}'s health is {boss.health}.')
            if boss.is_alive():
                boss_attack = random.randint(1, boss.attack)
                player.health -= boss_attack
                print(f'{boss.name} attacks {player.name} for {boss_attack} damage. {player.name}'s health is {player.health}.')
        elif action == 'run':
            print(f'{player.name} runs away.')
            break

    if boss.is_alive():
        print(f'{boss.name} killed {player.name}!')
    else:
        print(f'{player.name} defeated {boss.name}!')

def phase_change(player, boss):
    if boss.health <= 0.3 * boss.max_health:
        boss.health += 10
        print(f'{boss.name} has entered a new phase! {boss.name}'s health is {boss.health}.')

def attack_logic(player, boss):
    if player.health <= 0.3 * player.max_health:
        player.health += 10
        print(f'{player.name} has entered a new phase! {player.name}'s health is {player.health}.')

def victory_report(player, boss):
    print(f'Final score: {player.name}'s health is {player.health}, {boss.name}'s health is {boss.health}.')

player = Player('Hero', 100, 10)
player.max_health = 100
boss = Boss('Dragon', 100, 10)
boss.max_health = 100

boss_fight(player, boss)
phase_change(player, boss)
attack_logic(player, boss)
victory_report(player, boss)