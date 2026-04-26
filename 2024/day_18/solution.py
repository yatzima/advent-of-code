from collections import deque, defaultdict


def load_data(filename: str = 'input.txt') -> list:
    with open(filename, 'r') as f:
        data = f.read().splitlines()
        data = [d.split(',') for d in data]
        data = [(int(d[0]), int(d[1])) for d in data]
    return data
    

def write_data(solution1, solution2):
    with open('output.txt', 'w') as f:
        f.write(solution1)
        f.write('\n')
        f.write(solution2)


# BFS from given source s
def bfs(adj, start, end):
    # Create a queue for BFS
    q = deque()

    # Initially mark all the vertices as not visited
    # When we push a vertex into the q, we mark it as visited
    visited_dict = defaultdict(bool)
    n_vertices = len(adj)
    for x in range(n_vertices):
        for y in range(n_vertices):
            visited_dict[(x, y)] = False

    shortest_distance_from_s = defaultdict(float)
    shortest_distance_from_s[start] = 0
    for x in range(n_vertices):
        for y in range(n_vertices):
            shortest_distance_from_s[(x, y)] = float('inf')

    # Mark the source node as visited and enqueue it
    visited_dict[start] = True
    q.append(start)

    # Iterate over the queue
    while q:
        # Dequeue a vertex from queue and print it
        curr = q.popleft()
        print(curr, end=" ")

        # Get all adjacent vertices of the dequeued 
        # vertex. If an adjacent has not been visited, 
        # mark it visited and enqueue it
        for x in adj[curr]:
            if not visited_dict[x]:
                visited_dict[x] = True
                q.append(x)


def main():
    data = load_data('sample_input.txt')
    #data = load_data()
    n_vertices = 7
    graph = [[1 for _ in range(n_vertices)] for _ in range(n_vertices)]

    # Put walls
    i = 0
    for x, y in data:
        graph[x][y] = 0
        i += 1
        if i > 11:
            break

    # Create adjacency list
    adj_list = defaultdict(list)
    for x in range(n_vertices):
        for y in range(n_vertices):
            s = (x, y)
            adj_list[s] = []
            if x+1 < n_vertices:
                if graph[x+1][y] == 1:
                    adj_list[s].append((x+1, y))
            if y+1 < n_vertices:
                if graph[x][y+1] == 1: 
                    adj_list[s].append((x, y+1))
            if x-1 >= 0: 
                if graph[x-1][y] == 1: 
                    adj_list[s].append((x-1, y))
            if y-1 >= 0: 
                if graph[x][y-1] == 1: 
                    adj_list[s].append((x, y-1))
    print(adj_list)
    
    #for k, v in adj_list.items():
    #    print(k, v)
    #for g in graph:
    #    print(g)

    start = (0, 0)
    end = (6, 6)
    bfs(adj_list, start, end)
    #write_data(solution1, solution2)


if __name__ == '__main__':
    main()
