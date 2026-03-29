class Node:
    __slots__ = ("digit", "next")

    def __init__(self, digit, next=None):
        self.digit = digit
        self.next = next


class BigInteger:
    def __init__(self, value="0"):
        self.head = None
        self._from_string(value)

    # ========================
    # INTERNAL HELPERS
    # ========================
    def _from_string(self, s):
        s = s.strip()
        if not s.isdigit():
            raise ValueError("Only non-negative integers supported")

        self.head = None
        for ch in reversed(s):
            self.head = Node(int(ch), self.head)

        self.head = self._reverse(self.head)

    def _reverse(self, node):
        prev = None
        while node:
            nxt = node.next
            node.next = prev
            prev = node
            node = nxt
        return prev

    def _clone(self):
        curr = self.head
        dummy = Node(0)
        tail = dummy
        while curr:
            tail.next = Node(curr.digit)
            tail = tail.next
            curr = curr.next
        clone = BigInteger()
        clone.head = dummy.next
        return clone

    def __str__(self):
        digits = []
        curr = self.head
        while curr:
            digits.append(str(curr.digit))
            curr = curr.next
        return ''.join(digits) if digits else "0"

    # ========================
    # CORE OPERATIONS
    # ========================
    def _add(self, other):
        p = self._reverse(self.head)
        q = self._reverse(other.head)

        carry = 0
        dummy = Node(0)
        tail = dummy

        while p or q or carry:
            d1 = p.digit if p else 0
            d2 = q.digit if q else 0

            total = d1 + d2 + carry
            carry = total // 10

            tail.next = Node(total % 10)
            tail = tail.next

            p = p.next if p else None
            q = q.next if q else None

        result = BigInteger()
        result.head = self._reverse(dummy.next)
        return result

    def _mul_digit(self, digit):
        p = self._reverse(self.head)
        carry = 0
        dummy = Node(0)
        tail = dummy

        while p or carry:
            d = p.digit if p else 0
            total = d * digit + carry
            carry = total // 10

            tail.next = Node(total % 10)
            tail = tail.next

            p = p.next if p else None

        result = BigInteger()
        result.head = self._reverse(dummy.next)
        return result

    def _shift_left(self, count):
        for _ in range(count):
            new = Node(0)
            new.next = self.head
            self.head = new
        return self

    def _multiply(self, other):
        p = self._reverse(other.head)

        result = BigInteger("0")
        shift = 0

        while p:
            temp = self._mul_digit(p.digit)
            temp = temp._shift_left(shift)
            result = result._add(temp)

            shift += 1
            p = p.next

        return result

    # ========================
    # OPERATOR OVERLOAD
    # ========================
    def __iadd__(self, other):
        res = self._add(other)
        self.head = res.head
        return self

    def __isub__(self, other):
        raise NotImplementedError("Subtraction not implemented (challenge 😈)")

    def __imul__(self, other):
        res = self._multiply(other)
        self.head = res.head
        return self

    def __floordiv__(self, other):
        raise NotImplementedError("Division is intentionally omitted")

    def __imod__(self, other):
        raise NotImplementedError("Modulo is intentionally omitted")

    def __ilshift__(self, n):
        return self._shift_left(n)

    def __irshift__(self, n):
        raise NotImplementedError("Right shift not implemented")

    def __iand__(self, other):
        raise NotImplementedError("Bitwise AND not implemented")