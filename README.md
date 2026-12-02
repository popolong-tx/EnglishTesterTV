# 单词锁 · WordLock

基于费曼学习法 + 艾宾浩斯记忆曲线的背单词程序，参考 GitHub [StudyOnTV](https://github.com/chadyi/StudyOnTV) 的"先学再解锁"模式。单文件 HTML，可直接运行，也可打包成 Android WebView 应用部署到闺蜜机。

## 当前状态

- 词库：**4984 词**（去重后）= 手写笔记 143 + KET A2 1719 + PET B1 1469 + FCE/Oxford B2 214 + 初中 323 + 高中（含高一）1116
- 音标覆盖 **4768 词**，例句覆盖 **4731 词**
- 家长初始密码：**000000**（设置页需先验证当前密码才能修改）
- 本地模拟：**逻辑 34 项 + 浏览器交互 43 项，全部通过**
- 部署：2026-11-30 已将修复版装回闺蜜机并验证守护拉回；本轮（12-02）KET/PET + 新密码版已打包并在模拟器完成 14/14 混沌测试，待用户确认后装回闺蜜机
- 模拟器验证（2026-11-29）：Android TV API 36 / 1920×1080，APK 安装、无障碍守护、未解锁拦截、密码解锁后不打扰、息屏重锁、完成 10 词后当日放行且息屏不重锁，**全部通过，无 ANR**
- 混沌测试（2026-12-02 更新版）：`tools/chaos_test.py`，14 项随机/异常/竞态/边界场景 **14/14 通过**，报告见 `tools/chaos_report.md`（新增 KET/PET 切换、改密码需验证旧密码两项）
- APK：`android/app/build/outputs/apk/release/app-release.apk`（1.1MB，已签名可安装；含 Kiosk 冷却拉回、亮屏重载锁屏页、最近任务面板自动关闭）

## 功能

| 功能 | 说明 |
|---|---|
| 临时解锁 | 家长初始密码 `000000`（设置页可改，需先验证当前密码）；输对即通知守护放行，期间不拉起应用、不打断其它程序；屏幕一关就失效，再亮屏需重新输入；密码输错后输入框自动清空，避免残留导致下一次正确密码被判错 |
| KET/PET 词库 | KET A2 2025 版 1719 词 + PET B1 2025 版 3099 词（合并后新增 1719/1469 词，含英式音标+中文+例句）；设置页可切换"只看 KET A2 / 只看 PET B1" |
| 每日目标 | 默认 10 词；达标后"解锁并进入桌面"当天有效，息屏重开不再要求重做 |
| 防切走 | 主页键/最近任务键被拦截，切到后台立即拉回前台；只有点"解锁并进入桌面"才能合法离开 |
| 解锁后不打扰 | 完成当日任务解锁后守护放行到当天 23:59:59；密码解锁后放行到下次息屏（12 小时兜底）。两种放行期间守护都不拉起应用、不阻碍其它程序 |
| 费曼三步 | ① 主动回忆（看单词 + 音标，自己说中文）→ ② 揭示答案 + 自评 → ③ 四选一巩固 |
| 音标与例句 | 学习卡片展示美/英双音标、阶段标签与真实语境例句；选择题和答后反馈同样带音标、例句 |
| 分阶段学习 | 设置页可切换"全部 / 我的笔记 / 初中 / 高中 / FCE B2"，只练选定范围 |
| 答错提示 | 答错高亮正确选项、显示正确答案，进度不跳过，自动加入重练 |
| 记忆曲线 | 完全对 1→2→4→7→15→30 天；基本对短间隔；答错归零重练；到期词优先 |
| 词库导入 | 支持本程序 JSON 与 StudyOnTV 题库 JSON，自动去重，保留音标例句字段 |
| 学习统计 | 总词数 / 笔记 / KET / PET / 初中 / 高中 / FCE / 今日待复习，进度跨重启保存在 localStorage |

## 文件结构

```
wordlock/
├── index.html                 主程序（4984 词已内嵌，单文件可运行）
├── data/
│   ├── mywords.json           手写笔记词条（143 条去重后）
│   ├── fce.json               Oxford 3000 B2 / FCE 托底词
│   ├── raw/ket.json           KET A2 2025 版原始词表（1723 词）
│   ├── raw/pet.json           PET B1 2025 版原始词表（3099 词）
│   ├── raw/初中.jsonl         开源词库原始数据（3223 行）
│   ├── raw/高中.jsonl         开源词库原始数据（6008 行）
│   ├── full-bank.json         合并去重后的统一词库（含音标例句，4984 词）
│   └── studyontv-bank.json    4984 题 StudyOnTV 兼容题库
├── tools/
│   ├── download_banks.py      通过 GitHub Blob API 下载开源词库
│   ├── download_ketpet.py     下载 KET/PET 词表（Blob API）
│   ├── check_banks.py         核查词库去重与释义覆盖
│   ├── make_full_bank.py      合并六类词库 + 补音标例句
│   ├── parse_words.py         从 英语词汇整理.md 解析词条
│   ├── make_fce.py            生成 FCE 词库
│   ├── build.py               内嵌词库 + 生成 StudyOnTV 题库
│   ├── simulate.js            逻辑模拟测试（34 项）
│   ├── browser_test.js        浏览器交互测试（43 项）
│   ├── chaos_test.py          模拟器混沌测试（14 项，可重复执行）
│   ├── chaos_report.md        混沌测试报告
│   └── emu_ui.py              模拟器 UI 元素精确定位辅助
└── README.md
```

## 构建与签名

需要 Android SDK（compileSdk 37）与 JDK 11+：

```bash
cd android
./gradlew assembleRelease
```

正式签名材料 `.signing/` 未随仓库发布。若本地放置 `.signing/standalone.p12` 与 `.signing/signing.properties`，构建脚本会使用正式签名；否则 release 回退到 Android debug 签名。安装成品可直接下载 [v1.0.0 Release](https://github.com/popolong-tx/EnglishTesterTV/releases/tag/v1.0.0) 里的 APK。

浏览器本地直接打开 `file://` 页面可能空白，建议用本地 HTTP 服务：`python -m http.server 8899`。

## 后续拍照加词的流程

1. 把新照片发给 WorkBuddy，转成词条。
2. 追加到 `../英语词汇整理.md` 与 `data/mywords.json`。
3. 依次运行 `python tools/make_full_bank.py`、`python tools/build.py` 重新合并并内嵌。
4. 不想重建程序时，也可在"词库/设置 → 导入新词"粘贴新词 JSON（支持 `phonetic`、`examples` 字段），即时生效。

## 数据来源与版权说明

- 手写笔记：用户提供的 13 张照片转写。
- FCE 托底：Oxford 3000 CEFR B2 级别词表（Kolia951/The_Oxford_3000_CEFR）。
- KET/PET：[wutao667/english-vocab-lists](https://github.com/wutao667/english-vocab-lists)，剑桥 A2 Key / B1 Preliminary 2025 版词表（1723/3099 词，含英式音标、中文释义、例句），**仅限个人家庭学习使用，勿商用**。
- 初中/高中词库：[KyleBing/english-vocabulary](https://github.com/KyleBing/english-vocabulary) 的带例句 jsonl，其数据爬取自商业背单词 App，**仅限个人家庭学习使用，勿商用**。
- StudyOnTV：仅参考其"先学再解锁"模式与题库格式，未复制其源码；原项目声明仅限个人家庭使用。

## 解锁与防切走规则

1. 开机、息屏再亮屏、从后台被拉回，一律显示锁定页。
2. 未完成当天目标时，只有两步可离开：
   - 完成当天 10 词 → 点"解锁并进入桌面"（当天有效）；
   - 家长输入密码 → **临时解锁**，出现"解锁并进入桌面"按钮，但屏幕一关立刻失效，再亮屏必须重新输入。
3. HOME 键、最近任务键、从程序切换切走、直接启动其他应用，都会被应用自动拉回前台，并重新锁定。
4. 应用不设常亮，屏幕按系统超时熄灭；亮屏后回到第 1 条。

## 部署到闺蜜机

采用方案 B：`android/` 是最小 WebView 壳（Java，`file:///android_asset/index.html`），全屏 + 横屏 + 开机自启（BootReceiver 注册 BOOT_COMPLETED）+ 防切走（拦截 HOME/最近任务键、后台自动拉回）。**不再常亮**，屏幕熄灭后网页自动重新上锁。复用 LibreTV 的签名证书，与已装应用签名兼容。

已执行：
- 构建：`gradle-9.8.2/bin/gradle -p android assembleRelease --offline`（JDK 21，SDK 在 `TOOL/.workbuddy/tmp/buildenv/sdk`）
- 安装：`adb connect 192.168.31.107:5555` → `adb install -r app-release.apk`
- 设备实测：锁定页、学习页、音标例句渲染、密码 `000000` 临时解锁、词库统计（4984/143/1719/1469/323/1116/214）全部正常
- 设备实测（本轮新增）：息屏再亮屏自动重新上锁、"解锁并进入桌面"按钮消失；HOME 键 / 最近任务键 / 直接启动 tvhome 均被拉回应用；点"解锁并进入桌面"可合法进入桌面且不被拉回

方案 C（可选）：把 `data/studyontv-bank.json` 导入 StudyOnTV App 的题库，直接用其管控与家长面板。

> 注意：WebView 用 `file:///android_asset/` 加载，localStorage 正常持久化学习进度。ADB 工具在 `D:/workbuddy_space/2026-10-21-19-27-15/.workbuddy/tmp/platform-tools/platform-tools/adb.exe`；Wi-Fi ADB 易掉线，每条命令前先 `adb connect`。设备 IP 可能因 DHCP 变化，必要时扫网段 5555 端口。
