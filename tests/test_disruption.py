from pyvrp import Model
from pyvrp.stop import MaxRuntime

# 我们将建图和求解的过程封装成一个函数，方便每次遇到干扰时“重算”
def solve_routing_problem(disrupted_edges=None):
    if disrupted_edges is None:
        disrupted_edges = []
        
    m = Model()
    depot = m.add_depot(x=0, y=0)
    
    # 与之前相同的 4 个客户点
    clients = [
        m.add_client(x=0, y=10, delivery=10, tw_early=0, tw_late=50),     # 客户 1 (PyVRP 内部编号为 1)
        m.add_client(x=10, y=10, delivery=10, tw_early=10, tw_late=100),  # 客户 2 (编号 2)
        m.add_client(x=10, y=0, delivery=10, tw_early=20, tw_late=150),   # 客户 3 (编号 3)
        m.add_client(x=5, y=5, delivery=10, tw_early=0, tw_late=200),     # 客户 4 (编号 4)
    ]
    
    m.add_vehicle_type(num_available=2, capacity=20)
    
    nodes = [depot] + clients
    for i, frm in enumerate(nodes):
        for j, to in enumerate(nodes):
            # 检查这条边是否在中断列表中
            if (i, j) in disrupted_edges:
                distance = 999999  # 模拟道路断裂，赋予极大的惩罚值
            else:
                distance = abs(frm.x - to.x) + abs(frm.y - to.y)
                
            m.add_edge(frm, to, distance=distance, duration=distance)

    # 限制 1 秒极速重算
    result = m.solve(stop=MaxRuntime(1), display=False)
    return result

# ==========================================
# 阶段 1：灾害发生前的初始计划 (静态全局最优)
# ==========================================
print("【阶段 1】清晨 08:00，灾害尚未发生，生成初始路线...")
initial_result = solve_routing_problem()
print("初始路线：")
print(initial_result.best)
print(f"初始成本: {initial_result.cost()}\n")

# ==========================================
# 阶段 2：突发干扰！动态重算 (Dynamic Re-optimization)
# ==========================================
print("🚨 【突发事件】08:30 接到情报：客户 3 到客户 2 之间的必经桥梁断裂！")
print("⚡ 正在把断路信息传入引擎，触发紧急重算...")

# 强行把从客户 3 到客户 2 的边（即节点 3 到节点 2）设为中断
disruptions = [(3, 2)] 

new_result = solve_routing_problem(disrupted_edges=disruptions)
print("修复后的新路线：")
print(new_result.best)
print(f"新路线成本 (因为绕路而增加): {new_result.cost()}")