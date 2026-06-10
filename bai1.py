# Chia cho 0 gây lỗi ZeroDivisionError và làm chương trình dừng
# Dữ liệu không hợp lệ (ví dụ "ba") gây lỗi ValueError khi dùng int()
# Không có try-except nên chương trình không xử lý được ngoại lệ và không thể tiếp tục chạy
player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")     
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def process_player_stats(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in player_stats:
        try:
            # Lấy dữ liệu
            name = player[0]
            kills = int(player[1])
            deaths = int(player[2])
            assists = int(player[3])
            # Tính KDA
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue


# Chạy hệ thống
process_player_stats(player_stats)