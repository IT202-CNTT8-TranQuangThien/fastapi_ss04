'''
Vì sao API trả về 404 Not Found khi gọi GET /products/1
-> Do đang khai báo endpoint là một chuỗi cố định /products/product_id. FastAPI sẽ hiểu route này chỉ khớp chính xác với URL dạng văn bản là http://.../products/product_id.
-> Khi frontend gọi /products/1, FastAPI không tìm thấy endpoint nào khớp với cấu trúc đó nên sẽ trả về lỗi 404 Not Found.
Dòng code bị sai là:
-> @app.get("/products/product_id")
Vì sao /products/product_id không phải là Path Parameter?
-> Trong FastAPI, một biến đường dẫn bắt buộc phải được bọc trong cặp dấu ngoặc nhọn {}.
-> Nếu thiếu {} thì hệ thống sẽ coi product_id chỉ là một folder/đường dẫn tĩnh bình thường chứ không phải là một biến động.
Endpoint đúng cần sửa thành gì?
-> @app.get("/products/{product_id}")

'''

from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }
