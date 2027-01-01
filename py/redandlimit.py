import os
import random
from collections import defaultdict

# ==================== 配置区 ====================
# 每个 name 随机保留的最大数量（方便随时修改）
LIMIT_PER_NAME = 10

# 输入与输出文件路径
INPUT_FILE = "mid/1.txt"
OUTPUT_FILE = "mid/2.txt"
# ================================================


def random_select_by_name():
    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(f"找不到输入文件: {INPUT_FILE}，请先运行 py/vit.py")

    # 按 name 分组存储所有对应的完整行
    grouped = defaultdict(list)

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or "," not in line:
                continue

            # 只按第一个逗号分割，防止 url 本身包含逗号
            name, url = line.split(",", 1)
            name = name.strip()
            url = url.strip()

            if name and url:
                grouped[name].append(f"{name},{url}")

    # 先将筛选结果写入内存缓存
    buffer = []
    for name, items in grouped.items():
        if len(items) > LIMIT_PER_NAME:
            # 超过限制时，随机不重复抽取 LIMIT_PER_NAME 条
            selected = random.sample(items, LIMIT_PER_NAME)
        else:
            # 未超过限制时全部保留，并随机打乱顺序
            selected = items[:]
            random.shuffle(selected)

        buffer.extend(selected)

    # 确保输出目录 a/ 存在
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    # 最后一次性写入文件 a/2.txt
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        if buffer:
            f.write("\n".join(buffer) + "\n")

    print(
        f"完成！共处理 {len(grouped)} 个分类，"
        f"每个最多随机选取 {LIMIT_PER_NAME} 条，"
        f"总计写入 {len(buffer)} 行到 {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    random_select_by_name()
