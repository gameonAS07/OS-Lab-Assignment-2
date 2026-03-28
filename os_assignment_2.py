"""
============================================================
  Deadlock Avoidance using Banker's Algorithm
============================================================
"""

import os

# ---------------------------------------------------------
# INPUT HANDLING
# ---------------------------------------------------------

def read_system_state():
    print("=" * 55)
    print("        BANKER'S ALGORITHM SIMULATOR")
    print("=" * 55)

    p_count = int(input("\nNumber of processes       : "))
    r_count = int(input("Number of resource types  : "))

    # Allocation Matrix
    print(f"\nEnter Allocation Matrix ({p_count} x {r_count})")
    alloc = []
    for i in range(p_count):
        alloc.append(list(map(int, input(f"P{i} : ").split())))

    # Maximum Matrix
    print(f"\nEnter Maximum Matrix ({p_count} x {r_count})")
    maxm = []
    for i in range(p_count):
        maxm.append(list(map(int, input(f"P{i} : ").split())))

    # Available Resources
    avail = list(map(int, input("\nAvailable Resources : ").split()))

    return p_count, r_count, alloc, maxm, avail


# ---------------------------------------------------------
# DISPLAY FUNCTIONS
# ---------------------------------------------------------

def show_matrix(name, matrix, p, r):
    print("\n" + "-" * 40)
    print(" ", name)
    print("-" * 40)

    header = "     " + " ".join(f"R{j}" for j in range(r))
    print(header)

    for i in range(p):
        row = " ".join(str(x).rjust(2) for x in matrix[i])
        print(f"P{i} [ {row} ]")


def show_vector(name, vec):
    print(f"\n{name} : {vec}")


# ---------------------------------------------------------
# NEED MATRIX
# ---------------------------------------------------------

def compute_need(maxm, alloc, p, r):
    need = []
    for i in range(p):
        row = []
        for j in range(r):
            row.append(maxm[i][j] - alloc[i][j])
        need.append(row)
    return need


# ---------------------------------------------------------
# SAFETY CHECK
# ---------------------------------------------------------

def check_safe_state(p, r, alloc, need, avail):
    work = avail[:]
    finish = [False] * p
    safe_order = []

    print("\nTracing Safety Algorithm...\n")
    step = 1

    while len(safe_order) < p:
        executed = False

        for i in range(p):
            if finish[i]:
                continue

            if all(need[i][j] <= work[j] for j in range(r)):
                print(f"Step {step}: P{i} executes")
                print(f"   Work before : {work}")

                for j in range(r):
                    work[j] += alloc[i][j]

                print(f"   Work after  : {work}\n")

                safe_order.append(i)
                finish[i] = True
                executed = True
                step += 1
                break

        if not executed:
            break

    return all(finish), safe_order


# ---------------------------------------------------------
# RESULT DISPLAY
# ---------------------------------------------------------

def print_result(safe, sequence, p):
    print("=" * 55)
    print("RESULT")
    print("=" * 55)

    if safe:
        seq = " -> ".join(f"P{i}" for i in sequence)
        print("\nSystem is SAFE.")
        print("Safe Sequence:", seq)
    else:
        seq = " -> ".join(f"P{i}" for i in sequence) if sequence else "None"
        remaining = [f"P{i}" for i in range(p) if i not in sequence]

        print("\nSystem is UNSAFE.")
        print("Partial Sequence:", seq)
        print("Processes stuck :", remaining)


# ---------------------------------------------------------
# MAIN FUNCTION
# ---------------------------------------------------------

def main():
    os.system("clear" if os.name == "posix" else "cls")

    p, r, alloc, maxm, avail = read_system_state()

    print("\nINPUT SUMMARY")
    show_matrix("Allocation", alloc, p, r)
    show_matrix("Maximum", maxm, p, r)
    show_vector("Available", avail)

    need = compute_need(maxm, alloc, p, r)
    show_matrix("Need Matrix", need, p, r)

    safe, seq = check_safe_state(p, r, alloc, need, avail)

    print_result(safe, seq, p)


if __name__ == "__main__":
    main()