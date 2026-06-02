# Django Trainee Assignment – JEEVITHANRR

A complete submission for the Django Trainee technical assignment covering:

- **Topic 1**: Django Signals (synchronous execution, threading, transactions)
- **Topic 2**: Custom Python Classes (Rectangle iterator)

---

## 📁 Project Structure

```
django_assignment/
├── manage.py
├── requirements.txt
├── README.md
│
├── django_project/              # Django project config
│   ├── __init__.py
│   ├── settings.py
│   └── urls.py
│
├── signals_demo/                # Django app: signal demonstrations
│   ├── __init__.py
│   ├── apps.py                  # Registers signals on app startup
│   ├── models.py                # UserProfile, SignalLog models
│   ├── signals.py               # All three signal handlers (Q1, Q2, Q3)
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   └── management/
│       └── commands/
│           ├── __init__.py
│           ├── demo_q1.py       # Runs Q1 synchronous proof
│           ├── demo_q2.py       # Runs Q2 thread-ID proof
│           └── demo_q3.py       # Runs Q3 transaction proof
│
└── custom_classes/
    └── rectangle.py             # Topic 2: Rectangle iterator class
```

---

## ⚙️ Setup & Installation

```bash
# 1. Clone the repository
git clone https://github.com/JEEVITHANRR/django_assignment.git
cd django_assignment

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply database migrations
python manage.py migrate
```

---

## Topic 1: Django Signals

### Question 1 – Are Django signals synchronous or asynchronous?

**Answer:** Django signals are **synchronous** by default. The signal handler is called *inline* within the same call stack as the sender. The sender is **blocked** until every connected handler finishes.

**Run the proof:**
```bash
python manage.py demo_q1
```

**Expected output:**
```
============================================================
  Q1 – Are Django signals synchronous or asynchronous?
============================================================

[CALLER] Before save – 14:00:00
[SIGNAL Q1] Handler started  – sleeping 2 seconds …
[SIGNAL Q1] Handler finished – 2 seconds elapsed.
[CALLER] After  save – 14:00:02

[RESULT] Elapsed: 2.01 s  → Signals are SYNCHRONOUS (blocking).
```

**Explanation:**  
The `post_save` handler (`q1_synchronous_proof`) sleeps for 2 seconds. The timestamp printed *after* `save()` is ~2 seconds later than the one before it. If signals were asynchronous, the "After save" line would appear immediately. The 2-second gap conclusively proves synchronous execution.

---

### Question 2 – Do Django signals run in the same thread as the caller?

**Answer:** Yes. Django signals run on the **exact same thread** as the code that triggered them. This is a direct consequence of synchronous execution.

**Run the proof:**
```bash
python manage.py demo_q2
```

**Expected output:**
```
============================================================
  Q2 – Do signals run in the same thread as the caller?
============================================================

[CALLER Q2] Thread ID in caller  : 140234567890112
[SIGNAL Q2] Thread ID in handler : 140234567890112

[RESULT] Thread IDs MATCH → Signals run on the SAME thread as the caller.
```

**Explanation:**  
`threading.get_ident()` returns the OS-level ID of the currently running thread. Both the management command (caller) and the signal handler print this value. The identical IDs confirm that no new thread is created; the signal is invoked directly on the caller's thread.

---

### Question 3 – Do Django signals run in the same database transaction as the caller?

**Answer:** Yes. By default, signal handlers execute within the **same database transaction** as the caller. If the caller's transaction is rolled back, all database writes made inside the signal handler are rolled back too.

**Run the proof:**
```bash
python manage.py demo_q3
```

**Expected output:**
```
============================================================
  Q3 – Do signals share the caller's DB transaction?
============================================================

--- Scenario A (commit) ---
[SIGNAL Q3] SignalLog written inside handler (will be rolled back if caller rolls back).
[RESULT A] UserProfile count : 1
[RESULT A] SignalLog   count : 1   ← both saved  ✔

--- Scenario B (rollback) ---
[SIGNAL Q3] SignalLog written inside handler (will be rolled back if caller rolls back).
[CALLER Q3] Forcing rollback with IntentionalRollback exception …
[RESULT B] UserProfile count : 1   ← same as before, rolled back  ✔
[RESULT B] SignalLog   count : 1   ← same as before, rolled back  ✔

[CONCLUSION] Signal handler's DB writes are ROLLED BACK with the caller's transaction.
```

**Explanation:**  
- **Scenario A**: `transaction.atomic()` commits normally. Both `UserProfile` and `SignalLog` (written inside the signal handler) persist → count = 1 each.  
- **Scenario B**: An exception forces a rollback inside `transaction.atomic()`. The counts remain at 1 (from Scenario A) rather than increasing to 2, proving that the signal handler's `SignalLog.objects.create()` was rolled back along with the caller's changes.

> **Pro tip:** If you need a signal handler to commit its own changes independently of the caller's transaction, use `transaction.on_commit()` inside the handler.

---

## Topic 2: Custom Python Classes – Rectangle Iterator

### Implementation

File: `custom_classes/rectangle.py`

```python
class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width
        self._index = 0

    def __iter__(self):
        self._index = 0   # Reset for re-iteration
        return self

    def __next__(self):
        if self._index == 0:
            self._index += 1
            return {'length': self.length}
        elif self._index == 1:
            self._index += 1
            return {'width': self.width}
        else:
            raise StopIteration
```

### How the Iterator Protocol Works

| Method | Role |
|--------|------|
| `__iter__()` | Called at the start of a `for` loop. Resets `_index` and returns `self` (the object is its own iterator). |
| `__next__()` | Called on each step. Returns the next value or raises `StopIteration` to signal the loop is done. |

### Run the demo

```bash
python custom_classes/rectangle.py
```

### Expected output

```
==================================================
  Topic 2 – Rectangle Iterator Demo
==================================================

Created: Rectangle(length=10, width=5)

--- Iterating with for-loop ---
{'length': 10}
{'width': 5}

--- Iterating manually with iter() / next() ---
{'length': 10}
{'width': 5}

--- Re-iterating (proves _index is reset) ---
{'length': 10}
{'width': 5}

--- Unpacking ---
length_dict = {'length': 10}
width_dict  = {'width': 5}

Area      : 50
Perimeter : 30
```

---

## 🔧 All Available Commands

| Command | Description |
|---------|-------------|
| `python manage.py migrate` | Apply database migrations |
| `python manage.py demo_q1` | Q1: Synchronous signal proof |
| `python manage.py demo_q2` | Q2: Same-thread proof |
| `python manage.py demo_q3` | Q3: Same-transaction proof |
| `python custom_classes/rectangle.py` | Topic 2: Rectangle demo |

---

## 👨‍💻 Author

**JEEVITHANRR** – [github.com/JEEVITHANRR](https://github.com/JEEVITHANRR)
