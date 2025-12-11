from PySide6.QtWidgets import QWidget
import csv

voters: dict[str, str] = {}
candidates: dict[str, int] = {}

def add_vote(mod_var: QWidget) -> None:
    """Add vote with Voter ID and Candidate"""
    voter_id = mod_var.ui.lineEdit.text().strip().lower()
    choice = mod_var.ui.comboBox.currentText().strip().lower()

    if voter_id == "":
        mod_var.ui.textBrowser.append("Error: ID cannot be empty")
        return

    if voter_id in voters:
        mod_var.ui.textBrowser.append("Error: this ID has already voted")
        return

    voters[voter_id] = choice

    if choice not in candidates:
        candidates[choice] = 0

    candidates[choice] += 1

    save_vote(voter_id, choice)

    mod_var.ui.textBrowser.append(f"Vote added: {voter_id} → {choice}")
    mod_var.ui.lineEdit.clear()


def view_results(mod_var: QWidget)-> None:
    """Show vote totals in GUI"""
    if not candidates:
        mod_var.ui.textBrowser.append("No votes yet")
        return

    mod_var.ui.textBrowser.append("Current Results:")
    for name, total in candidates.items():
        mod_var.ui.textBrowser.append(f"{name.title()}: {total}")


def reset_votes(mod_var: QWidget)-> None:
    """Clear all votes and reset"""
    voters.clear()
    candidates.clear()
    mod_var.ui.textBrowser.append("All votes cleared")


def save_vote(voter_id: str, candidate: str) -> None:
    """Save a single vote to votes.csv"""
    with open("votes.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([voter_id, candidate])