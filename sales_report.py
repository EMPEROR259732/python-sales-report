"""小店銷售報表自動化（Python 作品）
讀取訂單資料，自動統計總營業額、熱銷商品與平均客單價。
"""
from collections import Counter

orders = [
    {"customer": "小明", "item": "牛肉麵", "qty": 2, "price": 180},
    {"customer": "小華", "item": "雞湯麵", "qty": 1, "price": 150},
    {"customer": "小明", "item": "麻醬拌麵", "qty": 1, "price": 90},
    {"customer": "阿美", "item": "牛肉麵", "qty": 1, "price": 180},
]

def main():
    total = sum(o["qty"] * o["price"] for o in orders)
    items = Counter()
    for o in orders:
        items[o["item"]] += o["qty"]
    print("===== 小店銷售報表 =====")
    print(f"訂單數：{len(orders)} 筆")
    print(f"總營業額：NT${total}")
    print(f"平均客單價：NT${total / len(orders):.0f}")
    print("熱銷排行：")
    for item, qty in items.most_common():
        print(f"  {item}：{qty} 份")

if __name__ == "__main__":
    main()
