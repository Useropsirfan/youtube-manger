import json


def load_videos():
    try:
        with open('save.txt','r')as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def savethevideos(videos):
    with open('save.txt','w') as file:
        json.dump(videos, file)

def add_of_videos(videos):
    name=input("ENTER THE NAME:")
    time=input("ENTER THE TIME:")
    videos.append({"name":name,"time":time})
    savethevideos(videos)

def delete_of_videos(videos):
    list_of_videos(videos)
    d=int(input('ENTER THE VIDEO NUMBER WICH ONE YOU WANT TO DELETE: '))
    if 1<=d and d<=len(videos) :
        videos.pop(d)
        savethevideos(videos)
    else:
        print('INVAILED NUMBER YOU INSERT.❌ TRY AGAIN!')

def update_of_videos(videos):
    list_of_videos(videos)
    update=int(input('ENTER THE NUMBER WHICH ONE YOU WANT TO UPDATE: '))
    if 1<=update and update<=len(videos):
        name=input('ENTER THE NAME OF NEW VIDEO: ')
        time=input('ENTER THE NAME OF NEW VIDEO TIME: ')
        videos[update-1]={'name':name,'time':time}
        savethevideos(videos)
    else:
        print('INVAILED NUMBER YOU INSERT.❌ TRY AGAIN!')

def list_of_videos(videos):
    print("\n")
    print('*'*70)      
    for i, value in enumerate(videos,start=1):
        print(f'{i}.{value["name"]}--duration:{value['time']}')
    print("\n")
    print('*'*70)      
        
videos=load_videos()
def main():
    while True:
        print("1. list of videos")
        print("2. add a video")
        print("3. update  video")
        print("4. delete  video")
        print("5. exit  video")
        choise=input("ENTER THE YOUR CHOISE:")
       

        match choise:
            case "1":
                list_of_videos(videos)
            case "2":
                add_of_videos(videos)
            case "3":
                update_of_videos(videos)
            case "4":
                delete_of_videos(videos)
            case "5":
                break;
                 
            case _:
                print("invaild input")

if __name__ == "__main__":
 main()


