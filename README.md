# Missionaries and Cannibals

An undergraduate AI assignment that models the classic **Missionaries and Cannibals** river-crossing puzzle as a search problem and solves it with **depth-first** and **breadth-first** search, using the `Problem` / `Node` framework from [aima-python](https://github.com/aimacode/aima-python) (the code companion to Russell & Norvig's *Artificial Intelligence: A Modern Approach*).

## The puzzle

Three missionaries and three cannibals stand on the left bank of a river with a boat that holds at most two people. Everyone must get to the right bank. The rules:

- The boat needs at least one person aboard to cross.
- If missionaries are present on a bank, they may never be outnumbered by cannibals on that bank. This includes the moment the boat lands.

## How it's modeled

**State:** a tuple `(cannibals_left, missionaries_left, cannibals_right, missionaries_right, boat_side)`

| | State |
|---|---|
| Start | `(3, 3, 0, 0, 'L')` |
| Goal  | `(0, 0, 3, 3, 'R')` |

**Actions:** who rides in the boat. Each action moves those people to the opposite bank.

| Action | Boat carries |
|---|---|
| `m`  | 1 missionary |
| `c`  | 1 cannibal |
| `mm` | 2 missionaries |
| `cc` | 2 cannibals |
| `mc` | 1 missionary + 1 cannibal |

The `MandC` class subclasses AIMA's `Problem` and defines:

- `actions(state)`: lists the moves that are both possible (enough people on the boat's side) and safe.
- `can_move(state, action)`: checks there are enough people on the boat's side for the trip.
- `result(state, action)`: returns the state after the crossing.
- `legal_action(state)`: on every bank, missionaries are either absent or at least as many as the cannibals.

## Running it

Requires Python 3 and no third-party packages.

```bash
python MissionariesAndCannibals.py
```

## Output

Both searches find an 11-crossing solution (12 states including the start). BFS's is guaranteed to be as short as possible; DFS happens to find one of the same length here, by a different route.

```
Breadth First Search
Solution Length: 12
Actions Taken:
['cc', 'c', 'cc', 'c', 'mm', 'mc', 'mm', 'c', 'cc', 'm', 'mc']
```

"Solution Length" counts states on the path, including the start state, so it is one more than the number of crossings.

## Files

| File | Description |
|---|---|
| `MissionariesAndCannibals.py` | The problem definition and the DFS / BFS runs (my code) |
| `search.py` | Search algorithms from aima-python |
| `utils.py` | Helper data structures from aima-python |

## Credits

`search.py` and `utils.py` come from [aimacode/aima-python](https://github.com/aimacode/aima-python), released under the MIT License.
