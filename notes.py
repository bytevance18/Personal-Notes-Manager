#A terminal-based application where users can save, view and search their personal notes. 
#The notes will remain saved even after the program closes.
import time

try:
    with open("notes.txt","x") as f:
        pass
except FileExistsError: 
    pass

def add_note(note):
    if not note.strip():
        return
    
    timestamp = time.strftime("%d %b %Y • %I:%M %p")

    with open("notes.txt","a") as f:
        f.write(f"[{timestamp}] {note}\n---NOTE---\n\n")

def count_notes():
    with open("notes.txt", "r") as f:
        notes = view_notes()
        return len(notes)

def view_notes():
    try:
        with open("notes.txt", "r") as f:
            content = f.read()
            notes = [note.strip() for note in content.split("---NOTE---") if note.strip()]

        return notes
    except FileNotFoundError:
        return []

def search_note(keyword):
    try:
        found = False
        if not keyword.strip():
            return

        if len(keyword.strip()) < 2:
            return []

        notes = view_notes()
        searched_note = []
        for note in notes:
            first_line = note.split("\n",1)[0]
            note_title = first_line.split("Title:",1)[1].strip()
            if keyword.lower() in note_title.lower():
                found = True
                searched_note.append(note)
        if not found:
                return
            
        return searched_note

    except FileNotFoundError:
        return


def delete_note(note_to_delete):
    try:
        found = False
        all_notes = view_notes()
        for index,note in enumerate(all_notes):
            if note == note_to_delete:
                del all_notes[index]
                found = True
                break
        if found:
            with open("notes.txt","w") as f:
                for notes in all_notes:
                    f.write(f"{notes}\n---NOTE---\n\n")
                return True
        return False
    
    except FileNotFoundError:
        return False

def clear_notes():
    try:
        with open("notes.txt","r+") as f:
            f.truncate(0)
    except FileNotFoundError:
        return  

