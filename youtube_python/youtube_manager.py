import json

def load_data():
    try:
        with open('/Users/aditya/Desktop/AI Agent/Python/youtube_python/Youtube.txt','r') as file:
            print("File fetched successfully")
            data = json.load(file)
            return data
    except FileNotFoundError:
        print("File not found")
        return []
           
def save_data_helper(videos):
            with open('/Users/aditya/Desktop/AI Agent/Python/youtube_python/Youtube.txt','w') as file:
                json.dump(videos,file) 


def list_all_videos(videos):
    print("\n")
    print("Listing all Youtube Videos")
    print("*"*70)
    print("\n")
    for idx ,video in enumerate(videos,start = 1):
        print(f"{idx}. {video['name']} of length {video['time']}")
    print("\n")
    print("*"*70)
    

def add_video(videos):
    video_name = input("Enter the video name : ")
    time = input("Enter the video time : ")
    print("\t")
    videos.append({'name':video_name,'time':time})
    save_data_helper(videos)

def update_video(videos):
    list_all_videos(videos)
    print("\n")
    idx = int(input("Enter the index of the video to update: "))
    if idx>=1 and idx <= len(videos):
        
        name = input("Enter the new video name : ")
        print("\t")
        time = input("Enter the new video time : ")
        print("\t")
        
        videos[idx-1] ={'name':name,'time': time}
        
        save_data_helper(videos)

    else:
        print("Invalid Index,Please Try Again")    

def delete_video(videos):
    list_all_videos(videos)
    print("\n")
    
    idx = int(input("Enter the video number to be deleted"))
    print("\t")
    if idx>=1 and idx<= len(videos):
        videos.pop(idx-1)
        save_data_helper(videos)

    else:
        print("Invalid Index,Please Try Again")    

def main():
    videos = load_data()

    while True:
        print("\n Youtube Manager | Choose an option")
        print("1. List all youtube video")
        print("2. Add a youtube video")
        print("3. Update a youtube video")
        print("4. Delete a youtube video")
        print("5. Exit")
        choice = input("Enter your choice: ")
        print("\t")
        

        match choice:
            case "1":
                list_all_videos(videos)

            case "2":
                add_video(videos)

            case "3":
                update_video(videos) 

            case "4":
                delete_video(videos)

            case "5":
                break

            case _:
                print("Invalid Choice, Please Try Again")            

if __name__ == "__main__":
    main()    