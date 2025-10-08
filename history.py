class Document:
    """Class แทนเอกสาร (State)"""
    def __init__(self, initial_content=""):
        self.content = initial_content

    def get_content(self):
        return self.content

    def set_content(self, new_content):
        self.content = new_content
        
    def __str__(self):
        return f"Document: '{self.content}'"


class HistoryManager:
    """Class จัดการประวัติ Undo/Redo ด้วย Stack"""
    def __init__(self):
        self.undo_stack = []  # LIFO: สถานะที่ผ่านมา
        self.redo_stack = []  # LIFO: สถานะที่ถูกยกเลิก

    def save_state(self, document):
        """บันทึกสถานะปัจจุบันของเอกสารก่อนการเปลี่ยนแปลง"""
        # บันทึกเนื้อหาปัจจุบันเข้า undo_stack และเคลียร์ redo_stack
        self.undo_stack.append(document.get_content())
        self.redo_stack.clear()
        print("-> สถานะปัจจุบันถูกบันทึกแล้ว")
        
    def undo(self, document):
        """ย้อนกลับไปยังสถานะก่อนหน้า"""
        if not self.undo_stack:
            print("ไม่สามารถ Undo ได้: ไม่มีประวัติย้อนหลัง")
            return False

        # Pop สถานะล่าสุด, Push สถานะปัจจุบันเข้า redo_stack, และ Update document
        state_to_undo = self.undo_stack.pop()
        self.redo_stack.append(document.get_content())
        document.set_content(state_to_undo)
        print(f"<- Undo เรียบร้อย. สถานะใหม่: {document.get_content()}")
        return True

    def redo(self, document):
        """ทำซ้ำสถานะที่ถูกยกเลิกไป"""
        if not self.redo_stack:
            print("ไม่สามารถ Redo ได้: ไม่มีสถานะยกเลิก")
            return False

        # Pop สถานะจาก redo_stack, Push สถานะปัจจุบันเข้า undo_stack, และ Update document
        state_to_redo = self.redo_stack.pop()
        self.undo_stack.append(document.get_content())
        document.set_content(state_to_redo)
        print(f"-> Redo เรียบร้อย. สถานะใหม่: {document.get_content()}")
        return True

# --- Driver Code Example ---
print("\n--- Undo/Redo System ---")
doc = Document("Version 1")
history = HistoryManager()

# 1. เปลี่ยน V1 -> V2
history.save_state(doc)
doc.set_content("Version 2: Added text")
print(doc)

# 2. เปลี่ยน V2 -> V3
history.save_state(doc)
doc.set_content("Version 3: Final edit")
print(doc)

# 3. Undo (V3 -> V2)
history.undo(doc)

# 4. Redo (V2 -> V3)
history.redo(doc)

# 5. เปลี่ยนแปลงใหม่ (V3 -> V4)
history.save_state(doc) # บันทึก V3
doc.set_content("Version 4: New branch")
print(doc)

# 6. ลอง Redo อีกครั้ง (ควรจะไม่ได้ เพราะ Redo Stack ถูกเคลียร์แล้วตอน save_state)
history.redo(doc)