"""Nghiệp vụ hàng chờ nhận hàng tại bưu cục Viettel Post.

Hàng chờ là danh sách liên kết đơn có head (khách được gọi tiếp theo) và tail (khách vừa lấy số).
Mỗi node giữ một số thứ tự dạng "VP001". Không dùng list Python để lưu hàng chờ.
"""

EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để lấy"


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class WaitingLine:
    """Danh sách liên kết đơn có head, tail; issued là số lượt đã cấp số."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.issued = 0

    def to_text(self):
        """Có sẵn. Chuỗi dạng "VP001 -> VP002 -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_last(self, value):
        """Nối một node vào cuối hàng trong O(1)."""
        node = Node(value)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def remove_first(self):
        """Lấy giá trị đầu hàng; báo lỗi nếu hàng rỗng."""
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return value

    def count(self):
        """Đếm node bằng cách duyệt từ head trong O(n)."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        """Trả về vị trí từ 0 của lần xuất hiện đầu tiên, hoặc None."""
        index = 0
        current = self.head
        while current is not None:
            if current.value == value:
                return index
            index += 1
            current = current.next
        return None

    def remove(self, value):
        """Xóa lần xuất hiện đầu tiên và giữ đúng head, tail trong O(n)."""
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                if self.head is None:
                    self.tail = None
                return True
            previous = current
            current = current.next
        return False



def take_ticket(line):
    """Cấp mã kế tiếp và nối khách vào cuối hàng."""
    line.issued += 1
    value = f"VP{line.issued:03d}"
    line.add_last(value)
    return value


def make_line():
    """Có sẵn. Hàng chờ mẫu: đã cấp VP001 đến VP004."""
    line = WaitingLine()
    for _ in range(4):
        take_ticket(line)
    return line


def normalize(text):
    """Chuẩn hóa mã; chỉ nhận VP theo sau bởi đúng ba chữ số ASCII."""
    value = text.strip().upper()
    if len(value) != 5 or value[:2] != "VP" or not value[2:].isascii() or not value[2:].isdigit():
        raise ValueError("Số thứ tự phải có dạng VP và 3 chữ số")
    return value


def call_next(line):
    """Lấy khách đầu hàng."""
    return line.remove_first()


def position(line, text):
    """Tra vị trí 1-based của mã trong hàng."""
    value = normalize(text)
    index = line.find(value)
    if index is None:
        raise ValueError(f"Không có số {value} trong hàng chờ")
    return index + 1


def leave(line, text):
    """Xóa khách khỏi hàng với mã đã chuẩn hóa."""
    value = normalize(text)
    if not line.remove(value):
        raise ValueError(f"Không có số {value} trong hàng chờ")
    return value
