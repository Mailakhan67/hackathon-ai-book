# Conceptual Python implementation of a simple Behavior Tree node.
# This example uses a basic class structure to illustrate the concept.
# Real-world behavior trees often use libraries like py_trees or BehaviorTree.CPP.

from enum import Enum

class Status(Enum):
    SUCCESS = 1
    FAILURE = 2
    RUNNING = 3

class BehaviorNode:
    def __init__(self, name):
        self.name = name
        self.status = Status.FAILURE

    def tick(self):
        raise NotImplementedError("Each behavior node must implement a tick method.")

class Sequence(BehaviorNode):
    def __init__(self, name, children=None):
        super().__init__(name)
        self.children = children if children is not None else []
        self.current_child_idx = 0

    def tick(self):
        while self.current_child_idx < len(self.children):
            child_status = self.children[self.current_child_idx].tick()
            if child_status == Status.FAILURE:
                self.status = Status.FAILURE
                self.current_child_idx = 0 # Reset for next tick
                return self.status
            elif child_status == Status.RUNNING:
                self.status = Status.RUNNING
                return self.status
            else: # child_status == Status.SUCCESS
                self.current_child_idx += 1
        
        self.status = Status.SUCCESS
        self.current_child_idx = 0 # Reset
        return self.status

class Selector(BehaviorNode):
    def __init__(self, name, children=None):
        super().__init__(name)
        self.children = children if children is not None else []
        self.current_child_idx = 0

    def tick(self):
        while self.current_child_idx < len(self.children):
            child_status = self.children[self.current_child_idx].tick()
            if child_status == Status.SUCCESS:
                self.status = Status.SUCCESS
                self.current_child_idx = 0 # Reset
                return self.status
            elif child_status == Status.RUNNING:
                self.status = Status.RUNNING
                return self.status
            else: # child_status == Status.FAILURE
                self.current_child_idx += 1
        
        self.status = Status.FAILURE
        self.current_child_idx = 0 # Reset
        return self.status

class ActionNode(BehaviorNode):
    def __init__(self, name, action_function):
        super().__init__(name)
        self.action_function = action_function

    def tick(self):
        result = self.action_function()
        self.status = result
        return self.status

# --- Example Usage ---

# Define some simple robot actions
def navigate_to_object_action():
    print("Action: Navigating to object...")
    # Simulate a running action for demonstration
    if hasattr(navigate_to_object_action, 'count'):
        navigate_to_object_action.count += 1
    else:
        navigate_to_object_action.count = 0
    
    if navigate_to_object_action.count < 2: # Takes 2 ticks to succeed
        return Status.RUNNING
    else:
        print("Action: Navigation successful!")
        navigate_to_object_action.count = 0 # Reset
        return Status.SUCCESS

def perceive_object_action():
    print("Action: Perceiving object...")
    # Simulate success
    return Status.SUCCESS

def grasp_object_action():
    print("Action: Grasping object...")
    # Simulate success
    return Status.SUCCESS

def report_failure_action():
    print("Action: Reporting failure to human...")
    return Status.FAILURE

def main():
    # Build a simple behavior tree
    # Sequence: Navigate -> Perceive -> Grasp
    # Selector (fallback): Report Failure
    
    # Actions
    navigate = ActionNode("NavigateToObject", navigate_to_object_action)
    perceive = ActionNode("PerceiveObject", perceive_object_action)
    grasp = ActionNode("GraspObject", grasp_object_action)
    report_fail = ActionNode("ReportFailure", report_failure_action)

    # Sequence for successful operation
    pick_sequence = Sequence("PickObjectSequence", children=[navigate, perceive, grasp])

    # Root selector to try picking, otherwise report failure
    root = Selector("RootTask", children=[pick_sequence, report_fail])

    print("--- Ticking Behavior Tree ---")
    for _ in range(5): # Tick several times
        print(f"\nTick {_ + 1}:")
        status = root.tick()
        print(f"Tree Status: {status}")
        if status != Status.RUNNING:
            break

if __name__ == '__main__':
    main()
