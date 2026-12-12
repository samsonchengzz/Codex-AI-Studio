# Contributing

Use fictional data in reports. Include your OS, Python version, commands, expected behavior and observed results. For desktop issues, mention which chat management tools are available. Remove personal paths, chat IDs, account details, real product briefs and credentials before posting.

Run these checks from a clean checkout. Choose a new or empty directory outside the repository for the demo.

```sh
python3 -B -m unittest discover -s tests -v
python3 examples/ledger.py "$HOME/StudioContributionDemo" --lang en
```

Preserve local instructions and cover bug fixes with regression tests. Distinguish simulated desktop snapshots from real chat verification. Document new writes and network access. If the shipped file list changes, update the installer and the documented count.

## 参与改进

请使用虚构数据复现，说明系统、Python 版本、命令、预期和实际结果。先移除个人目录、账号、项目和聊天标识、真实需求及敏感凭据。运行上方测试并为修复补充回归用例。桌面端模拟与实测结果请分别记录。
