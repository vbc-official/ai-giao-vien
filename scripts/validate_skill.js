#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const f of SKILL_SPEC.requiredFields) tpl[f] = "";
  return tpl;
}

function validateInput(payload) {
  const missing = SKILL_SPEC.requiredFields.filter((f) => payload[f] === undefined || payload[f] === null || String(payload[f]).trim() === "");
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, missing };
}

function printPrompts() {
  SKILL_SPEC.prompts.forEach((p, i) => console.log(`${i + 1}. ${p}`));
}

if (require.main === module) {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    fs.writeFileSync(path.resolve(args[tplIdx + 1]), JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
  } else {
    console.log(JSON.stringify({ slug: SKILL_SPEC.slug, title: SKILL_SPEC.title, fields: SKILL_SPEC.requiredFields }, null, 2));
  }
}
module.exports = { SKILL_SPEC, buildTemplate, validateInput };
