#!/usr/bin/env python3
"""
综合卷作答区域识别服务 - API 测试脚本
"""

import json
import requests
from typing import Dict, Any
import sys


# ==================== 配置区 ====================
# n8n 服务地址
N8N_BASE_URL = "https://n8n.iyunxiao.com"
API_PATH = "/webhook/ai_group/answer_coordinate"
# ================================================


def build_test_request() -> Dict[str, Any]:
    """构建测试请求数据"""
    return {
        "body": [
            {
                "blockId": "BLOCK_TEST_001",
                "taskKey": "TASK_MATH_TEST_001",
                "subjectId": "SUBJ_MATH_001",
                "subject_name": "数学",
                "grade": "高三",
                "question_type": "综合题",
                "problem": "已知函数 f(x) = x² - 2x + 1，求 f(x) 的最小值",
                "answer": "当 x = 1 时，f(x) 取得最小值 0",
                "totalScore": 10,
                "model_name": "doubao-seed-2.0-pro",
                "students": [
                    {
                        "kaohao": "202401001",
                        "uploadKey": "UPLOAD_TEST_001",
                        "files": ["https://example.com/papers/test_student_001.jpg"]
                    }
                ]
            }
        ]
    }


def build_liberal_arts_request() -> Dict[str, Any]:
    """构建文科科目测试请求（语文）"""
    return {
        "body": [
            {
                "blockId": "BLOCK_TEST_002",
                "taskKey": "TASK_CHINESE_TEST_001",
                "subjectId": "SUBJ_CHINESE_001",
                "subject_name": "语文",
                "grade": "高三",
                "question_type": "作文",
                "problem": "请以'科技与人文'为题，写一篇不少于800字的文章",
                "answer": "参考作文内容...",
                "totalScore": 60,
                "students": [
                    {
                        "kaohao": "202401002",
                        "uploadKey": "UPLOAD_TEST_002",
                        "files": ["https://example.com/papers/chinese_essay_001.jpg"]
                    }
                ]
            }
        ]
    }


def print_request_info(data: Dict[str, Any]):
    """打印请求信息"""
    print("=" * 60)
    print("【请求信息】")
    print("=" * 60)
    print(f"请求地址: {N8N_BASE_URL}{API_PATH}")
    print(f"请求方法: POST")
    print(f"Content-Type: application/json")
    print("\n请求数据:")
    print(json.dumps(data, ensure_ascii=False, indent=2))


def print_response_info(response: requests.Response):
    """打印响应信息"""
    print("\n" + "=" * 60)
    print("【响应信息】")
    print("=" * 60)
    print(f"HTTP状态码: {response.status_code}")

    if response.status_code == 200:
        print("请求状态: 成功 ✓")
        try:
            result = response.json()
            print("\n响应数据:")
            print(json.dumps(result, ensure_ascii=False, indent=2))

            # 提取关键字段显示
            print("\n" + "-" * 60)
            print("【关键字段提取】")
            print("-" * 60)
            print(f"模型名称: {result.get('model_name', 'N/A')}")
            print(f"考号: {result.get('kaohao', 'N/A')}")
            print(f"科目: {result.get('subject_name', 'N/A')}")
            print(f"年级: {result.get('grade', 'N/A')}")
            print(f"题目类型: {result.get('question_type', 'N/A')}")
            print(f"分值: {result.get('totalScore', 'N/A')}")

            # OCR 结果
            ocr_result = result.get('result', '')
            if ocr_result:
                preview = ocr_result[:100] + "..." if len(ocr_result) > 100 else ocr_result
                print(f"\nOCR识别结果:\n{preview}")

            # key_result
            key_result = result.get('key_result', [])
            if key_result:
                print(f"\n识别到的答案区域数量: {len(key_result)}")
                for idx, item in enumerate(key_result, 1):
                    print(f"  [{idx}] 题号: {item.get('key', 'N/A')}")
                    print(f"      坐标: {item.get('answer_coordinate', 'N/A')}")

        except json.JSONDecodeError:
            print("响应不是有效的JSON格式")
            print(f"原始响应: {response.text[:500]}")
    else:
        print(f"请求状态: 失败 ✗")
        print(f"错误信息: {response.text}")


def send_request(data: Dict[str, Any]) -> requests.Response:
    """发送 API 请求"""
    url = f"{N8N_BASE_URL}{API_PATH}"
    headers = {
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, json=data, headers=headers, timeout=60)
        return response
    except requests.exceptions.Timeout:
        print("错误: 请求超时")
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        print(f"错误: 无法连接到服务器 {N8N_BASE_URL}")
        print("请检查:")
        print("  1. n8n 服务是否正在运行")
        print("  2. N8N_BASE_URL 配置是否正确")
        print("  3. 网络连接是否正常")
        sys.exit(1)
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)


def main():
    """主测试函数"""
    print("\n" + "=" * 60)
    print("     综合卷作答区域识别服务 - API 测试")
    print("=" * 60 + "\n")

    # 检查配置
    if N8N_BASE_URL == "https://your-n8n-domain.com":
        print("⚠️  警告: 请先修改脚本中的 N8N_BASE_URL 配置为实际的 n8n 服务地址")
        print("   编辑位置: test_api.py 第 11 行")
        print("\n继续执行演示测试（将显示请求格式）...\n")

    # 测试用例 1: 数学科目（理科）
    print("\n【测试用例 1: 数学科目（理科）】\n")
    request_data_1 = build_test_request()
    print_request_info(request_data_1)

    if N8N_BASE_URL != "https://your-n8n-domain.com":
        response_1 = send_request(request_data_1)
        print_response_info(response_1)

    # 测试用例 2: 语文科目（文科）
    print("\n\n" + "=" * 60)
    print("【测试用例 2: 语文科目（文科）】\n")
    request_data_2 = build_liberal_arts_request()
    print_request_info(request_data_2)

    if N8N_BASE_URL != "https://your-n8n-domain.com":
        response_2 = send_request(request_data_2)
        print_response_info(response_2)

    print("\n" + "=" * 60)
    print("测试完成!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
