'''
Endpoint hiện tại có Path Parameter không?
->Có. Endpoint hiện tại đã khai báo đúng cú pháp Path Parameter nhờ cặp dấu ngoặc nhọn {status}.

Path Parameter trong bài này là gì?
->Tham số đường dẫn trong bài này chính là {status}.

Khi gọi /orders/status/pending, biến status nhận giá trị gì?
->Biến status trong hàm get_orders_by_status sẽ nhận giá trị là chuỗi (string): "pending".

Vì sao API hiện tại trả về sai dữ liệu?
->Vì trong thân hàm xử lý, hệ thống chỉ nhận giá trị của biến status từ URL nhưng hoàn toàn không sử dụng nó để thực hiện bất kỳ thao tác so sánh hay lọc (filter) dữ liệu nào.

Dòng code nào đang khiến API bỏ qua giá trị status?
Dòng code trực tiếp gây ra lỗi logic này là:
->return orders
->Dòng này lập tức trả về toàn bộ danh sách orders gốc mà không hề sàng lọc.
'''


from fastapi import FastAPI

app = FastAPI()

# định nghĩa các trạng thái hợp lệ
    
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")

def get_orders_by_status(status: str):
    
    valid_statuses = ["pending", "paid", "cancelled"]
    
    if status not in valid_statuses:
        return{
            "message": "Trạng thái đơn hàng không hợp lệ"
        }
    
    filter_order = [order for order in orders if order["status"] == status]
    
    return filter_order