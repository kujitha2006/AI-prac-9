def goal_stack_planner():
    state = {
        "OnTable(A)", "OnTable(B)", "On(C,A)",
        "Clear(B)", "Clear(C)", "HandEmpty"
    }
    goals = ["On(B,A)", "On(C,B)"]
    plan = []

    def apply(action, pre, add, delete):
        if pre.issubset(state):
            state.difference_update(delete)
            state.update(add)
            plan.append(action)
            return True
        return False

    apply("Unstack(C,A)",
          {"On(C,A)", "Clear(C)", "HandEmpty"},
          {"Holding(C)", "Clear(A)"},
          {"On(C,A)", "Clear(C)", "HandEmpty"})

    apply("PutDown(C)",
          {"Holding(C)"},
          {"OnTable(C)", "Clear(C)", "HandEmpty"},
          {"Holding(C)"})

    apply("PickUp(B)",
          {"OnTable(B)", "Clear(B)", "HandEmpty"},
          {"Holding(B)"},
          {"OnTable(B)", "Clear(B)", "HandEmpty"})

    apply("Stack(B,A)",
          {"Holding(B)", "Clear(A)"},
          {"On(B,A)", "Clear(B)", "HandEmpty"},
          {"Holding(B)", "Clear(A)"})

    apply("PickUp(C)",
          {"OnTable(C)", "Clear(C)", "HandEmpty"},
          {"Holding(C)"},
          {"OnTable(C)", "Clear(C)", "HandEmpty"})

    apply("Stack(C,B)",
          {"Holding(C)", "Clear(B)"},
          {"On(C,B)", "Clear(C)", "HandEmpty"},
          {"Holding(C)", "Clear(B)"})

    print("Plan Generated:")
    for i, action in enumerate(plan, 1):
        print(f"{i}. {action}")
    print("\nFinal State:")
    print("A on table, B on A, C on B")
    print("Goals Achieved:", all(g in state for g in goals))

go_stack_planner_result = goal_stack_planner()
