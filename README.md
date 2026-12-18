# 日语打卡：N4 → N1 语法 + 单词 + 精听

在线访问：https://zhijieliang0626.github.io/jlpt-grammar-daka/

- `index.html` 目录页
- `grammar.html` 语法打卡：22 天走完 N4–N1 共 474 条语法。每天复习昨天的语法（中译日造句），学新语法，盖章打卡；第 7、14、21 天周复习，没记住的进错题本
- `verb.html` / `adv.html` / `suru.html` 动词、副词、する名词打卡
- `choukai.html` N1・EJU 难度精听打卡：14 天、每天 4 段约 35 句（讲课、对话、新闻、求职）。用浏览器的日语语音朗读，听一句写一句，对答案、看注音和中文，没听懂的进难句本，第二天先重听。还有一个外部音频精听工具（A-B 循环、退 3 秒、变速），可配合 JASSO 公开的 EJU 真题音频。材料源文件在 `src/choukai/`，`python3 src/choukai/scripts/build.py src/choukai/data data-choukai.json` 重新生成（需要 sudachipy、sudachidict_core）。

进度保存在浏览器 localStorage，可用页面底部的备份码在设备之间迁移。独立网站上没有 Claude 批改，改为“复制批改提示词”，粘贴到 Claude 对话里使用。

## 来源与许可

- 精听材料为自写；注音由 SudachiPy 自动生成。
- 语法点清单参考 riyubao.jp 的语法一览；用法说明、例句与练习题为自写。
- 单词数据来自 [5mdld/anki-jlpt-decks](https://github.com/5mdld/anki-jlpt-decks)（作者 egg rolls），遵循 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans)，仅限非商业使用。
