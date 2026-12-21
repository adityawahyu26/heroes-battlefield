# module yang menyimpan status hp player dan fungsi untuk meminta choice player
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
    return f"[{color}]{'█' * fill}[/]{'░' * (length- fill)}"

# menampilkan hp terkini
def showHP(player, enemy):
    # untuk tampilan burst skill cooldown
    if player.cd_burst == 0:
        cd_status = "[green]Available[/]"
    else:
        cd_status = f"[yellow]{player.cd_burst}s[/]"
    # untuk tampilan statistik
    table = Table.grid(padding=(0,2))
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
def makeChoice() :
    while True:
        print("\nPilih Aksi:")
        print("1. Attack")
        print("2. Defend")
        print("3. Drink Potion (3x) +30 HP")
        print("4. Burst Skill (2x Damage)")
        choice = input("> ").strip()
        if choice in ["1", "2", "3", "4"]:
            return choice
        print("Input yang anda masukkan salah!")