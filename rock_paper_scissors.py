import random
from rich import print
from rich.console import Console
from rich.rule import Rule

console = Console()

Choices = {1: "Stone", 2: "Paper", 3: "Scissors"}
Score = {-1: "Lose", 0: "Tie", 1: "Win"}
history = []


def stone_paper_scissors():
    print("[bold cyan]1.[/bold cyan] Stone")
    print("[bold cyan]2.[/bold cyan] Paper")
    print("[bold cyan]3.[/bold cyan] Scissors")


def wlt(computer_choice, user_choice, score):
    if computer_choice == user_choice:
        print("[bold yellow]It's a tie![/bold yellow]")
        history.append(f"[yellow]{Score[0]}[/yellow]")
    elif (
        (computer_choice == 1 and user_choice == 3)
        or (computer_choice == 2 and user_choice == 1)
        or (computer_choice == 3 and user_choice == 2)
    ):
        print("[bold red]You Lose![/bold red]")
        score -= 1
        history.append(f"[red]{Score[-1]}[/red]")
    else:
        print("[bold green]You Win![/bold green]")
        score += 1
        history.append(f"[green]{Score[1]}[/green]")
    return score


print("[bold magenta]Welcome to Stone, Paper, Scissors game![/bold magenta]")
play = int(input("How many do you want to play: "))
score = 0

for i in range(play):
    computer_choice = random.randint(1, 3)
    print(f"\n[bold cyan]--Round {i+1}--[/bold cyan]")
    stone_paper_scissors()
    while True:
        try:
            user_choice = int(input("Enter your choice: "))
            if user_choice in Choices:
                print(f"[bright_white]Your choice: [bold cyan]{Choices[user_choice]}[/bold cyan][/bright_white]")
                break
            else:
                print("[bold red]Invalid Input! Please enter a number (1-3)[/bold red]")
        except ValueError:
            print("[bold red]Please enter a valid integer![/bold red]")
    print(f"[bright_white]computer choice: [bold magenta]{Choices[computer_choice]}[/bold magenta][/bright_white]")
    score = wlt(computer_choice, user_choice, score)
    console.print(Rule(style="dim bright_blue"))

score_color = "green" if score > 0 else ("red" if score < 0 else "yellow")
print(f"\n[bold]Your total score is [{score_color}]{score}[/{score_color}][/bold]")
print("[bold cyan]----Your Histroy----[/bold cyan]")
print(*history)