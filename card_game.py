import random

class Card:
    """Class แทนไพ่หนึ่งใบ"""
    def __init__(self, rank, suit, value):
        self.rank = rank    # เช่น 'A', 'K', '2'
        self.suit = suit    # เช่น 'Club', 'Diamond'
        self.value = value  # เช่น 11, 10, 2 (สำหรับคะแนน)

    def get_info(self):
        return f"{self.rank} of {self.suit} ({self.value})"

    def __str__(self):
        return self.get_info()

    def __repr__(self):
        return self.get_info()


class Deck:
    """Class แทนสำรับไพ่ (ใช้ List เพื่อให้ Shuffle ง่าย)"""
    def __init__(self):
        # Attribute หลัก: List/Stack ที่เก็บ Object Card
        self.cards = [] 
        self.discard_pile = [] # กองไพ่ทิ้ง (เป็น Stack)
        self._initialize_deck()

    def _initialize_deck(self):
        """สร้างไพ่มาตรฐาน 52 ใบ"""
        Ranks = [str(n) for n in range(2, 11)] + ['J', 'Q', 'K', 'A']
        Suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        Values = [i for i in range(2, 11)] + [10, 10, 10, 11] # A=11

        for suit in Suits:
            for rank, value in zip(Ranks, Values):
                self.cards.append(Card(rank, suit, value))

    def shuffle(self):
        """สับไพ่ในสำรับ"""
        random.shuffle(self.cards)
        print("-> สำรับถูกสับเรียบร้อยแล้ว")

    def draw_card(self):
        """จั่วไพ่จากด้านบนของสำรับ (Pop จากท้าย List)"""
        if self.cards:
            return self.cards.pop()
        else:
            # ถ้าไพ่หมด ให้ Recycle จากกองทิ้ง
            print("--- ไพ่ในสำรับหมด! กำลังนำไพ่จากกองทิ้งกลับเข้ามา ---")
            self.recycle_discard_pile()
            if self.cards:
                return self.cards.pop()
            return None # ไม่มีไพ่เหลือเลย

    def add_to_discard(self, card):
        """ทิ้งไพ่ลงในกองทิ้ง (Push เข้า Stack)"""
        self.discard_pile.append(card)

    def recycle_discard_pile(self):
        """นำไพ่จากกองทิ้งกลับเข้าสำรับและสับไพ่"""
        if self.discard_pile:
            self.cards.extend(self.discard_pile) # นำไพ่ทั้งหมดกลับ
            self.discard_pile.clear()           # เคลียร์กองทิ้ง
            self.shuffle()
            
    def get_remaining_count(self):
        return len(self.cards)

    def get_discard_count(self):
        return len(self.discard_pile)


class Player:
    """Class แทนผู้เล่น"""
    def __init__(self, name):
        self.name = name
        self.hand = [] # ไพ่ในมือ (List)

    def draw(self, deck):
        """จั่วไพ่จากสำรับ"""
        card = deck.draw_card()
        if card:
            self.hand.append(card)
            print(f"{self.name} จั่วได้: {card}")
        return card

    def play_card(self, card_index, deck):
        """เล่นไพ่ใบที่ card_index (โยนลงกองทิ้ง)"""
        if 0 <= card_index < len(self.hand):
            card = self.hand.pop(card_index)
            deck.add_to_discard(card)
            print(f"{self.name} เล่นไพ่: {card} (นำลงกองทิ้ง)")
            return card
        return None

    def display_hand(self):
        print(f"--- {self.name}'s Hand ({len(self.hand)} ใบ) ---")
        for i, card in enumerate(self.hand):
            print(f"[{i}]: {card}")


# --- Driver Code Example ---
print("--- Card Game Deck Manager (OOD) ---")
deck = Deck()
deck.shuffle()

player1 = Player("Alice")
player2 = Player("Bob")

# 1. การแจกไพ่เริ่มต้น
print("\n--- แจกไพ่ 2 ใบให้ผู้เล่น ---")
player1.draw(deck)
player2.draw(deck)
player1.draw(deck)
player2.draw(deck)

# 2. สถานะปัจจุบัน
print(f"\nไพ่ที่เหลือในสำรับ: {deck.get_remaining_count()} ใบ")
player1.display_hand()
player2.display_hand()

# 3. ผู้เล่น Alice เล่นไพ่ใบแรกในมือ
print("\n--- Alice เล่นไพ่ ---")
player1.play_card(card_index=0, deck=deck)

# 4. สถานะหลังเล่น
print(f"\nไพ่ในกองทิ้ง: {deck.get_discard_count()} ใบ")
player1.display_hand()

# 5. ทดสอบการ Recycle (จำลองให้ไพ่ใกล้หมด)
print("\n--- ทดสอบการ Recycle ---")
# สมมติว่ามีไพ่เหลือ 48, 47, 46 ใบ
while deck.get_remaining_count() > 5:
    deck.cards.pop() # ลบไพ่ออกจาก deck โดยตรงเพื่อจำลองสถานการณ์

print(f"ไพ่ที่เหลือในสำรับ: {deck.get_remaining_count()} ใบ")
player1.draw(deck) # จั่วจนกว่าจะเหลือ 0
player2.draw(deck)

# เมื่อไพ่หมด และมีการจั่วอีกครั้ง ระบบจะ Recycle
player1.draw(deck) 
print(f"ไพ่ในกองทิ้งหลัง Recycle: {deck.get_discard_count()} ใบ")
print(f"ไพ่ที่เหลือในสำรับหลัง Recycle: {deck.get_remaining_count()} ใบ")