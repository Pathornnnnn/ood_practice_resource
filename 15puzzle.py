class Board:
    """Class แทนกระดานเกม 4x4 จัดการ State ของกระเบื้อง"""
    def __init__(self, initial_grid):
        self.grid = initial_grid
        self.size = 4

    def display(self):
        """แสดงผลกระดานปัจจุบัน"""
        print("-" * (self.size * 4 + 1))
        for row in self.grid:
            print("| " + " | ".join(f"{val:2}" if val != 0 else "  " for val in row) + " |")
            print("-" * (self.size * 4 + 1))

    def find_empty_position(self):
        """ค้นหาตำแหน่ง (r, c) ของช่องว่าง (ค่า 0)"""
        for r in range(self.size):
            for c in range(self.size):
                if self.grid[r][c] == 0:
                    return r, c
        return -1, -1

    def is_move_valid(self, r, c):
        """ตรวจสอบว่าชิ้นส่วนที่ตำแหน่ง (r, c) เลื่อนได้หรือไม่"""
        # ตรวจสอบขอบเขต
        if not (0 <= r < self.size and 0 <= c < self.size):
            return False
            
        empty_r, empty_c = self.find_empty_position()
        
        # ตรวจสอบว่าอยู่ติดกับช่องว่างหรือไม่ (ห่างกัน 1 ในแนวใดแนวหนึ่งเท่านั้น)
        # abs(dr) + abs(dc) == 1 หมายถึง เลื่อนได้ในแนวตั้งหรือแนวนอน 1 ช่อง
        return abs(r - empty_r) + abs(c - empty_c) == 1

    def move_tile(self, r, c):
        """ดำเนินการเลื่อนชิ้นส่วน (r, c) ถ้าสามารถทำได้"""
        if self.is_move_valid(r, c):
            empty_r, empty_c = self.find_empty_position()
            
            # สลับค่าระหว่าง self.grid[r][c] กับช่องว่าง
            self.grid[empty_r][empty_c] = self.grid[r][c]
            self.grid[r][c] = 0
            return True
        return False


class Game:
    """Class ควบคุมการไหลของเกม"""
    def __init__(self, initial_grid):
        self.board = Board(initial_grid)
        # สถานะที่เรียงสมบูรณ์ (1..15, 0)
        self.solved_state = [
            [1, 2, 3, 4], 
            [5, 6, 7, 8], 
            [9, 10, 11, 12], 
            [13, 14, 15, 0]
        ]

    def check_win(self):
        """ตรวจสอบว่ากระดานเรียงสมบูรณ์หรือไม่"""
        return self.board.grid == self.solved_state
    
    def play(self, tile_r, tile_c):
        """รับอินพุตการเคลื่อนที่และดำเนินการ"""
        if self.board.move_tile(tile_r, tile_c):
            print(f"เลื่อนกระเบื้องที่ ({tile_r}, {tile_c}) เรียบร้อย")
        else:
            print(f"การเคลื่อนที่ไปยัง ({tile_r}, {tile_c}) ไม่ถูกต้อง")

# --- Driver Code Example ---
# initial = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 15, 14, 0]] # solvable but mixed
initial = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 0, 15]] # ตัวอย่างที่ 0 และ 15 สลับกัน (ง่าย)

print("--- 15 Puzzle Game ---")
puzzle = Game(initial)
puzzle.board.display()

# ลองเลื่อนกระเบื้อง 15 (ที่ตำแหน่ง 3, 3)
print("\n--- ลองเลื่อนกระเบื้อง (3, 3) ---")
puzzle.play(3, 3)
puzzle.board.display()

# ลองเลื่อนกระเบื้อง 14 (ที่ตำแหน่ง 3, 1) - ควรจะไม่ได้
print("\n--- ลองเลื่อนกระเบื้อง (3, 1) ---")
puzzle.play(3, 1)
puzzle.board.display()

print(f"\nเกมจบหรือยัง: {puzzle.check_win()}")