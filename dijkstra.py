import streamlit as st
import heapq

# Complete graph dictionary as provided
graph = {
    'P': {'A1': 2.8, 'A3': 2.9, 'A4': 4, 'A6': 8, 'A7': 3.8, 'A8': 5.9, 'A9': 6.7, 'A10': 9, 'A11': 13, 'A12': 12.1, 'A13': 16.7, 'A14': 13.1, 'A15': 7.9, 'A16': 8.7, 'A17': 8.8, 'A18': 9.5, 'A19': 10.8, 'A20': 11.6, 'A21': 15.2, 'A22': 13.3, 'A23': 13, 'A24': 13.3, 'A25': 16, 'A26': 18.6, 'A27': 19.8, 'A28': 23.1, 'A29': 26.3, 'A30': 20.2, 'A31': 27.1, 'A32': 35.2, 'A33': 36.1, 'A34': 24.3, 'A35': 25.2, 'A36': 27.2, 'B1': 2.5, 'B3': 3.1, 'B4': 5.6, 'B5': 5, 'B8': 6.4, 'B9': 6.9, 'B10': 7.4, 'B11': 7.2, 'B12': 8.6, 'B13': 8, 'B15': 12.9, 'B16': 10.2, 'B17': 11.5, 'B18': 11.6, 'C1': 1.4, 'C2': 2.2, 'C3': 3.4, 'C4': 4.2, 'C5': 5, 'C7': 7, 'C8': 6.8, 'C9': 8.3, 'C10': 6.5, 'C12': 7, 'D1': 1.9, 'D3': 3.5, 'D5': 5, 'D6': 8, 'D12': 3.6},
    
    'A1': {'P': 2.8, 'A2': 2.7, 'A3': 2.1, 'A4': 2.3, 'A7': 1.9, 'A8': 4.4, 'A9': 4.9, 'A10': 7.8, 'A11': 11.2, 'A12': 10.3, 'A13': 14.9, 'A14': 11.3, 'A15': 6.2, 'A16': 7, 'A17': 7, 'A18': 7.9, 'A19': 9.9, 'A20': 10.7, 'A21': 13.9, 'A22': 11.5, 'A23': 11.2, 'A24': 11.6, 'A25': 14.2, 'A26': 16.9, 'A27': 18, 'A28': 21.4, 'A29': 24.2, 'A30': 18.2, 'A31': 24.1, 'A32': 32.9, 'A33': 34.8, 'A34': 22.1, 'A35': 23.1, 'A36': 25, 'D2': 9, 'D7': 4.9, 'D8': 4.8, 'D9': 2.7},
    
    'A2': {'A1': 2.7, 'D8': 2.1, 'D9': 2.2},
    
    'A3': {'P': 2.9, 'A1': 2.1, 'A4': 2},
    
    'A4': {'P': 4, 'A1': 2.3, 'A3': 2, 'A5': 2.7, 'A6': 4.2, 'A7': 2, 'A8': 3, 'A9': 3.9, 'A10': 7, 'A11': 11.1, 'A12': 9.9, 'A13': 14.6, 'A14': 11.1, 'A15': 6, 'A16': 6.8, 'A17': 6.8, 'A18': 8.4, 'A19': 10.2, 'A20': 11.1, 'A21': 14.3, 'A22': 10.3, 'A23': 11, 'A24': 12.1, 'A25': 14, 'A26': 16.7, 'A27': 18.1, 'A28': 22, 'A29': 24.7, 'A30': 18.7, 'A31': 23.8, 'A32': 32.6, 'A33': 34.6, 'A34': 21.8, 'A35': 23.6, 'A36': 25.5},
    
    'A5': {'A4': 2.7, 'A6': 3.3, 'B7': 0.6},
    
    'A6': {'P': 8, 'A4': 4.2, 'A5': 3.3, 'B4': 3.8, 'B6': 3.4, 'B7': 1.7, 'B8': 3.7, 'B9': 4.3, 'B10': 4.8, 'B11': 1.7, 'B12': 6, 'B16': 7.6, 'B17': 8.9, 'B18': 9},
    
    'A7': {'P': 3.8, 'A1': 1.9, 'A4': 2},
    
    'A8': {'P': 5.9, 'A1': 4.4, 'A4': 3},
    
    'A9': {'P': 6.7, 'A1': 4.9, 'A4': 3.9},
    
    'A10': {'P': 9, 'A1': 7.8, 'A4': 7},
    
    'A11': {'P': 13, 'A1': 11.2, 'A4': 11.1},
    
    'A12': {'P': 12.1, 'A1': 10.3, 'A4': 9.9, 'A28': 15.2},
    
    'A13': {'P': 16.7, 'A1': 14.9, 'A4': 14.6},
    
    'A14': {'P': 13.1, 'A1': 11.3, 'A4': 11.1},
    
    'A15': {'P': 7.9, 'A1': 6.2, 'A4': 6},
    
    'A16': {'P': 8.7, 'A1': 7, 'A4': 6.8, 'A17': 0.15, 'A19': 3.1},
    
    'A17': {'P': 8.8, 'A1': 7, 'A4': 6.8, 'A16': 0.15, 'B13': 1},
    
    'A18': {'P': 9.5, 'A1': 7.9, 'A4': 8.4},
    
    'A19': {'P': 10.8, 'A1': 9.9, 'A4': 10.2, 'A16': 3.1, 'B18': 0.8},
    
    'A20': {'P': 11.6, 'A1': 10.7, 'A4': 11.1},
    
    'A21': {'P': 15.2, 'A1': 13.9, 'A4': 14.3},
    
    'A22': {'P': 13.3, 'A1': 11.5, 'A4': 10.3},
    
    'A23': {'P': 13, 'A1': 11.2, 'A4': 11},
    
    'A24': {'P': 13.3, 'A1': 11.6, 'A4': 12.1},
    
    'A25': {'P': 16, 'A1': 14.2, 'A4': 14, 'A28': 6, 'A29': 7.3},
    
    'A26': {'P': 18.6, 'A1': 16.9, 'A4': 16.7},
    
    'A27': {'P': 19.8, 'A1': 18, 'A4': 18.1},
    
    'A28': {'P': 23.1, 'A1': 21.4, 'A4': 22, 'A12': 15.2, 'A25': 6, 'A36': 7.4},
    
    'A29': {'P': 26.3, 'A1': 24.2, 'A4': 24.7, 'A25': 7.3},
    
    'A30': {'P': 20.2, 'A1': 18.2, 'A4': 18.7},
    
    'A31': {'P': 27.1, 'A1': 24.1, 'A4': 23.8},
    
    'A32': {'P': 35.2, 'A1': 32.9, 'A4': 32.6},
    
    'A33': {'P': 36.1, 'A1': 34.8, 'A4': 34.6},
    
    'A34': {'P': 24.3, 'A1': 22.1, 'A4': 21.8, 'A36': 2.1},
    
    'A35': {'P': 25.2, 'A1': 23.1, 'A4': 23.6, 'A36': 3.1},
    
    'A36': {'P': 27.2, 'A1': 25, 'A4': 25.5, 'A28': 7.4, 'A34': 2.1, 'A35': 3.1},
    
    'B1': {'P': 2.5, 'B2':0.3},
    
    'B2': {'B1': 0.3, 'B3': 0.5},
    
    'B3': {'P': 3.1, 'B2': 0.5, 'B4': 2.5},
    
    'B4': {'P': 5.6, 'A6': 3.8, 'B3': 2.5, 'B5': 2.4, 'B6': 0.2},
    
    'B5': {'P': 5, 'B4': 2.4, 'B6': 1.5},
    
    'B6': {'A6': 3.4, 'B4': 2, 'B5': 1.5, 'B7': 3.9, 'B8': 0.35},
    
    'B7': {'A5': 0.6, 'A6': 1.7, 'B6': 3.9},
    
    'B8': {'P': 6.4, 'A6': 3.7, 'B6': 0.35, 'B9': 2, 'B10': 1.5},
    
    'B9': {'P': 6.9, 'A6': 4.3, 'B8': 2, 'B10': 0.55, 'B11': 0.4, 'B12': 1.7, 'B13': 1.1},
    
    'B10': {'P': 7.4, 'A6': 4.8, 'B8': 1.5, 'B9': 0.55},
    
    'B11': {'P': 7.2, 'A6': 1.7, 'B9': 0.4, 'B12': 1.1},
    
    'B12': {'P': 8.6, 'A6': 6, 'B9': 1.7, 'B11': 1.1, 'B13': 0.65, 'B16': 2.5},
    
    'B13': {'P': 8, 'A17': 1, 'B9': 1.1, 'B12': 0.65, 'B16': 3.1, 'B17': 3.6, 'B18': 4.7},
    
    'B14': {'B16': 2.2, 'B17': 1.8},
    
    'B15': {'P': 12.9, 'B17': 3.9, 'B18': 3.7, 'C16': 2.9, 'C18': 1.7},
    
    'B16': {'P': 10.2, 'A6': 7.6, 'B12': 2.5, 'B13': 3.1, 'B14': 2.2, 'B17': 2.2},
    
    'B17': {'P': 11.5, 'A6': 8.9, 'B13': 3.6, 'B14': 1.8, 'B15': 3.9, 'B16': 2.2, 'B18': 1.1, 'C16': 4.5},
    
    'B18': {'P': 11.6, 'A6': 9, 'A19': 0.8, 'B13': 4.7, 'B15': 3.7, 'B17': 1.1},
    
    'C1': {'P': 1.4, 'C2': 0.8},
    
    'C2': {'P': 2.2, 'C1': 0.8, 'C3': 1.3},
    
    'C3': {'P': 3.4, 'C2': 1.3, 'C4': 2},
    
    'C4': {'P': 4.2, 'C3': 2, 'C5': 0.75, 'D3': 23.9, 'D12': 22.8},
    
    'C5': {'P': 5, 'C4': 0.75, 'C6': 0.17, 'C7': 2, 'C8': 3.8, 'C10': 1.2},
    
    'C6': {'C5': 0.17},
    
    'C7': {'P': 7, 'C5': 2, 'C8': 2.7, 'C10': 2.3, 'D3': 18, 'D12': 15},
    
    'C8': {'P': 6.8, 'C5': 3.8, 'C7': 2.7, 'C9': 2.7, 'C12': 0.4, 'C15': 1.6},
    
    'C9': {'P': 8.3, 'C8': 2.7, 'C15': 0.9},
    
    'C10': {'P': 6.5, 'C5': 1.2, 'C7': 2.3, 'C11': 0.7, 'C12': 1.5, 'C13': 3.3, 'C14': 3.1},
    
    'C11': {'C10': 0.7},
    
    'C12': {'P': 7, 'C8': 0.4, 'C10': 1.5, 'C14': 3.1, 'C15': 1.6},
    
    'C13': {'C10': 3.3},
    
    'C14': {'C10': 3.1, 'C12': 3.1, 'C15': 1.6},
    
    'C15': {'C8': 1.6, 'C9': 0.9, 'C12': 1.6, 'C14': 1.6, 'C16': 1.6, 'C17': 2.5},
    
    'C16': {'B15': 2.9, 'B17': 4.5, 'C15': 1.6},
    
    'C17': {'C15': 2.5},
    
    'C18': {'B15': 1.7},
    
    'D1': {'P': 1.9, 'D2': 2.7, 'D10': 2.7},
    
    'D2': {'A1': 9, 'D1': 2.7, 'D3': 1.5},
    
    'D3': {'P': 3.5, 'C4': 23.9, 'C7': 18, 'D2': 1.5, 'D4': 1.8, 'D5': 1, 'D12': 5.3},
    
    'D4': {'D3': 1.8, 'D5': 1.7, 'D12': 6.4},
    
    'D5': {'P': 5, 'D3': 1, 'D4': 1.7, 'D6': 1.6, 'D7': 1.6, 'D8': 2.1},
    
    'D6': {'P': 8, 'D5': 1.6, 'D8': 1.6, 'D9': 3.6},
    
    'D7': {'A1': 4.9, 'D5': 1.6, 'D8': 0.4},
    
    'D8': {'A1': 4.8, 'A2': 2.1, 'D5': 2.1, 'D6': 1.6, 'D7': 0.4},
    
    'D9': {'A1': 2.7, 'A2': 2.2, 'D6': 3.6},
    
    'D10': {'D1': 2.7, 'D11': 1.5},
    
    'D11': {'D10': 1.5, 'D12': 0.9},
    
    'D12': {'P': 3.6, 'C4': 22.8, 'C7': 15, 'D3': 5.3, 'D4': 6.4, 'D11': 0.9}
}

def dijkstra(graph, start, end):
    pq = [(0, start)]
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous_nodes = {node: None for node in graph}

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_node == end:
            break

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous_nodes[current]
    path.reverse()

    return (distances[end], path) if distances[end] != float('inf') else (None, [])

# Streamlit UI

st.markdown(
    """
    <h1 style='text-align: center; color: #4A90E2;'>Shortest Path Finder</h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    This interactive app helps you find the shortest path and distance between two points in a complex network.
    
    - Select your **start** and **end** locations using the dropdown menus below.
    - Click **Find Shortest Path** to see the shortest route and total distance.
    - The network is based on weighted edges representing distances in kilometers.
    
    Use this tool for route planning, logistics, or educational purposes.
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    start = st.selectbox("Select Start Point", options=list(graph.keys()), help="Choose the starting location for your path.")

with col2:
    end = st.selectbox("Select End Point", options=[node for node in graph.keys() if node != start], help="Choose the destination point.")

st.markdown(
    """
    <div style='text-align: center; padding: 10px;'>
    <small style='color: grey;'>Note: Start and end points cannot be the same.</small>
    </div>
    """,
    unsafe_allow_html=True)

if st.button("Find Shortest Path"):
    shortest_distance, shortest_path = dijkstra(graph, start, end)
    if shortest_distance is None:
        st.error(f"No path found from **{start}** to **{end}**.")
    else:
        st.success(f"Shortest distance: **{shortest_distance:.2f} km**")
        st.info(f"Path: **{' ➔ '.join(shortest_path)}**")

st.markdown("---")

