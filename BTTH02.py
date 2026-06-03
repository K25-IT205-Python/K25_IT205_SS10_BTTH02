playlist = [
    ["001", "Shape of You", "Ed Sheeran", 234],
    ["002", "Building Lights", "Lindsey Stirling", 219],
    ["003", "Perfect", "Ed Sheeran", 263],
    ["004", "Come My Way", "Son Tung MTP", 300]
]

while True:
    print('''   ===== MENU QUẢN LÝ DANH SÁCH PHÁT NHẠC =====
1. Thêm bài hát vào danh sách phát.
2. Xem danh sách phát.
3. Xóa bài hát khỏi danh sách.
4. Sắp xếp danh sách phát.
5. Thoát chương trình.
    ''')
    choice = input("Nhập vào lựa chọn của bạn: ")
    match choice:
        case "1":
            print("--- THÊM BÀI HÁT ---")
            song_id = input("Nhập mã bài hát: ")
            song_name = input("Nhập tên bài hát: ")
            artist_name = input("Nhập tên nghệ sĩ: ")
            duration = int(input("Nhập thời lượng (giây): "))
            
            flag = False
            for i in range(len(playlist)):
                if (playlist[i][0] == song_id):
                    print("Mã bài hát đã tồn tại!")
                    flag = True
                    break
            if (flag == False):
                playlist.append([song_id, song_name, artist_name, duration])
                print("Đã thêm bài hát thành công!")
            print()

        case "2":
            print("--- DANH SÁCH PHÁT ---")
            print(" STT |  Mã |      Tên bài hát      |      Nghệ sĩ      | Thời lượng (giây) |")
            print("------------------------------------------------------------------------------------")
            
            for index, value in enumerate(playlist, start=1):
                print(f" {index}   | {playlist[index-1][0]}  | {playlist[index-1][1]:<20} | {playlist[index-1][2]:<17} | {playlist[index-1][3]}")
            print()

        case "3":
            delete_song_id = input("Nhập mã bài hát muốn xóa: ")
            flag = False
            for i in range(len(playlist)):
                if (playlist[i][0] == delete_song_id):
                    del playlist[i]
                    print("Đã xóa bài hát!")
                    flag = True
                    break
            if (flag == False):
                print("Không tìm thấy bài hát!")
            print()

        case "4":
            print("--- SẮP XếP DANH SÁCH PHÁ ---")
            print("1. Sắp xếp theo tên bài hát")
            print("2. Sắp xếp theo tên nghệ sĩ")
            print("3. Sắp xếp theo thời lượng")
            sort_choice = input("Nhập lựa chọn sắp xếp: ")
            
            if (sort_choice == "1"):
                playlist.sort(key=lambda x: x[1])
                print("Đã sắp xếp theo tên bài hát!")
            elif (sort_choice == "2"):
                playlist.sort(key=lambda x: x[2])
                print("Đã sắp xếp theo tên nghệ sĩ!")
            elif (sort_choice == "3"):
                playlist.sort(key=lambda x: x[3])
                print("Đã sắp xếp theo thời lượng!")
            else:
                print("Lựa chọn không hợp lệ!")
            print()

        case "5":
            print("Đã thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!!")
            print()
