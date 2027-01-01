# module yang menyimpan status hp player dan fungsi untuk meminta choice player
import os
import time

from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.table import Table

console = Console()


# untuk tampilan bar hp
def bar_hp(hp, max_hp, length=20):
    ratio = hp / max_hp if max_hp > 0 else 0
    ratio = max(0, min(1, ratio))
    fill = round(ratio * length)
    if hp > 0:
        fill = max(1, fill)
    if ratio > 0.5:
        color = "green"
    elif ratio > 0.25:
        color = "orange"
    else:
        color = "red"
    return f"[{color}]{'█' * fill}[/]{'░' * (length - fill)}"


# menampilkan hp terkini
def showHP(player, enemy):
    # untuk tampilan burst skill cooldown
    if player.cd_burst == 0:
        cd_status = "[green]Available[/]"
    else:
        cd_status = f"[yellow]{player.cd_burst}s[/]"
    # untuk tampilan statistik
    table = Table.grid(padding=(0, 2))
    table.add_row(
        f"[bold]{escape(player.name)}[/]",
        bar_hp(player.hp, player.max_hp),
        f"{player.hp}/{player.max_hp} HP",
        f"Potion [{player.potion}/3]",
        f"Burst CD: {cd_status}",
    )
    table.add_row(
        f"[bold]{escape(enemy.name)}[/]",
        bar_hp(enemy.hp, enemy.max_hp),
        f"{enemy.hp}/{enemy.max_hp} HP",
    )
    console.print(Panel(table, title="Status"))


# fungsi untuk user action choice
def makeChoice():
    while True:
        console.print("\n[bold]Pilih Aksi:")
        console.print(" [cyan]1.[/] Attack")
        console.print(" [cyan]2.[/] Defend")
        console.print(" [cyan]3.[/] Drink Potion (3x) +30 HP")
        console.print(" [cyan]4.[/] Burst Skill (2x Damage)")
        choice = console.input("[bold cyan]> [/]").strip()
        if choice in ["1", "2", "3", "4"]:
            return choice
        show_warning("Input yang anda masukkan salah!")


def ask_name():
    name = console.input("Masukkan nama karakter: ").strip()
    return name or "Player"


def show_early(player, enemy):
    os.system("cls")
    console.print()
    console.rule(f"[bold]{escape(player.name)} vs {escape(enemy.name)}[/]")


def show_attack(attacker, damage, action="attacking"):
    console.print(f"{escape(attacker.name)} {action}! [red]{damage} damage[/]")


def show_recover(player, result, action):
    console.print(
        f"{escape(player.name)} {action} dan memulihkan [green]{result} HP[/]"
    )


def show_warning(text):
    console.print(f"[yellow]{text}[/]")


def show_success(text):
    console.print(f"[green]{text}[/]")


def show_result(player, finish, round):
    name = escape(player.name)
    if finish:
        fill = f"[bold green]{name} defeat enemy boss and finish the game!![/]"
        console.print(Panel(fill))
    else:
        fill = f"[bold red]{name} loss in round {round}... try again![/]"
        console.print(Panel(fill))


def show_record(record, title):
    console.print(
        f"[bold]{title}:[/]"
        f"\n[blue]finish: {record['finish']}[/] |"
        f"[blue]highest round: {record['highest_round']}[/]"
        f"\n[green] [{record['win']} win][/] | "
        f"[red][{record['loss']} loss][/]"
    )


def show_round(no, total):
    if no == total:
        os.system("cls")
        console.print(f"[bold red]* ROUND {no}/{total}: THE LAST BOSS *[/]")
        time.sleep(3)
    else:
        os.system("cls")
        console.print(f"[bold cyan] ROUND {no}/{total}[/]")
        time.sleep(3)


def show_between_rounds(recover, bonus_potion):
    console.print(
        f"[bold]Round Complete![/] You recover [green]{recover} HP[/] "
        f"and get [cyan]{bonus_potion} potion[/]"
    )
