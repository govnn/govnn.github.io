import os
import requests

# ==================== 配置区 ====================
# 目标 txt 文本链接（替换为你实际的 链接A）
URL_A = "https://github.com/kakaxi-1/IPTV/raw/refs/heads/main/iptv.txt"

# 需要过滤掉的关键词（不区分大小写）
FILTER_KEYWORDS = ["kakaxi", "mp4", "时间"]

# 输出文件路径
OUTPUT_FILE = "a/1.txt"
# ================================================


def fetch_and_filter():
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    print(f"正在请求: {URL_A}")
    response = requests.get(URL_A, headers=headers, timeout=30)
    response.raise_for_status()
    # 自动识别编码（如果中文乱码可改为 response.encoding = "utf-8"）
    response.encoding = response.apparent_encoding or "utf-8"

    lines = response.text.splitlines()
    filtered_lines = []

    for line in lines:
        line = line.strip()
        # 去除空行
        if not line:
            continue

        # 去除包含指定关键词的行（不区分大小写）
        line_lower = line.lower()
        if any(kw.lower() in line_lower for kw in FILTER_KEYWORDS):
            continue

        # 可选：确保行内包含逗号（符合 CTV,http:// 格式）
        if "," not in line:
            continue

        filtered_lines.append(line)

    # 确保输出目录 a/ 存在
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    # 写入筛选后的结果
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        if filtered_lines:
            f.write("\n".join(filtered_lines) + "\n")

    print(f"完成！共保留 {len(filtered_lines)} 行，已写入 {OUTPUT_FILE}")


if __name__ == "__main__":
    fetch_and_filter()
