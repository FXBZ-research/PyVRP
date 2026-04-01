import pyvrp
import pyvrp.plotting
import pyvrp.stop

# 数据准备
DEPOT_COORDINATES = (51.0, 51.0)
COORDINATES = [(39, 76.5), (64.2, 47), (73, 61), (32, 38.8)]
DEMANDS = [5, 3, 7, 2]

m = pyvrp.Model()

# --- 核心修改点 1: 直接传 x, y ---
depot = m.add_depot(
    x=DEPOT_COORDINATES[0], 
    y=DEPOT_COORDINATES[1],
    name="Depot"
)

# 添加车辆类型
vehicles = m.add_vehicle_type(num_available=2, capacity=20)

# --- 核心修改点 2: 直接传 x, y ---
for idx in range(len(COORDINATES)):
    m.add_client(
        x=COORDINATES[idx][0], 
        y=COORDINATES[idx][1],
        delivery=DEMANDS[idx],
        name=f"Client {idx + 1}"
    )

# --- 核心修改点 3: 遍历位置计算距离 ---
# 现在可以通过 m.locations 直接访问所有已添加的点
for frm in m.locations:
    for to in m.locations:
        # 计算曼哈顿距离
        dist = int(abs(frm.x - to.x) + abs(frm.y - to.y))
        m.add_edge(frm, to, distance=dist)

# 求解
res = m.solve(stop=pyvrp.stop.MaxRuntime(1)) 

print(res)