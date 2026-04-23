# 综合卷作答区域识别服务 - API 接口文档

## 一、服务概述

**服务名称**: 综合卷作答区域识别

**服务描述**: 通过 AI OCR 识别学生手写试卷，提取题目手写答案及作答区域坐标信息

**工作流引擎**: n8n

---

## 二、接口信息

### 2.1 请求地址

```
POST https://n8n.iyunxiao.com/webhook/ai_group/answer_coordinate
```

### 2.2 请求方法

`POST`

### 2.3 Content-Type

`application/json`

---

## 三、请求参数 (Request)

### 3.1 请求体结构

```json
{
  "body": [
    {
      "blockId": "string",
      "taskKey": "string",
      "subjectId": "string",
      "subject_name": "string",
      "grade": "string",
      "question_type": "string",
      "problem": "string",
      "answer": "string",
      "totalScore": "number",
      "model_name": "string",
      "prompt": "string (可选)",
      "students": [
        {
          "kaohao": "string",
          "uploadKey": "string",
          "files": ["string"]
        }
      ]
    }
  ]
}
```

### 3.2 字段说明

| 字段名 | 类型 | 必填 | 说明 | 示例值 |
|--------|------|------|------|--------|
| blockId | string | 是 | 试卷批次ID | "block_001" |
| taskKey | string | 是 | 任务唯一标识 | "task_20240312_001" |
| subjectId | string | 是 | 科目ID | "subject_001" |
| subject_name | string | 是 | 科目名称 | "数学" |
| grade | string | 是 | 年级 | "高三" |
| question_type | string | 是 | 题目类型 | "综合题" |
| problem | string | 是 | 题目内容（题干） | "解下列方程..." |
| answer | string | 是 | 参考答案 | "x=1, y=2" |
| totalScore | number | 是 | 题目分值 | 10 |
| model_name | string | 否 | AI模型名称（默认 doubao-seed-2.0-pro） | "doubao-seed-2.0-pro" |
| prompt | string | 否 | 自定义提示词 | null |
| students[].kaohao | string | 是 | 考生考号 | "2024001" |
| students[].uploadKey | string | 是 | 上传标识 | "upload_123" |
| students[].files | string[] | 是 | 试卷图片URL列表 | ["https://example.com/image1.jpg"] |

### 3.3 文理科判定规则

系统会根据 `subject_name` 自动判定文理科：
- **文科科目**: 语文、英语、地理、政治、历史、社会
- **理科科目**: 其他所有科目

---

## 四、响应参数 (Response)

### 4.1 响应体结构

```json
{
  "model_name": "string",
  "result": "string",
  "key_result": [
    {
      "key": "string",
      "key_ocr": "string",
      "answer_coordinate": [number, number, number, number]
    }
  ],
  "kaohao": "string",
  "uploadKey": "string",
  "image": "string",
  "taskKey": "string",
  "grade": "string",
  "problem": "string",
  "answer": "string",
  "subject_name": "string",
  "question_type": "string",
  "totalScore": "number",
  "blockId": "string",
  "subjectId": "string"
}
```

### 4.2 字段说明

| 字段名 | 类型 | 说明 |
|--------|------|------|
| model_name | string | 使用的AI模型名称 |
| result | string | OCR完整识别文本结果 |
| key_result | array | 答案区域识别结果列表 |
| key_result[].key | string | 题号标识 |
| key_result[].key_ocr | string | 识别出的答案内容 |
| key_result[].answer_coordinate | number[] | 答案区域坐标 [x1, y1, x2, y2] |
| kaohao | string | 考生考号 |
| uploadKey | string | 上传标识 |
| image | string | 原始图片URL |
| taskKey | string | 任务唯一标识 |
| grade | string | 年级 |
| problem | string | 题目内容 |
| answer | string | 参考答案 |
| subject_name | string | 科目名称 |
| question_type | string | 题目类型 |
| totalScore | number | 题目分值 |
| blockId | string | 批次ID |
| subjectId | string | 科目ID |

---

## 五、请求示例

### 5.1 cURL 示例

```bash
curl -X POST 'https://n8n.iyunxiao.com/webhook/ai_group/answer_coordinate' \
  -H 'Content-Type: application/json' \
  -d '{
  "body": [
    {
      "blockId": "BLOCK_20240312001",
      "taskKey": "TASK_MATH_001",
      "subjectId": "SUBJ_001",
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
          "uploadKey": "UPLOAD_20240312_001",
          "files": ["https://example.com/papers/student_001_page1.jpg"]
        }
      ]
    }
  ]
}'
```

### 5.2 JavaScript 示例

```javascript
const response = await fetch('https://n8n.iyunxiao.com/webhook/ai_group/answer_coordinate', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    body: [{
      blockId: "BLOCK_20240312001",
      taskKey: "TASK_MATH_001",
      subjectId: "SUBJ_001",
      subject_name: "数学",
      grade: "高三",
      question_type: "综合题",
      problem: "已知函数 f(x) = x² - 2x + 1，求 f(x) 的最小值",
      answer: "当 x = 1 时，f(x) 取得最小值 0",
      totalScore: 10,
      model_name: "doubao-seed-2.0-pro",
      students: [{
        kaohao: "202401001",
        uploadKey: "UPLOAD_20240312_001",
        files: ["https://example.com/papers/student_001_page1.jpg"]
      }]
    }]
  })
});

const result = await response.json();
console.log(result);
```

---

## 六、响应示例

### 6.1 成功响应

```json
{
  "model_name": "doubao-seed-2.0-pro",
  "result": "21. (本小题满分10分)\n解：∵f(x)=x²-2x+1=(x-1)²\n∴当x=1时，f(x)取得最小值0",
  "key_result": [
    {
      "key": "21",
      "key_ocr": "(本小题满分10分)\n解：∵f(x)=x²-2x+1=(x-1)²\n∴当x=1时，f(x)取得最小值0",
      "answer_coordinate": [120, 340, 580, 520]
    }
  ],
  "kaohao": "202401001",
  "uploadKey": "UPLOAD_20240312_001",
  "image": ["https://example.com/papers/student_001_page1.jpg"],
  "taskKey": "TASK_MATH_001",
  "grade": "高三",
  "problem": "已知函数 f(x) = x² - 2x + 1，求 f(x) 的最小值",
  "answer": "当 x = 1 时，f(x) 取得最小值 0",
  "subject_name": "数学",
  "question_type": "综合题",
  "totalScore": 10,
  "blockId": "BLOCK_20240312001",
  "subjectId": "SUBJ_001"
}
```

---


## 七、注意事项

1. **坐标系统**:
   - `answer_coordinate` 格式为 `[x1, y1, x2, y2]`
   - (x1, y1) 为左上角坐标，(x2, y2) 为右下角坐标
   - 坐标单位为像素

2. **错误处理**:
   - 如遇解析失败，会尝试多种降级方案
   - 建议客户端捕获异常并处理

---
