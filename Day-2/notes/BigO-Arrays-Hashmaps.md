# Big-O, arrays, strings, hashmaps

## Summary

Big-O describes how an algorithm's time or extra memory grows with input size. It focuses on growth for large inputs, not exact seconds or bytes. Drop constant factors and slower-growing terms: `3n² + 5n + 2` is `O(n²)`, and `O(2n)` is `O(n)`.

Use `n` to mean the size of the input being processed. If there are separate inputs of sizes `a` and `b`, preserve both variables when useful. Unless stated otherwise, give the worst-case time and space complexity.

Python lists are ordered, indexable sequences. A `dict` maps keys to values, and a `set` stores unique values; both use hash tables. Hash tables provide O(1) average lookup, insert, and delete, using extra memory. Lists provide O(1) index access and amortized O(1) append, but membership and front insertion take O(n).

Two-pointer and sliding-window algorithms track indexes rather than rechecking all pairs or ranges. They often reduce O(n²) scans to O(n) when their pointers only move forward or inward. Two-pointer pair-sum logic relies on sorted input. Sliding windows apply to contiguous subarrays or substrings; a fixed window has a set length, while a variable window grows and shrinks to maintain a condition.

## Analogy

- **List scan:** looking through every name on a roster until you find one. With `n` names, the target may be at the end: O(n).
- **Dictionary/set lookup:** using an index in a reference book to jump to a likely location. It is O(1) on average; collisions can make the worst case O(n).
- **Two pointers:** searching a sorted row from both ends. If the current sum is too small, move the left pointer up; if too large, move the right pointer down.
- **Sliding window:** moving a frame across consecutive items. Keep the current total, add the entering item, and subtract the leaving item instead of recounting the whole frame.
- **Amortized append:** most list appends are cheap; occasionally Python resizes the backing storage and copies items. Across many appends, the average cost per append is O(1).

## Problem it solves and where it's used

### Complexity and basic collections

Complexity lets you compare how solutions scale before measuring them on a particular computer. Say what `n` counts and name the bottleneck. For example, scanning a list of `n` values takes O(n) time; storing them in a set takes O(n) extra space.

Typical Python collection choices:

- Use a **list** for ordered values, indexed access, iteration, and appending.
- Use a **set** for uniqueness and fast average membership checks.
- Use a **dict** when each key must map to a value, such as a number-to-index lookup.
- Use `Counter` from `collections` to count occurrences.
- Use `defaultdict(list)` from `collections` to group multiple values per key without manually creating each list.
- Use `deque` from `collections` for queue operations at both ends, such as `popleft()`.

### Hashmap interview patterns

- **Two sum, unsorted:** scan once, look for `target - current` in a dict of earlier values and indexes, then store the current value. Average O(n) time and O(n) space. Look up first so one element cannot be used twice. `[3, 3]` works because the second `3` finds the first in the dict.
- **Two sum, sorted:** use left and right pointers. Each step discards one end that cannot form the target. O(n) time and O(1) extra space.
- **Contains duplicate:** use a set named `seen`; check, then add. Average O(n) time and O(n) space, with early exit on a repeat.
- **Valid anagram:** compare character counts (O(n) time, up to O(k) count space for `k` distinct characters), or sort both strings (O(n log n) time). Equal lengths alone are not enough: `rat` and `car` have equal lengths but different character counts.
- **Group anagrams:** create a canonical bucket key. `tuple(sorted(word))` is simple and works across characters, but sorting each word costs O(k log k). For `n` words of maximum length `k`, that is O(n k log k) time, plus storage for groups and keys. A 26-count tuple can avoid sorting in O(nk) time when input is restricted to lowercase `a`–`z`.
- **Contains nearby duplicate:** store the most recent index for each value, not only whether it has appeared. A repeat at index `i` is nearby when `i - previous_index <= k`.
- **Pair with difference `d`:** for current value `x`, check whether `x - d` or `x + d` has already appeared (assuming `d >= 0`). A set gives average O(n) time and O(n) space; handle `d == 0` as a duplicate check.
- **Case-insensitive, space-ignoring anagram groups:** normalize each word with lowercase and removal of spaces, derive the key from the normalized characters, and append the original word to that key's bucket if output should preserve original spelling.

### Two pointers and windows

Use two pointers when the data is sorted/ordered or when the task naturally compares two ends or a slow and fast position. The pair-sum algorithm's invariant is: any pair discarded by moving a pointer cannot make the target with the current opposite endpoint. Sorted order is what makes that claim true.

Use a window for a **contiguous** range such as a subarray or substring. The invariant should say exactly what the current range represents, for example: “The window from `left` through `right` contains no repeated characters.” A `for` loop with an inner `while` can still be O(n) if both pointers only advance: each item enters and leaves the window at most once.

For a window including both endpoints, its length is `right - left + 1`. The `+1` is needed because both endpoints count. In the supplied `max_sum_window`, `best` begins as the first window's sum so lists containing only negative values still get the correct maximum. The code requires `1 <= k <= len(nums)`.

## Gotchas

### Complexity traps

- A slice such as `items[1:]` or `s[::-1]` makes a copy: O(k) time and O(k) extra space for a slice of length `k`.
- `nums[:k]` in the supplied `max_sum_window` creates a temporary list. Its rolling updates are O(1) extra space, but the exact function uses O(k) extra space during initialization. Initialize with `sum(nums[i] for i in range(k))` to avoid the slice.
- Repeated string concatenation with `+=` in a loop can copy the growing string repeatedly and take O(n²) total time. Collect pieces in a list and use `"".join(parts)`.
- `sorted(x)` returns a new list, using O(n) extra space and O(n log n) time. `x.sort()` sorts the list in place and returns `None`; it still may use temporary memory internally. Python's sort is stable: items with equal sort keys keep their original relative order.
- List append is amortized O(1), not guaranteed O(1) for every individual append. A resize can take O(n), but a long sequence of appends averages O(1) each.
- Recursive space is the maximum call depth. One recursive call per level for `n` levels uses O(n) time and O(n) call-stack space when each call does O(1) work.
- State what `n` represents. Sequential loops over sizes `a` and `b` are O(a + b); nested loops are O(a · b). O(2n) simplifies to O(n).

### Hashmap and collection traps

- `x in list` scans values and costs O(n); `x in set` is O(1) average and O(n) worst case. A list used as `seen` still scans each time.
- Hash-table O(1) is an average, not a worst-case guarantee. Collisions can require checking many entries.
- A hashable key must have a stable hash and consistent equality. Lists and dicts are unhashable; use a tuple of hashable values for a compound key. `tuple(sorted("eat"))` is hashable; `sorted("eat")` alone is a list.
- Do not change a dictionary's size while iterating over it; Python can raise `RuntimeError`. Build a separate result or iterate over a snapshot when removing keys.
- Converting a list to a set removes duplicates and loses list ordering. Don't use that conversion if either property matters.
- `list.pop(0)` shifts remaining elements and costs O(n). Use `deque.popleft()` for O(1) queue removal.
- `dict.get(key, default)` returns the value when present, or `default` when missing, without raising `KeyError`. Use `key in mapping` when you need to distinguish a missing key from a key whose stored value equals the default.
- `groups.values()` is a dynamic view, not a list. Return `list(groups.values())` when a list is required.
- Create a bucket before appending, or use `defaultdict(list)`. Reassigning `groups[key] = [word]` for every word overwrites earlier words in that bucket.
- A 26-count tuple key only handles lowercase English letters `a` to `z`; normalize or choose another key for uppercase, spaces, punctuation, or other alphabets.

### Loops, indexes, and problem details

- `for x in nums` gives values, not indexes. Use `enumerate(nums)` or `range(len(nums))` when indexes are needed. `enumerate(nums, start=1)` changes the reported index only; it does not change the values.
- `range(start, stop)` expects integers; passing a list as `stop` raises `TypeError`.
- To compare every pair once, start the inner loop at `i + 1`; this skips self-comparisons and reversed duplicates.
- `list.append` accepts one argument. To append a pair as one item, use `results.append([i, j])`.
- If the task wants the first answer, return as soon as it is found instead of collecting results and later returning a different one.
- Loop order changes which repeat a brute-force `first_repeat` solution finds. To return the value whose second occurrence appears earliest, scan left to right with a `seen` set. For nested loops, make the later index the outer loop; an earlier-index-first loop can return `1` for `[1, 2, 3, 2, 1]` even though `2` repeats first.
- In Python, a loop variable retains its previous value until reassigned. Reset an inner pointer such as `j` for each outer iteration.
- `pair_sum_sorted` requires sorted input. On `[3, 9, 1, 4]` with target `5`, it can miss the valid pair `1 + 4` because the pointer moves rely on order.
- Pair problems normally use `left < right` to require two different positions. Binary-search loops may use `left <= right` because checking a single remaining position is valid there.
- In `max_sum_window`, initialize `best` to the first actual window sum rather than 0; otherwise all-negative input can incorrectly return 0. If `k == len(nums)`, there is one window and the initial sum is returned.
- A set-based longest-substring window handles `abba`: when the second `b` arrives, remove characters from the left through the earlier `b`; the longest valid range has length 2 (`ab` or `ba`). With an index-map approach, update `left = max(left, last_seen[ch] + 1)` so `left` never moves backward.
- For group-anagram output, do not filter out groups just because they contain one word. Test empty strings and single-letter inputs (`[""]`, `["a"]`).
- Keep the exact lab function names when running checks. The lab uses `contains_duplicates`; calling `contains_duplicate` instead raises `NameError` unless that singular function is also defined.
- Keep problem specifications separate: the lab's anagram checker compares exact characters, while a drill that lowercases and strips spaces solves a normalized variant.

### Interview habits and local running notes

- Clarify input rules and expected output before coding. Confirm one normal example and ask about duplicates, empty input, ordering, case, and whether values can be negative.
- State the brute-force idea first, then its bottleneck, then the optimization. Trace one normal case and one edge case through the code.
- Test `[]`, a one-item input, duplicate values, and no-answer inputs. State time, extra space, and what `n` means at the end; distinguish average from worst-case hash-table costs.
- If stuck, restate the invariant, write a small example, identify repeated work, and ask whether extra memory can remove that work.
- On Windows, use `py script.py` if `python` is not recognized. Run from the folder containing the file and confirm the path with `dir`. Run `pytest` from the repository root, not from inside `tests\`.

## Complexity or trade-offs

| Operation or approach | Time | Extra space / notes |
|---|---:|---|
| List index access | O(1) | O(1) |
| List membership (`x in items`) | O(n) | O(1) |
| List append | O(1) amortized | Occasional resize can cost O(n) |
| Insert/remove at list front | O(n) | Elements shift |
| Set/dict lookup, insert, delete | O(1) average; O(n) worst | Hashable keys/elements; collisions drive worst case |
| `deque.popleft()` | O(1) | O(1) |
| `sorted(x)` | O(n log n) | O(n) new list |
| `x.sort()` | O(n log n) | In-place; temporary memory may be used |
| Sequential loops over `a`, `b` | O(a + b) | Usually O(1) if no growing structure |
| Nested loops over `a`, `b` | O(a · b) | Usually O(1) if no growing structure |
| Recursive single chain, `n` levels | O(n) time | O(n) call stack |
| Brute-force duplicate pair check | O(n²) | O(1) |
| Duplicate check with set | O(n) average | O(n) |
| `pair_sum_sorted` | O(n) | O(1), sorted input required |
| `max_sum_window` as written | O(n) | O(k) from `nums[:k]`; can be O(1) with generator initialization |
| Two sum with dict | O(n) average | O(n); hash collisions can worsen lookup costs |
| Valid anagram by counts | O(n) | O(k) distinct characters |
| Valid anagram by sorting | O(n log n) | O(n) copied/sorted data |
| Group anagrams using sorted-character key | O(n · k log k) | O(nk) for stored words/keys, excluding output convention |
| Longest unique substring with sliding set | O(n) | O(min(n, alphabet size)) |

`n` is the number of input values or characters unless another size is named. For group anagrams, `n` is the number of words and `k` is the maximum word length. For hash tables, list the average and worst case when relevant.

## Interview questions with my answers

### Big-O and Python collections

**What do time and space complexity measure, and why drop constants/lower terms?**

Time estimates how operation count grows; space estimates how extra memory grows. Constants and slower-growing terms matter less for large inputs, so `3n² + 5n + 2` simplifies to O(n²). Space includes recursion stack and structures created by the algorithm, not usually the input itself.

**What are two sequential loops over `a` and `b`, versus those loops nested?**

Sequential loops take O(a + b); nested loops take O(a · b), since each outer iteration can run all inner iterations.

**A recursive function calls itself once per level for `n` levels, with O(1) work per call. Complexity?**

O(n) time and O(n) stack space: there are `n` calls, and at most `n` calls are waiting on the call stack.

**What does amortized O(1) mean? Which list operation is the example?**

Over a long sequence of operations, the average cost per operation is constant, even though occasional operations cost more. Python list `append` is amortized O(1); a resize can occasionally copy existing elements.

**Why can a slice inside a loop turn O(n) into O(n²)?**

A slice copies its selected items. If each of `n` iterations copies up to O(n) items, total copying is O(n²). Use indexes or a streaming iterator if a copy is not needed.

**Why is `+=` in a string loop a problem? What is the fix?**

Strings are immutable, so concatenation can allocate and copy a growing result repeatedly, producing O(n²) work. Append pieces to a list and combine once with `"".join(parts)`.

**`sorted(x)` vs `x.sort()` in time and space? What does stable mean?**

Both take O(n log n) time. `sorted(x)` returns a new sorted list, using O(n) extra storage. `x.sort()` mutates the list and returns `None`; it may still use temporary memory internally. Stable sorting keeps the original relative order of elements whose sort keys compare equal.

**What is your solution's complexity, what is `n`, can you do better, and what is the bottleneck?**

Name what `n` counts, report time and extra space, and identify the dominant repeated work. Then compare against a better bound or data structure. For example, replace nested duplicate comparisons with set lookups to reduce O(n²) time to O(n) average, at the cost of O(n) memory.

**Why is `x in my_set` O(1) average while `x in my_list` is O(n)? Why can a hash table be O(n) worst case?**

A list checks elements one by one. A set hashes the key to find its likely location. Collisions can force checking many entries, causing O(n) worst-case work.

**What does hashable mean, and why can't a list be a dict key?**

A hashable object's hash stays stable while it is used as a key, and equality agrees with hashing. Lists can be mutated, so their hash would not be stable; Python therefore makes them unhashable. Use a tuple when all the tuple's contents are hashable.

**Why not use `list.pop(0)` for a queue? What should you use?**

`pop(0)` shifts all remaining list items, so it is O(n). `collections.deque` supports `popleft()` in O(1).

**What does `dict.get(key, default)` do, and when use it over `in`?**

It returns the value if the key exists, or the supplied default otherwise, without raising `KeyError`. Use it when retrieving with a fallback, such as `counts.get(ch, 0)`. Use `key in mapping` when you need to test existence separately, especially if a stored value could equal the default.

**What if you change a dict's size while looping over it?**

Adding or removing keys during direct iteration can raise `RuntimeError`. Build a separate result or iterate over a copied list of keys if keys must be removed.

**What is the trade-off of extra memory for a dict or set?**

Spend O(n) extra space to store keys or indexes, which can replace repeated O(n) scans with O(1) average lookups and reduce total time from O(n²) to O(n).

**When would you use `Counter` or `defaultdict`?**

Use `Counter` to count occurrences. Use `defaultdict(list)` to group items by key without checking whether each bucket exists first.

### Talking through a problem

**Walk me through your thinking. What do you clarify before coding?**

Restate inputs and output; ask about sorting, duplicates, empty inputs, negative values, case/spacing rules, and whether one or all answers are wanted. Work a small example, state a brute-force solution, identify its bottleneck, choose an invariant/data structure, then code and trace it.

**What are the edge cases, and how would you test this?**

Try empty and one-item inputs, duplicates, no answer, answers at the ends, all-negative values when maximizing sums, and minimum/maximum valid window sizes. Trace a normal and edge example by hand, then run focused checks.

**What's the brute-force solution, and why state it first?**

It is the direct method, often checking every pair or candidate range. State it to show correctness and establish a baseline; then explain what repeated work the optimized approach removes.

**Narrate `first_repeat`: clarify, example, approach, code, test, complexity.**

Clarify that “first” means the value whose second occurrence appears earliest. For `[1, 2, 3, 2, 1]`, the answer is `2`. Scan left to right with a `seen` set: if a value is already present, return it; otherwise add it. Return a sentinel such as `None` if there is no repeat. Test a repeat, no repeat, and empty input. Average time O(n), space O(n); elements must be hashable. This ordering finds the first repeat by second-occurrence position.

**If you get stuck, what do you do?**

Restate the goal, use a tiny example, write the expected state/invariant after each step, and identify where repeated work occurs. Ask a clarifying question if a requirement is ambiguous; begin with a correct simple approach and improve it.

### Hashmap problems

**Two sum: brute force and dict optimization? Why lookup before storing? Why does `[3, 3]` work?**

Brute force checks each pair in O(n²) time and O(1) extra space. The dict version scans once and checks whether `target - current` has appeared, giving O(n) average time and O(n) space. Lookup before storing prevents using the current element twice. On `[3, 3]`, the first `3` is stored; the second needs `3` and finds the earlier index. Return indexes, not values.

**Two sum on sorted input?**

Use left/right pointers, moving the left pointer if the sum is too small and the right pointer if too large. It is O(n) time and O(1) extra space, and needs sorted input.

**Contains duplicate: list vs set for `seen`; is `len(set(nums)) != len(nums)` as good?**

Membership in a list makes each check O(n), so a loop with a list as `seen` can be O(n²). A set gives O(n) average total time and O(n) space and can return early. `len(set(nums)) != len(nums)` is concise and O(n) average, but constructs the full set and cannot exit early; it also requires hashable items and loses order/duplicates in the converted set.

**Valid anagram: why isn't same length enough? What are two approaches and costs?**

Equal lengths do not guarantee equal characters (`rat` vs `car`). Compare frequency maps in O(n) time/O(k) space, or sort both strings and compare in O(n log n) time. Apply normalization (lowercase/remove spaces) only if the problem says those differences should be ignored.

**Group anagrams: bucket key, tuple vs list, avoid sorting, complexity?**

Words that are anagrams need the same canonical key. `tuple(sorted(word))` works because tuples of hashable characters can be dict keys; a list is unhashable. Sorting costs O(k log k) per word, or O(n k log k) for `n` words of length `k`. For lowercase `a`–`z`, a 26-count tuple avoids sorting and gives O(nk) counting time. Append every word to its bucket and return `list(groups.values())`; do not drop singleton buckets.

**Contains nearby duplicate: what do you store?**

Store each value's latest index. At index `i`, a previous index `p` is within distance `k` if `i - p <= k`; update the stored index after checking.

**Pair with difference `d`: what partners can current `x` have?**

Check whether `x - d` or `x + d` has already been seen (for nonnegative `d`). This handles either ordering of the pair. For `d == 0`, it asks whether a duplicate exists.

**Case-insensitive, space-ignoring anagram groups: key and appended value?**

Normalize each word by lowercasing and removing spaces, then form a canonical key from the normalized letters. Append the original word if output should preserve its input spelling; append the normalized word if normalized output is desired.

### Two pointers and sliding window

**When does two pointers apply, and why does pair-sum need sorted data?**

Use it for ordered data, a pair from both ends, or slow/fast traversal. In sorted pair-sum, increasing the left value increases the sum and decreasing the right value decreases it. Without sorting, those moves cannot safely discard candidates.

**Why is `pair_sum_sorted` O(n)? What is the invariant and what does a move discard?**

Each step moves one pointer inward, and neither pointer resets, so there are at most O(n) moves. The invariant is that a valid pair, if one remains, is not among the discarded endpoint pairs. A sum below target discards the current left value paired with any remaining right value; even the largest available partner was too small. A sum above target discards the current right value paired with any remaining left value; even the smallest available partner was too large.

**What happens on unsorted input?**

The pointer moves are no longer justified and a valid pair can be missed. For example, `[3, 9, 1, 4]` with target `5` contains `1 + 4`, but the sorted-array algorithm is not valid on that order.

**Why can a variable window with `while` inside `for` still be O(n)?**

Because `left` and `right` each move forward at most `n` times total. The inner loop does not restart over the same elements; its total iterations across the whole outer loop are bounded by O(n).

**What's the window invariant? Fixed vs variable window?**

State what the current range guarantees, such as “the current substring has no repeated characters.” Fixed windows always have length `k`; variable windows grow and shrink to meet or preserve a condition. “Contiguous,” “substring,” and “subarray” are clues for a window.

**In `max_sum_window`, why set `best` to the first sum, and what if `k` equals list length?**

Initializing to 0 fails for all-negative values, because 0 may not be a valid window sum. Initialize from the first actual window. If `k == len(nums)`, there is exactly one window; the function returns the sum of the whole list.

**How is window length computed, and why can `right - left + 1` be tricky?**

For inclusive endpoints, length is `right - left + 1` because both endpoints count. Forgetting `+1` gives an off-by-one error. If the right endpoint is exclusive, length is instead `right - left`.

**Why is a rolling window better than recomputing each window? When is it not?**

Recomputing each length-`k` sum for each start costs O(nk); rolling updates add one value and remove one in O(1) per move, making total O(n). The technique applies when an update can be derived cheaply from the previous window. Other conditions, especially with negative values, may not support simple expand/shrink logic.

**What's brute force for longest unique substring, and how does the set window differ? Why does `abba` return 2?**

Brute force considers each start/end substring and checks whether its characters are unique; a straightforward version can take O(n³). A set-based window adds each character once and moves `left` past duplicates, giving O(n) time and O(min(n, alphabet size)) space. For `abba`, the second `b` forces the left edge past the earlier `b`; the longest valid substring is `ab` or `ba`, length 2. With a last-seen-index map, use `left = max(left, last_seen[ch] + 1)` so the left edge never moves backward.
