# tạo 2 biến toàn cục bên ngoài
points_earned = 50
total_points = 100
# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
# sử dụng từ khóa global 
    global total_points 
# lấy tổng điểm cũ cộng thêm điểm mới
    total_points = total_points + points_earned
    return total_points

# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)

# In ra kết quả
print("Đã cộng thêm", points_earned, "điểm.")
print("Tổng điểm hiện tại của khách hàng:", total_points)