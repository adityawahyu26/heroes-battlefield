"""Mode kampanye: serangkaian pertarungan berurutan sampai bos terakhir."""

import time

from battlefield.battle import run_game
from battlefield.character import Character
from battlefield.show import show_between_rounds, show_round

RECOVERY_BETWEEN_ROUNDS = 25
BONUS_POTION = 1


# menyiapkan pemain untuk next round
def setup_next_round(player):
    recover = player.recover(RECOVERY_BETWEEN_ROUNDS)
    if not player.potion == 3:
        player.potion += BONUS_POTION
    player.cd_burst = 0
    return recover


# untuk menjalankan campaign melawan semua musuh hingga boss
def run_campaign(player, enemy_list):
    total = len(enemy_list)
    for no, data in enumerate(enemy_list, start=1):
        enemy = Character(**data)
        show_round(no, total)
        if not run_game(player, enemy):
            return False, no
        if no < total:
            recover = setup_next_round(player)
            show_between_rounds(recover, BONUS_POTION)
            time.sleep(5)
    return True, total


# memperbarui rekor setelah satu kampanye selesai
def update_record(record, finish, achieved_round):
    record["win"] += achieved_round if finish else achieved_round - 1
    if finish:
        record["finish"] += 1
    else:
        record["loss"] += 1
    record["highest_round"] = max(record["highest_round"], achieved_round)
