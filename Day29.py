import json

notes = []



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
        title = input("Enter note title: ")
        content = input("Enter note content: ")
        notes.append({"title": title, "content": content})
        print("Note added successfully!")
    elif c == "2":
        for note in notes:
            print(f"Title: {note['title']}, Content: {note['content']}")

        if not notes:
            print("No notes available.")
    elif c == "3":
        note_search = input("Enter note title to search: ")
        for note in notes:
            if note['title'] == note_search:
                print(f"Title: {note['title']}, Content: {note['content']}")
                break
        else:
            print("Note not found.")
       
    elif c == "4":
        note_delete = input("Enter note title to delete: ")
        for note in notes:
            if note['title'] == note_delete:
                notes.remove(note)
                print("Note deleted successfully!")
                break
        else:
            print("Note not found.")
    
    elif c == "5":
       file = open("notes.json", "a")
       file.write(json.dumps(notes, indent=4))
       file.close()
       print("Notes saved successfully!")

    elif c == "6":
        try:
            with open("notes.json", "r") as file:
                notes = json.load(file)
            print("Notes loaded successfully!")
        except FileNotFoundError:
            print("No saved notes found.")
    elif c == "7":
        print("Exit")
        break