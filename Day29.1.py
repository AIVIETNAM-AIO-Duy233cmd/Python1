import json

notes = []

def add_note():
    note = input("Enter note: ")
    notes.append(note)
    print("Note added successfully!")

def view_notes():
    print(notes)

def search_note():
    note_search = input("Enter note to search: ")
    if note_search in notes:
        print("Note found!")
    else:
        print("Note not found.")

def delete_note():
    note_delete = input("Enter note to delete: ")
    if note_delete in notes:
        notes.remove(note_delete)
        print("Note deleted successfully!")
    else:
        print("Note not found.")

def save_notes():
    with open("notes1.json", "w") as f:
        json.dump(notes, f)
    print("Notes saved successfully!")

def load_notes():
    try:
        with open("notes1.json", "r") as f:
            notes = json.load(f)
        print("Notes loaded successfully!")
    except FileNotFoundError:
        print("No saved notes found.")

def main():
    while True:
        print("1.Add note")
        print("2.View notes")
        print("3.Search note")
        print("4.Delete note")
        print("5.Save notes")
        print("6.Load notes")
        print("7.Exit")
        c = input("Enter your choice: ")

        if c == "1":
            add_note()  
        elif c == "2":
            view_notes()   
        elif c == "3":
            search_note()
        elif c == "4":
            delete_note()   
        elif c == "5":
            save_notes()
        elif c == "6":  
            load_notes()
        elif c == "7":
            print("Exit")
            break

       
if __name__ == "__main__":
    main()