import numpy as np

# 1) First we sort all the elements in ascending order; pick the one that is the smallest
# 2) Then we go ahead and allocate the cost which is max(demand, supply)
# 3) Then we go ahead and choose the next smallest element where demand or supply both are not 0
# 4) then we repeat step 2 until demand of each column and row of each supply is 0
# 5) We calculate the total cost ( summation of element(i,j) * allocatedCost(i,j))

def lcm(demand, supply, costs):
    demand = np.array(demand, dtype=int).flatten()
    supply = np.array(supply, dtype=int).flatten()
    costs = np.array(costs, dtype=int)

    if costs.shape != (supply.size, demand.size):
        raise ValueError("costs shape must be (supply leng, demand len)")

    m, n = costs.shape
    allocation = np.zeros((m, n), dtype=int)
    remaining_supply = supply.copy()
    remaining_demand = demand.copy()

    rows_active = np.ones(m, dtype=bool)
    cols_active = np.ones(n, dtype=bool)

    while rows_active.any() and cols_active.any():
        # find the minimum cost among active rows/cols.
        # prefer the cell that allows the largest allocation
        min_cost = None
        max_alloc = -1
        min_i = min_j = None
        for i in range(m):
            if not rows_active[i]:
                continue
            for j in range(n):
                if not cols_active[j]:
                    continue
                c = costs[i, j]
                a = min(remaining_supply[i], remaining_demand[j])
                if min_cost is None or c < min_cost or (c == min_cost and a > max_alloc):
                    min_cost = c
                    max_alloc = a
                    min_i, min_j = i, j

        amount = min(remaining_supply[min_i], remaining_demand[min_j])
        allocation[min_i, min_j] = amount
        remaining_supply[min_i] -= amount
        remaining_demand[min_j] -= amount

        if remaining_supply[min_i] == 0:
            rows_active[min_i] = False
        if remaining_demand[min_j] == 0:
            cols_active[min_j] = False

    total_cost = int((allocation * costs).sum())
    return allocation, total_cost

if __name__ == '__main__':

    demand = np.array([[3,3,4,5,6]])
    supply = np.array([[4, 8, 9]])
    costs = np.array([[2, 11, 10, 3, 7], [1, 4, 7, 2, 1], [3, 9, 4, 8, 12]])
    print(demand)
    print(supply)
    print(costs)
    allocation, total_cost = lcm(demand, supply, costs)
    
    print("allocation:")
    print(allocation)
    print("\ntotal Cost:", total_cost)