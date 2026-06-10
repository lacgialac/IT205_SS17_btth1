current_playlist = [
    ["Shape Of You", "ED SHEERAN", ["Pop"], 1],
    ["Blinding Lights", "THE WEEKND", ["Pop", "Synthwave"], 2],
    ["See Tinh", "HOANG THUY LINH", ["V-Pop", "Dance"], 2],
    ["Nang Tho", "HOANG DUNG", ["Ballad", "V-Pop"], 2],
    ["Faded", "ALAN WALKER", ["EDM", "Electronic"], 2]
]
def add_music_to_playlist(current_playlist):
    total_genres=0
    song_title = input("nhap vao ten bai hat: ").strip().title()
    artist_name =input("nhap vao ten tac gia: ").strip().upper()

    if song_title =="" or artist_name=="":
        print("khong được để trống tên bài hát; ")
        return

    genres_string = input("danh sach the loai cach nhau boi dau phay: ")
    genres_string = genres_string.split(",")

    for i in range(len(genres_string)):
        genres_string[i] = genres_string[i].strip()
        total_genres+=1

    print("\n thông tin bài hát sau khi chuẩn hóa: ")
    print(f"name: {song_title}")
    print(f"name_astris: {artist_name}")
    print(f"thể loại: {genres_string}")
    print(f"số lượng thể lại của bài hát này là: {total_genres}")

    new_song=[song_title,artist_name,genres_string,total_genres]
    # current_playlist.append(new_song)
    return new_song

def sort_playlist():
    print("lac")
    
def compile_add_song_to_playlist(song):
    current_playlist.append(song)
    print(current_playlist)

def insert_song_by_index(song):
    pos=int(input("nhap vao vi tri muon chen: "))
    current_playlist.insert(pos,song)
    print(current_playlist)

def delete_song_by_name(name):
    for item in current_playlist:
        if item[0] == name:
            current_playlist.remove(item)
            return
    print("không tồn tại !")

def replace_title_song(current_playlist):
    search_keyword  = input("nhập vào key cần tiềm; ")
    replace_keyword = input("nhập vào từ khóa cần thay thế: ")

    for item in (current_playlist):
        if search_keyword in item[0]:
            item[0]= item[0].replace(search_keyword,replace_keyword)    
            # // String bất biến  với mấy hàm của nó phải gán lại mới được 
            return
        
    print(f"các bài hát đã được thay đổi: ")



def List_Operations(current_playlist):
    while True:
        print("====== QUẢN LÝ DANH SÁCH PHÁT ======")
        print("1. Chèn bài hát vào vị trí bất kỳ")
        print("2. Xóa bài hát theo tên chính xác")
        print("3. Xóa bài hát cuối cùng")
        print("4. Xem Playlist")
        print("5. Quay lại menu chính")
        print("=====================================")
        choice = input("chon chuc nang: ")
        if choice not in ["1","2","3","4","5"]:
            print("vui long nhap lai !")
            continue

        match choice:
            case "1":
                new_song=add_music_to_playlist(current_playlist)
                insert_song_by_index(new_song)

            case "2":
                name=input("nhập vào tên bài hát muốn xóa: ")
                delete_song_by_name(name)
            case "3":
                current_playlist.pop()
            case "4":
                for item in current_playlist:
                    print(f"{item}\n")
            case "5":
                break


while True: 
    width = 60

    print("=" * width)
    print("HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY".center(width))
    print("=" * width)
    print("1. Thêm bài hát mới & Phân tích dữ liệu")
    print("2. Quản lý danh sách phát")
    print("3. Tìm kiếm và thay thế tên bài hát")
    print("4. Sắp xếp danh sách phát")
    print("5. Thoát chương trình")
    print("=" * width)

    choice = input("Nhập lựa chọn của bạn: ")
    if choice not in ["1","2","3","4","5"]:
        print("vui long nhap lai !")
        continue

    match choice:
        case "1":
            new_song=add_music_to_playlist(current_playlist)
            compile_add_song_to_playlist(new_song)
        case "2":
            List_Operations(current_playlist)

        case "3":
            replace_title_song(current_playlist)

        case "5":
            sort_playlist(current_playlist)

        case "5":
            print("mai bai")
            break
