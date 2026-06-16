class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price
    
    def drink_status(self):
        if self.is_available:
            return "Đang bán"
        else:
            return "Ngừng bán"
  
    def toggle_available(self):
        self.is_available = not self.is_available
    
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def display_menu(list):
    if len(list) == 0:
        print("menu trống")
    else:
        print("--- DANH SÁCH ĐỒ UỐNG ---")
        print(f"{'Mã món':<6} | {'Tên món':<25} | {'Giá bán':<15} | {'Trạng thái'}")

        for drink in list:
            print(f"{drink.code:<6} | {drink.name:<25} | {drink.price:<15} | {drink.drink_status()}")
        
def add_drink(list):
    search_id = input("Nhập mã món: ").strip().upper()

    for drink in list:
        if search_id == drink.code:
            print("Mã món đã tồn tại trong hệ thống!")
            return
        
    name = input("Nhập tên món: ").strip().capitalize()

    while True:
        try:
            price = int(input("Nhập giá bán: "))

            if price <= 0:
                print("Giá bán không hợp lệ!")
                continue
            break
        except ValueError:
            print("Giá bán không hợp lệ!")
            continue

    new_drink = Drink(search_id, name, price)

    list.append(new_drink)

    print(f"Thành công: Đã thêm món {name} vào thực đơn!")

def update_status(list):
    search_id = input("Nhập mã món: ").strip().upper()
    flag = False

    for drink in list:
        if search_id == drink.code:
            flag = True
            drink.toggle_available()

            print(f"Đã cập nhật trạng thái món {search_id}.")
            print(f"Trạng thái hiện tại: {drink.drink_status()}")
            break
    if not flag:
        print("mã không tồn tại")
        return

def main():
    while True:
        print("""
        === HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===
        1. Xem danh sách đồ uống
        2. Thêm đồ uống mới
        3. Cập nhật trạng thái kinh doanh
        4. Thoát chương trình
        ==============================================
        """)

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                display_menu(menu)
            case "2":
                add_drink(menu)
            case "3":
                update_status(menu)
            case "4":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
                break
            case _:
                print("Lựa chọn không hợp lệ !!!")
main()
