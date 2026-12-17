#!/usr/bin/env python3
"""Python CLI runner for ai-giao-vien."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "slug": "ai-giao-vien",
  "title": "AI Giáo Viên - Create lesson plans, exam matrices, and lectures | Soạn giáo án, đề thi và bài giảng",
  "description": "Create lesson plans, exam matrices, and lectures. Soạn giáo án, đề thi và bài giảng. Target: Teachers / Giáo viên.",
  "prompts": [
    "Khi giáo viên cần soạn Kế hoạch bài dạy (KHBD) mới hoặc chuyển đổi giáo án cũ sang chuẩn Công văn 5512 / 2345 theo định hướng phát triển phẩm chất, năng lực",
    "Khi cần xây dựng đề kiểm tra giữa kỳ, cuối kỳ, kiểm tra 15 phút / 45 phút kèm ma trận đề 4 mức độ (Nhận biết, Thông hiểu, Vận dụng, Vận dụng cao), bảng đặc tả và hướng dẫn chấm / đáp án chi tiết",
    "Khi cần phác thảo kịch bản slide bài giảng, câu hỏi tương tác nhanh (warm-up/exit ticket) hoặc phiếu học tập, rubric đánh giá hoạt động nhóm cho học sinh"
  ],
  "requiredFields": [
    "goal",
    "context",
    "audience",
    "outputFormat"
  ]
}""")


def build_template() -> Dict[str, str]:
    return {field: "" for field in SKILL_SPEC["requiredFields"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    missing: List[str] = []
    present: List[str] = []
    for field in SKILL_SPEC["requiredFields"]:
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    return {"slug": SKILL_SPEC["slug"], "ready": len(missing) == 0, "present": present, "missing": missing}


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    args = parser.parse_args()
    if args.template:
        Path(args.template).write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0
    if args.validate:
        report = validate_payload(json.loads(Path(args.validate).read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    print(json.dumps({"slug": SKILL_SPEC["slug"], "title": SKILL_SPEC["title"], "fields": SKILL_SPEC["requiredFields"]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
