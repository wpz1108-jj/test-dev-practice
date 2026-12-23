import os


def analyze_error_log(log_path):
    total_errors = 0
    error_counts = {}

    with open(log_path, 'r', encoding="utf-8") as f:
        for line in f:
            if ".ERROR:" in line:
                total_errors += 1
                parts = line.split(".ERROR:", 1)
                msg = parts[1].strip()
                error_counts[msg] = error_counts.get(msg, 0) + 1

    top_errors = sorted(error_counts.items(), key=lambda x: x[1], reverse=True)
    return total_errors, top_errors


if __name__ == "__main__":
    sample_path = os.path.join(os.path.dirname(__file__), "sample_laravel.log")
    total, top_list = analyze_error_log(sample_path)

    print(f"ERROR 总条数: {total}")
    for msg, cnt in top_list:
        print(f"  [{cnt}次] {msg}")

    assert total == 6, "ERROR_CODE_23000 误算"
    assert top_list[0][1] == 3, "排第一名的报错次数不等于 3"
    print("[PASS] 日志解析与频次断言通过！")
