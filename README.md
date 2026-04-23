# Answer Region Recognition Workflow

A workflow asset for recognizing answer regions in comprehensive exam sheets. The repository packages a workflow definition, API notes, and analysis documentation for answer-region extraction in educational OCR scenarios.

## What this project does

- Accepts exam-sheet inputs through a workflow endpoint
- Routes requests through an OCR-oriented orchestration pipeline
- Extracts answer-region information from comprehensive exam sheets
- Documents workflow structure, prompt use, and output handling

## Why it matters

This repository represents a focused but important part of education AI infrastructure: identifying where answers live on a page before downstream OCR or grading steps begin.

## Main assets

- `综合卷作答区域识别.json`: workflow definition
- `test_api.py`: request test script
- `区域坐标API接口文档.md`: API documentation
- `服务分析报告.md`: workflow analysis document

## Key capabilities

- Answer-region recognition
- Workflow orchestration
- OCR-oriented request formatting
- Prompt-driven extraction pipeline

## Notes

This public repository is a cleaned release version prepared for sharing and reference.
