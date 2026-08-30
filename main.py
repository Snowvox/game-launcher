import mysql.connector as sql
import subprocess
import os


def connect_db():
    return sql.connect(
        host='localhost',
        user='root',
        password='Winter',
        database='game_launcher'
    )


def launch_game():
    gname = input(r"Enter the game you want to launch: ")

    db = connect_db()
    cursor = db.cursor()

    query = "SELECT game_path FROM games WHERE game_name = %s"
    cursor.execute(query, (gname,))

    result = cursor.fetchone()

    cursor.close()
    db.close()

    if result:
        gpath = result[0]
        print("Launching", gpath, "...")
        subprocess.run([gpath])
    else:
        print("\nNo game found with the name", gname)


def add_game():
    gname = input(r"Enter the game you want to add: ")
    gpath = get_valid_path()

    db = connect_db()
    cursor = db.cursor()

    query = "SELECT * FROM games WHERE game_name = %s"
    cursor.execute(query, (gname,))
    if cursor.fetchone():
        print("\nGame already exists in the database.")
        return

    query = "INSERT INTO games (game_name, game_path) VALUES (%s, %s)"
    values = (gname, gpath)

    cursor.execute(query, values)

    db.commit()
    cursor.close()
    db.close()

    print("\nGame", gname, "added successfully.")


def view_games():
    db = connect_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM games")
    result = cursor.fetchall()

    if len(result) == 0:
        print("\nNo games found.")
    else:
        print("\nAvailable Games:")
        for game in result:
            print(game[0])

    cursor.close()
    db.close()


def edit_path():
    gname = input(r"Enter the game you want to edit: ")

    db = connect_db()
    cursor = db.cursor()

    query = "SELECT game_path FROM games WHERE game_name = %s"
    cursor.execute(query, (gname,))

    result = cursor.fetchone()

    if result:
        epath = get_valid_path()

        query = "UPDATE games set game_path = %s WHERE game_name = %s"
        values = (epath, gname)

        cursor.execute(query, values)
        print("\nGame's executable changed successfully.")

        while True:
            print("Do you want to change the game name: ")
            print("1. Yes")
            print("2. No")
            choice = input("Choose an option (1-2): ")

            if choice == '1':
                edit_name()
            elif choice == '2':
                break
            else:
                print("\nInvalid choice, returning....")
    else:
        print("\nNo game found with name", gname)

    db.commit()
    cursor.close()
    db.close()


def edit_name():
    gname = input(r"Enter the game you want to edit: ")

    db = connect_db()
    cursor = db.cursor()

    query = "SELECT game_path FROM games WHERE game_name = %s"
    cursor.execute(query, (gname,))

    result = cursor.fetchone()

    if result:
        ename = input(r"Enter the new game name: ")

        query = "UPDATE games set game_name = %s WHERE game_name = %s"
        values = (ename, gname)

        cursor.execute(query, values)
        print("\nGame name changed successfully.")
    else:
        print("\nNo game found with name", gname)

    db.commit()
    cursor.close()
    db.close()


def del_game():
    gname = input(r"Enter the game name you want to remove: ")

    db = connect_db()
    cursor = db.cursor()

    query = "SELECT * FROM games WHERE game_name = %s"
    cursor.execute(query, (gname,))
    result = cursor.fetchone()

    if result:
        print("\nAre you sure you want to delete the game ", gname, "?")
        print("1. Yes")
        print("2. No")
        choice = input("Choose an option (1-2): ")

        if choice == '1':
            query = "DELETE FROM games WHERE game_name = %s"
            cursor.execute(query, (gname,))
            db.commit()
            print("\nGame ", gname, "deleted successfully.")
        else:
            print("\nDeletion canceled.")
    else:
        print(f"\nNo game found with the name ", gname, ".")

    cursor.close()
    db.close()


def get_valid_path():
    while True:
        gpath = input(r"Enter the full path of the game's executable: ")
        if not gpath.endswith('.exe') or not os.path.exists(gpath):
            print("\nInvalid game path. ")
            print("Please ensure the path is correct and ends with '.exe'.")
        else:
            return gpath


def main_menu():
    while True:
        print("\n--- Game Launcher ---")
        view_games()
        print("\n1. Launch a game")
        print("2. Manage games")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            launch_game()
        elif choice == '2':
            while True:
                print("\n--- Game Launcher ---")
                print("\n3.1 Add a game")
                print("3.2 Edit game's name")
                print("3.3 Edit game's executable")
                print("3.4 Remove a game")
                print("3.5 Back to Main Menu")
                choice = input("Choose an option (1-5): ")

                if choice == '1':
                    add_game()
                elif choice == '2':
                    edit_name()
                elif choice == '3':
                    edit_path()
                elif choice == '4':
                    del_game()
                elif choice == '5':
                    break
                else:
                    print("\nInvalid choice, please try again.")
        elif choice == '3':
            print("\nExiting the launcher....")
            break
        else:
            print("\nInvalid choice, please try again.")


if __name__ == "__main__":
    main_menu()
