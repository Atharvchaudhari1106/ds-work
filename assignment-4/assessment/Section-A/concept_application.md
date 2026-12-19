# Section A — Concept Application (Python • Data Structure and Algorithm • M1-A1)

---

## Section A — S1: Restaurant Search at Scale

### Scenario
A food delivery app looks up a restaurant by name each time a customer types into the search bar, and the restaurant list grows by hundreds of entries every week.

### Answer
1. **Why Linear Search Becomes a Bottleneck ($O(n)$):**
   - A linear search scans the restaurant list sequentially from index `0` to `n - 1` until a match is found (or the list ends).
   - Its **average-case** and **worst-case time complexity is $O(n)$**, where $n$ is the total number of restaurants.
   - Because hundreds of new restaurants are added every week, $n$ increases steadily. Furthermore, searching runs **on every keystroke** while the customer types, multiplying the work across every character typed and across thousands of concurrent users—causing noticeable lag and high CPU load.

2. **How to Keep Search Fast at Scale:**
   - **Exact name lookup — Hash Map / Dictionary (`dict`):** Store restaurants in a dictionary keyed by normalized restaurant name (`name.lower() -> restaurant_data`). Lookup drops from $O(n)$ to **$O(1)$ average time** because Python hashes the name and jumps directly to its bucket.
   - **Sorted Prefix / Autocomplete Lookup — Binary Search ($O(\log n)$) or Trie ($O(L)$):**
     - If the restaurant names are kept in a **sorted list**, **binary search** (e.g., via `bisect`) narrows the search space by half on each step, reducing lookup time to **$O(\log n)$** (for 1,000,000 restaurants, ~20 comparisons instead of 1,000,000).
     - For real-time "as-you-type" prefix matching, a **Trie (Prefix Tree)** finds all restaurants matching a typed prefix of length $L$ in **$O(L)$** time, completely independent of the total number of restaurants $n$.

---

## Section A — S2: Instant Membership Check for Open Restaurants

### Scenario
On every single order placed, the app must instantly check whether a given `restaurant_id` belongs to the collection of restaurants currently open for delivery.

### Answer
**Most Appropriate Data Structure: `set`**

### Internal Lookup Comparison
1. **`list` — $O(n)$ (Unsuitable):**
   - Internally, a Python `list` is a contiguous dynamic array of object references.
   - Running `restaurant_id in open_list` performs a **linear scan**, comparing `restaurant_id` against each element one by one until a match is found or the end is reached. On every order, latency grows linearly with the number of open restaurants.

2. **`dict` — $O(1)$ average (Unnecessary overhead):**
   - Internally, a Python `dict` is a **hash table** storing `(hash, key, value)` entries.
   - `restaurant_id in open_dict` hashes `restaurant_id` and probes the calculated slot in **$O(1)$ average time**.
   - However, because we only need to know *whether* an ID is open (membership) and do not need an associated value, a dictionary wastes memory on dummy values (e.g., `{id: True}`).

3. **`set` — $O(1)$ average (Most Appropriate):**
   - Internally, a Python `set` is also implemented as a **hash table**, but each slot stores **only the key** (no value pointer).
   - `restaurant_id in open_set` computes `hash(restaurant_id)` and directly probes the target slot, achieving **$O(1)$ average-case** lookup regardless of how many thousands of restaurants are open, while using less memory and expressing membership intent clearly.

---

## Section A — S3: Maximum Spend in Any 7 Consecutive Orders

### Scenario
Scan a customer's order history (thousands of order amounts) to find the maximum total spend across any `k = 7` consecutive orders.

### Answer
1. **How the Sliding Window Technique Works:**
   - First, compute the sum of the initial window of `7` orders (`sum(orders[0:7])`) and set `max_sum = window_sum`.
   - Next, slide the window one position at a time from index `i = 7` to `n - 1`. At each step, instead of re-summing all 7 elements, **subtract the element leaving the left edge** (`orders[i - 7]`) and **add the element entering the right edge** (`orders[i]`):
     ```python
     window_sum = window_sum - orders[i - 7] + orders[i]
     max_sum = max(max_sum, window_sum)
     ```
   - Each step does only two arithmetic operations ($O(1)$ work).

2. **Time Complexity Contrast:**
   - **Naive Nested-Loop Approach:** For each of the `n - k + 1` starting positions, an inner loop sums `k` elements from scratch. This gives **$O(n \cdot k)$** time complexity (or **$O(n^2)$** when window size $k$ scales with $n$). With $k = 7$ and $n = 10{,}000$, it performs roughly $70{,}000$ additions with redundant overlap.
   - **Sliding Window Approach:** Computes the first window once and performs $O(1)$ work per subsequent element, achieving **$O(n)$ time complexity** and **$O(1)$ auxiliary space**—visiting each element at most twice.

---

## Section A — S4: Undoing the Last Three Order Status Updates

### Scenario
The 'Order Status' module must let a delivery partner undo their last three status updates (e.g., `Picked Up` → `Undo` → back to `Preparing`) if they tag the wrong stage by mistake.

### Answer
1. **Why a Stack (LIFO) is Correct:**
   - A **Stack** follows **Last-In, First-Out (LIFO)** ordering: the most recently pushed item is always the first one popped.
   - Each time the delivery partner updates the order status, the previous/new state transition is **pushed** onto the history stack (capped at the last 3 updates, e.g., via `collections.deque(maxlen=3)` or trimming).
   - When the partner presses **Undo**, `pop()` removes the **most recent** mistake (`Picked Up`) and restores the state immediately below it (`Preparing`). Repeating Undo steps backward through time in exact reverse chronological order (up to 3 times).

2. **What Would Go Wrong with a Queue (FIFO):**
   - A **Queue** follows **First-In, First-Out (FIFO)** ordering: items are removed from the *front* (oldest first).
   - If status updates `[Placed, Preparing, Picked Up]` were stored in a queue and the partner clicked Undo to fix `Picked Up`, dequeuing would remove **`Placed`** (the oldest, valid status) instead of **`Picked Up`** (the latest mistake). The incorrect status `Picked Up` would remain active and the timeline would be corrupted.

---

## Section A — S5: Deeply Nested Combo-Meal Recursion Crash

### Scenario
A recursive function calculates the total price of a nested combo-meal structure (where a combo can contain other combos inside it) and crashes with `RecursionError` on deeply nested test data.

### Answer
1. **What the Call Stack Is:**
   - The **call stack** is an internal LIFO memory structure managed by the Python runtime to track active function calls.
   - Whenever a function is invoked, a **stack frame** holding its parameters, local variables, and return address is pushed onto the call stack; when the function returns, its frame is popped off.

2. **Why Deep Recursion Causes `RecursionError`:**
   - In recursion, the outer call cannot return and pop its frame until every inner recursive call finishes.
   - For a combo nested `d` levels deep, `d` stack frames stay alive simultaneously.
   - To protect against overflowing the process C stack, Python enforces a safety limit (`sys.getrecursionlimit()`, typically `1000`). Once nesting depth reaches that limit, Python raises `RecursionError: maximum recursion depth exceeded`.

3. **Concrete Change to Handle Deeper Nesting Safely:**
   - **Rewrite the function iteratively using an explicit heap-allocated stack (`list`):**
     ```python
     def total_combo_price(root_combo):
         total = 0.0
         stack = [root_combo]
         while stack:
             item = stack.pop()
             if isinstance(item, dict):  # combo containing nested items
                 stack.extend(item["items"])
             else:  # leaf item with a price
                 total += item
         return total
     ```
   - Because `stack` is a Python `list` allocated on the **heap** (not the interpreter's call stack), only one function frame exists at all times, letting the function handle tens of thousands of nesting levels safely without raising `RecursionError` (and without dangerously raising `sys.setrecursionlimit()`).

---

## Section A — S6: Finding Nearby Open Restaurants in a Road Graph

### Scenario
The 'Find Nearby Restaurants' feature models delivery zones and restaurants as nodes connected by road links, and needs to find the shortest chain of links from a customer's location to any open restaurant.

### Answer
1. **Comparison of BFS vs. DFS:**
   - **Breadth-First Search (BFS):** Uses a **FIFO queue** to explore the graph **level by level**—first visiting all nodes 1 link away, then 2 links away, then 3 links away, and so on.
   - **Depth-First Search (DFS):** Uses a **stack (or recursion)** to follow one path as deep as possible until hitting a dead end or visited node, then backtracks to explore other branches.

2. **Which Approach is More Appropriate (and Why the Other Fails):**
   - **BFS is the right choice** because road links are unweighted steps/hops. Because BFS explores in strictly increasing order of distance (number of links) from the customer's node, the **very first open restaurant encountered** is mathematically guaranteed to be reached via the **shortest chain of links**.
   - **Why DFS does not guarantee the best result:** DFS commits arbitrarily to its first neighbor's deep path. It can travel through 10+ zones to reach a distant open restaurant before ever inspecting an adjacent open restaurant just 1 link away from the customer. Guaranteeing the shortest path with DFS would require exhaustively enumerating *all* possible simple paths, which takes exponential time instead of BFS's **$O(V + E)$**.
