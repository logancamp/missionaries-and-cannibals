"""
@author: fill in the blank

This file implements the missionaries and cannibals problem using
the problem class specfied for the AIMA python search.py file

It then finds solutions to this problem using 2 different search algorithms:
Depth First and Breadth First
"""

from search import *

class MandC(Problem):
    ''' This is the Missionaries and Cannibals Problem
    it's inherited from the Problem class (see search.py).
    '''
    def __init__(self, initial, goal):
        #call ths parent class's constructor
        Problem.__init__(self,initial,goal)

    def actions(self, state):
        # Return only moves that are possible (enough people on the boat's
        # side) AND lead to a safe state.
        all_actions = ["m", "c", "mm", "cc", "mc"]
        return [a for a in all_actions
                if self.can_move(state, a) and self.legal_action(self.result(state, a))]

    def can_move(self, state, action):
        # Are there enough people on the boat's side to make this trip?
        cL, mL, cR, mR, boat = state
        c_here, m_here = (cL, mL) if boat == "L" else (cR, mR)
        return action.count("c") <= c_here and action.count("m") <= m_here

    def result(self, state, action):
        # State is (cannibals_left, missionaries_left, cannibals_right,
        # missionaries_right, boat_side). Assumes can_move() was checked.
        cL, mL, cR, mR, boat = state
        dc, dm = action.count("c"), action.count("m")
        if boat == "L":
            return (cL - dc, mL - dm, cR + dc, mR + dm, "R")
        else:
            return (cL + dc, mL + dm, cR - dc, mR - dm, "L")

    def legal_action(self, state):
        # Safe if, on each bank, missionaries are either absent or not outnumbered.
        cL, mL, cR, mR, _ = state
        return (mL == 0 or mL >= cL) and (mR == 0 or mR >= cR)


#Now you should test this:

def main():
    # state = (cannibals_left, missionaries_left, cannibals_right, missionaries_right, boat_side)
    initial_state = (3,3,0,0,"L") #whatever your representation of the initial state is
    goal_state = (0,0,3,3,"R") #whatever your representation of the goal state is
    mc = MandC(initial_state,goal_state)

    soln =depth_first_graph_search(mc)
    print("Depth First Search")
    print("Solution Length: " + str(len(soln.path())))
    print("Nodes Traversed:")
    print(soln.path())
    print("Actions Taken:")
    print(soln.solution())

    soln = breadth_first_search(mc)
    print("Breadth First Search")
    print("Solution Length: " + str(len(soln.path())))
    print("Nodes Traversed:")
    print(soln.path())
    print("Actions Taken:")
    print(soln.solution())

if __name__ == "__main__":
    main()
