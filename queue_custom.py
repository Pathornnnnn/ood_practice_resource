# ใช้โครงสร้าง Queue มาตรฐานของภาษา (เช่น List หรือ collections.deque ใน Python)
from collections import deque

class Customer:
    """Class แทนลูกค้าที่ต้องการรับบริการ"""
    def __init__(self, id, service_time):
        self.id = id
        self.service_time = service_time
        self.arrival_time = 0 # เวลาที่ลูกค้าเข้าคิว

    def set_arrival_time(self, time):
        self.arrival_time = time
    
    def get_id(self):
        return self.id

    def get_service_time(self):
        return self.service_time
        
    def __str__(self):
        return f"Customer {self.id} (Service Time: {self.service_time})"


class ServiceQueue:
    """Class จัดการคิวลูกค้า (Queue Logic)"""
    def __init__(self):
        # ใช้ deque เพื่อให้มีประสิทธิภาพในการเพิ่ม/ลบจากหัว/ท้าย (Queue Operations)
        self.queue = deque() 
        self.next_id = 1 # หมายเลขคิวถัดไป

    def add_customer(self, service_time, current_time):
        """เพิ่มลูกค้าเข้าคิว (Enqueue)"""
        new_customer = Customer(self.next_id, service_time)
        new_customer.set_arrival_time(current_time)
        self.queue.append(new_customer)
        self.next_id += 1
        print(f"-> ลูกค้า {new_customer.get_id()} เข้าคิวแล้ว.")
        return new_customer

    def next_customer(self):
        """ดึงลูกค้าคนแรกออกจากคิว (Dequeue)"""
        if self.queue:
            return self.queue.popleft() # popleft คือ Dequeue ใน deque
        return None

    def is_empty(self):
        return len(self.queue) == 0


class Server:
    """Class แทนผู้ให้บริการ"""
    def __init__(self, id):
        self.id = id
        self.is_busy = False
        self.current_customer = None
        self.service_ends_at = 0 # เวลาที่บริการจะเสร็จสิ้น

    def start_service(self, customer, current_time):
        """เริ่มให้บริการลูกค้าคนใหม่"""
        if customer and not self.is_busy:
            self.current_customer = customer
            self.is_busy = True
            self.service_ends_at = current_time + customer.get_service_time()
            print(f"Server {self.id}: เริ่มบริการ {customer} (เสร็จสิ้นที่: {self.service_ends_at})")
            return True
        return False

    def check_finish(self, current_time):
        """ตรวจสอบว่าบริการเสร็จสิ้นหรือยัง"""
        if self.is_busy and current_time >= self.service_ends_at:
            print(f"Server {self.id}: เสร็จสิ้นบริการ {self.current_customer.get_id()}")
            self.is_busy = False
            self.current_customer = None
            return True
        return False

# --- Driver Code Example ---
print("\n--- Customer Service Queue System (Simulation) ---")
q = ServiceQueue()
server1 = Server(1)
current_time = 0

# Time 0: ลูกค้า 1 เข้ามา
current_time = 0
cust1 = q.add_customer(service_time=5, current_time=current_time)
server1.start_service(q.next_customer(), current_time)

# Time 2: ลูกค้า 2 เข้ามา
current_time = 2
cust2 = q.add_customer(service_time=3, current_time=current_time)

# Time 5: ลูกค้า 1 เสร็จ
current_time = 5
if server1.check_finish(current_time):
    # เริ่มบริการลูกค้าถัดไปจากคิว
    server1.start_service(q.next_customer(), current_time)

# Time 8: ลูกค้า 2 เสร็จ
current_time = 8
server1.check_finish(current_time)