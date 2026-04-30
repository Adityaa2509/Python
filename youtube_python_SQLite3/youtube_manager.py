import sqlite3

conn = sqlite3.connect("youtube_manager.db")
cur = conn.cursor()

cur.execute('''CREATE TABLE IF NOT EXISTS videos 
            (id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            time TEXT NOT NULL)''')

def list_all_videos():
    cur.execute("SELECT * FROM videos")

    for row in cur.fetchall():
        print(f"{row[0]}. {row[1]} with time {row[2]}")

def add_video(name,time):
    cur.execute("INSERT INTO videos (name,time) VALUES (?,?)",(name,time))
    conn.commit()

def update_video(video_id,name,time):
    cur.execute("UPDATE videos set name = ?,time = ? WHERE id = ?",(name,time,video_id))
    conn.commit()

def delete_video(video_id):
    cur.execute("DELETE FROM videos WHERE id = ?",(video_id,))
    conn.commit()



def main():
    
    while True:
        print("\n Youtube Video Manager | Using DB")
        print("1. List All Videos")
        print("2. Add a video")
        print("3. Update a video")
        print("4. Delete a video")
        print("5. Exit")

        choice = input("Enter you choice : ")
        print("\t")

        match choice:
            case "1":
                list_all_videos()
            
            case "2":
                name = input("Enter the video name: ")
                time = input("Enter the video time: ")
                add_video(name,time)
            
            case "3":
                list_all_videos()
                print("\n")
                video_id = int(input("Enter the video Id of the videos to update: "))    
                name = input("Enter the Video name :" )
                time = input("Enter the video time: ")
                update_video(video_id,name,time)

            case "4":
                list_all_videos()
                print("\n")
                video_id = int(input("Enter the video id of the video to delete : "))
                delete_video(video_id)

            case "5":
                break;

            case _:
                print("Invalid choice,Please try again :")

    conn.close()

if __name__ == "__main__":
    main()

