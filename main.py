from game import Player, Boss, boss_fight, phase_change, attack_logic, victory_report

player = Player('Hero', 100, 10)
player.max_health = 100
boss = Boss('Dragon', 100, 10)
boss.max_health = 100

boss_fight(player, boss)
phase_change(player, boss)
attack_logic(player, boss)
victory_report(player, boss)