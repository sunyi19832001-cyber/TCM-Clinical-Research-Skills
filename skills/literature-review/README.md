# literature-review skill

把综述当作研究方法来做：设计 → 执行 → 分析 → 写作 → 质量审查。
方法学骨架来自 Snyder H. Literature review as a research methodology: An overview and guidelines. *J Bus Res* 2019;104:333–339. doi:10.1016/j.jbusres.2019.07.039，并补充医学报告规范（PRISMA 2020、PRISMA-ScR、SANRA、RAMESES、QUIPS、GRADE 等）。

## 结构
```
SKILL.md                         主流程（类型选择、四阶段、贡献升级、质量审查）
references/review-types.md       医学综述类型与报告规范速查（含中医综述要点）
references/protocol-template.md  检索前方案模板
references/quality-checklist.md  21 项四阶段质量评分 + 四大退稿红旗
assets/extraction-template.csv   数据提取表模板
scripts/check_review.py          稿件方法学透明度自动初筛
evals/VALIDATION.md              验证记录
```

## 使用
放入 Claude 的 skills 目录（或在 claude.ai 上传打包的 .skill 文件）；说"帮我写/审一篇综述"即可触发。
脚本：`python scripts/check_review.py 稿件.docx`

本 skill 的说明文字为原创中文表述，未复制 Snyder (2019) 原文段落；质量清单为依其四阶段思路独立编写的改编版本，分数线为经验划分。
