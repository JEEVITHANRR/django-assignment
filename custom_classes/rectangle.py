"""
custom_classes/rectangle.py
============================
Topic 2 – Custom Classes in Python

Implements a Rectangle class that:
  1. Accepts length (int) and width (int) as constructor arguments.
  2. Is ITERABLE – supports Python's for-loop / iter() / next() protocol.
  3. Iteration yields exactly two dictionaries in order:
       First  iteration → {'length': <value>}
       Second iteration → {'width':  <value>}

---
HOW THE ITERATOR PROTOCOL WORKS IN PYTHON
------------------------------------------
Python calls two special (dunder) methods to make an object iterable:

  __iter__(self)
      Must return an *iterator* object.
      Returning `self` makes the object its own iterator.
      We reset an internal counter (_index) here so each new for-loop
      starts from the beginning.

  __next__(self)
      Called by Python on every iteration step.
      Must return the next value OR raise StopIteration when exhausted.
      We use _index to track which "field" to yield next:
        _index == 0  →  {'length': self.length}
        _index == 1  →  {'width':  self.width}
        _index >= 2  →  raise StopIteration  (no more items)

This is identical to how Python's built-in list, range, etc. work
under the hood.
"""


class Rectangle:
    """
    Represents a rectangle with an iterable interface.

    Usage
    -----
    rect = Rectangle(10, 5)
    for dimension in rect:
        print(dimension)

    Output:
        {'length': 10}
        {'width': 5}
    """

    def __init__(self, length: int, width: int):
        """
        Parameters
        ----------
        length : int  – The length of the rectangle.
        width  : int  – The width of the rectangle.
        """
        self.length = length
        self.width = width
        # _index tracks position during iteration; reset in __iter__
        self._index = 0

    # ------------------------------------------------------------------
    # Iterator protocol
    # ------------------------------------------------------------------

    def __iter__(self):
        """
        Called when Python needs an iterator (e.g. start of a for-loop).
        Resets _index so the object can be iterated multiple times.
        Returns self because Rectangle IS its own iterator.
        """
        self._index = 0   # Reset so re-iteration works correctly
        return self

    def __next__(self):
        """
        Called on each step of iteration.
        Returns the next dimension dict or raises StopIteration.
        """
        if self._index == 0:
            self._index += 1
            return {'length': self.length}

        elif self._index == 1:
            self._index += 1
            return {'width': self.width}

        else:
            # Signal that iteration is complete
            raise StopIteration

    # ------------------------------------------------------------------
    # Utility helpers (not required by assignment, good practice)
    # ------------------------------------------------------------------

    def area(self) -> int:
        """Returns the area of the rectangle."""
        return self.length * self.width

    def perimeter(self) -> int:
        """Returns the perimeter of the rectangle."""
        return 2 * (self.length + self.width)

    def __repr__(self) -> str:
        return f"Rectangle(length={self.length}, width={self.width})"


# ---------------------------------------------------------------------------
# Demo / manual test – run directly:  python rectangle.py
# ---------------------------------------------------------------------------
if __name__ == '__main__':
    print("=" * 50)
    print("  Topic 2 – Rectangle Iterator Demo")
    print("=" * 50)

    rect = Rectangle(10, 5)
    print(f"\nCreated: {rect}")

    print("\n--- Iterating with for-loop ---")
    for dimension in rect:
        print(dimension)

    print("\n--- Iterating manually with iter() / next() ---")
    iterator = iter(rect)          # calls __iter__
    print(next(iterator))          # calls __next__ → {'length': 10}
    print(next(iterator))          # calls __next__ → {'width':  5}
    # next(iterator) here would raise StopIteration

    print("\n--- Re-iterating (proves _index is reset) ---")
    for dimension in rect:         # __iter__ resets _index to 0
        print(dimension)

    print("\n--- Unpacking ---")
    length_dict, width_dict = rect
    print(f"length_dict = {length_dict}")
    print(f"width_dict  = {width_dict}")

    print(f"\nArea      : {rect.area()}")
    print(f"Perimeter : {rect.perimeter()}")
    print()
