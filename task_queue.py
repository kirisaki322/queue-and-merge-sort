"""A FIFO queue and a simulation of a single worker."""

from collections import deque


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        """Remove the first item. Raise IndexError when the queue is empty."""
        return self._items.popleft()

    def is_empty(self):
        return not self._items

    def peek(self):
        """Return the first item. Raise IndexError when the queue is empty."""
        return self._items[0]


def simulate_tasks(tasks):
    """Return (name, start, finish) for tasks given as (name, duration)."""
    queue = Queue()
    for name, duration in tasks:
        if duration < 0:
            raise ValueError('task duration must be non-negative')
        queue.enqueue((name, duration))

    finished = []
    time = 0
    while not queue.is_empty():
        name, duration = queue.dequeue()
        end = time + duration
        finished.append((name, time, end))
        time = end
    return finished
