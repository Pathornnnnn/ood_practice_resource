class Song:
    """Class แทนข้อมูลเพลง"""
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def get_title(self):
        return self.title

    def __str__(self):
        return f"{self.title} - {self.artist}"


class PlaylistNode:
    """Node ใน Linked List สำหรับเก็บเพลง"""
    def __init__(self, song):
        self.song = song
        self.next = None

    def get_song(self):
        return self.song

    def get_next(self):
        return self.next
    
    def set_next(self, next_node):
        self.next = next_node


class Playlist:
    """Class แทนรายการเพลงทั้งหมด (จัดการ Linked List)"""
    def __init__(self):
        self.head = None
        self.count = 0

    def is_empty(self):
        return self.head is None

    def add_song(self, new_song):
        """เพิ่มเพลงใหม่ต่อท้ายรายการ"""
        new_node = PlaylistNode(new_song)
        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            while current.get_next() is not None:
                current = current.get_next()
            current.set_next(new_node)
        self.count += 1
        
    def remove_song(self, title):
        """ลบเพลงออกจากรายการตามชื่อ"""
        current = self.head
        previous = None

        if self.is_empty():
            return False

        # กรณีลบ Head
        if current.get_song().get_title() == title:
            self.head = current.get_next()
            self.count -= 1
            return True

        # กรณีลบ Node อื่นๆ
        while current is not None and current.get_song().get_title() != title:
            previous = current
            current = current.get_next()
        
        if current is not None:
            previous.set_next(current.get_next())
            self.count -= 1
            return True
        return False

    def display_playlist(self):
        """แสดงรายการเพลงทั้งหมด"""
        current = self.head
        i = 1
        if self.is_empty():
            print("Playlist ว่าง")
            return
        while current is not None:
            print(f"{i}. {current.get_song()}")
            current = current.get_next()
            i += 1


# --- Driver Code Example ---
print("\n--- Music Playlist Manager ---")
my_playlist = Playlist()
my_playlist.add_song(Song("Song A", "Artist 1"))
my_playlist.add_song(Song("Song B", "Artist 2"))
my_playlist.add_song(Song("Song C", "Artist 3"))

print("รายการปัจจุบัน:")
my_playlist.display_playlist()

print("\n--- ลบ Song B ---")
my_playlist.remove_song("Song B")

print("รายการหลังลบ:")
my_playlist.display_playlist()