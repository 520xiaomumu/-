#!/usr/bin/env python3
"""Annotate colony.html Petri blocks with CORE/COMP layer markers. Comments only."""
from pathlib import Path

path = Path("/workspace/colony.html")
text = path.read_text()
orig = text

LAYERS = {
    "petri:agent": """  /* ════ LAYER 内核先、组件后（仿 Stem，不拆卸载块）════
   * CORE identity    四原语引擎 + MAP + 能力自发现 + 降级契约
   * CORE primitives  read/write/edit/run + agent.loop
   * CORE eyes        眼手十件套（观察是魂）
   * COMP:shared llmlite  多块启用的最低 AI 兜底
   * COMP:collab bridge   群聊 / @ / 互动（桥不在则单聊）
   * COMP:collab ai       大脑选择（ai 不在则 Lite）
   * COMP:collab ui-shell ui.state 语义之眼
   * COMP:ui dock         停靠栏 / 会话 / 消息渲染
   * COMP:edge voice      语音输入 / 朗读 / 气泡 / 附件
   * COMP:seed skills     知识随块
   */

""",
    "petri:ai": """  /* ════ LAYER 内核先、组件后（仿 Stem，不拆卸载块）════
   * CORE llm         协议适配 + provide(llm) + 配置 / 测通
   * COMP:shared form-css  设置表单件（bridge 可拿走同名副本）
   * COMP:ui settings      设置区
   * COMP:collab ui-shell  设置插槽
   * COMP:edge multimodal  图 / 视频 / 音乐 / 音色
   * COMP:edge seed-pack   配置随块出走
   * COMP:seed skills      知识随块
   */

""",
    "petri:bridge": """  /* ════ LAYER 内核先、组件后（仿 Stem，不拆卸载块）════
   * CORE protocol    colony-agent-v2 + BridgeClient
   * CORE group       群聊语义核
   * CORE facade      provide(bridge)
   * COMP:shared form-css  设置表单件（与 ai 同名，孤儿完整）
   * COMP:ui settings      设置区 / 独立 IM
   * COMP:collab agent     dock 成员 / 大脑
   * COMP:collab ai        端点当大脑
   * COMP:edge mailbox     信箱档管理
   * COMP:seed skills      知识随块
   */

""",
    "petri:code": """  /* ════ LAYER 内核先、组件后（仿 Stem，不拆卸载块）════
   * CORE manager     源码管理 / 搜索 / 分层解析
   * COMP:shared llmlite   多块启用的最低 AI 兜底
   * COMP:collab workflow  ephemeral 并行（在则用，不在则自洽）
   * COMP:collab agent     发给 agent
   * COMP:collab ai        解读 LLM
   * COMP:ui reader        阅读 / 解读页
   * COMP:seed skills      知识随块
   */

""",
    "petri:plugin-manager": """  /* ════ LAYER 内核先、组件后（仿 Stem，不拆卸载块）════
   * CORE plugin      write / edit / backup / revert / reload / ping
   * COMP:collab porter  fs.*（缺席如实报）
   * COMP:collab plugin  浏览器插件桥
   * COMP:ui panel       状态页
   * COMP:seed skills    知识随块
   */

""",
    "petri:porter": """  /* ════ LAYER 内核先、组件后（仿 Stem，不拆卸载块）════
   * CORE data        data.* + 归属显现
   * CORE net         net.fetch
   * COMP:collab ui-shell  卡片 / 桌面导入
   * COMP:collab stem      adopt / molt / 换代继承
   * COMP:edge fs          本地文件夹
   * COMP:ui pocket        口袋界面
   * COMP:seed skills      知识随块
   */

""",
    "petri:ui-shell": """  /* ════ LAYER 内核先、组件后（仿 Stem，不拆卸载块）════
   * CORE shell       骨架 / 插槽 / z 阶梯 / apps + store
   * CORE runner      iframe 窗
   * COMP:ui skin     token / 壁纸 / 开始菜单视觉
   * COMP:edge desktop   图标拖拽 / 文件夹
   * COMP:edge editor    点选编辑器
   * COMP:collab agent   气泡说话 / 底部避让
   * COMP:collab workflow 侧栏 / #sb-slot / .page
   * COMP:seed skills    知识随块
   */

""",
    "petri:workflow": """  /* ════ LAYER 内核先、组件后（仿 Stem，不拆卸载块）════
   * CORE tools       纯函数地基
   * CORE engine      DAG / 即焚 / 持久化
   * CORE facade      provide + SDK + catalog
   * COMP:shared llmlite   多块启用的最低 AI 兜底
   * COMP:collab ai        六模态节点
   * COMP:collab ui-shell  侧栏 / 画布页
   * COMP:collab apps      打包为节点
   * COMP:ui styles        wf- 前缀皮肤
   * COMP:ui editor        画布
   * COMP:edge pack        框选打包 / 导入导出
   * COMP:seed skills      知识随块
   */

""",
}

# Insert LAYER after each petri IIFE open. Unique by data-id + BLOCK line already precedes it.
for pid, layer in LAYERS.items():
    needle = f'<script type="colony/petri" data-id="{pid}">'
    i = text.find(needle)
    if i < 0:
        raise SystemExit(f"missing {pid}")
    fn = text.find("(function (ctx) {", i)
    if fn < 0 or fn > i + 800:
        raise SystemExit(f"open fn not near {pid}")
    insert_at = fn + len("(function (ctx) {\n")
    if "LAYER 内核先、组件后" in text[insert_at:insert_at + 80]:
        continue
    text = text[:insert_at] + layer + text[insert_at:]

# Section relabels: unique old comment -> new comment (same dash style so outlineOf still hits)
RELABELS = [
    # agent
    ("  /* ── LLMLite: 最低限度 AI 兜底 — openai 兼容 chat/chatStream, 三字段 endpoint/key/model 直连(无代理层)。",
     "  /* ── COMP:shared llmlite: 最低限度 AI 兜底 — openai 兼容 chat/chatStream, 三字段 endpoint/key/model 直连(无代理层)。"),
    ("  /* ── ai.chat/chatStream 智能兜底(覆盖注册): code 解读/工作流模型节点/任意 miniapp 的 SDK AI 调用与引擎同一判定 ——",
     "  /* ── COMP:shared llmlite-sdk: ai.chat/chatStream 智能兜底(覆盖注册): code 解读/工作流模型节点/任意 miniapp 的 SDK AI 调用与引擎同一判定 ——"),
    ("  /* ════ 眼手全套: 宿主侧十件套 + iframe 侧 shim + trace 缓冲, 全部随本块。",
     "  /* ════ CORE:eyes 眼手全套: 宿主侧十件套 + iframe 侧 shim + trace 缓冲, 全部随本块。"),
    ("  /* ════ 地图(常驻上下文的全部知识) ════ */",
     "  /* ════ CORE:map 地图(常驻上下文的全部知识) ════ */"),
    ("  /* ════ 四原语 ════ */",
     "  /* ════ CORE:primitives 四原语 ════ */"),
    ("  /* ════ dock 骨架 ════ */",
     "  /* ════ COMP:ui dock 骨架 ════ */"),
    ("  /* ════ dock 行为(位置/尺寸/气泡拖动, 持久化 dock.prefs) ════ */",
     "  /* ════ COMP:ui dock 行为(位置/尺寸/气泡拖动, 持久化 dock.prefs) ════ */"),
    ("  /* ════ 气泡播报(具身化第一步): 收起时在悬浮球上方说当前步骤; 🫧 可开关(settings 持久化) ════ */",
     "  /* ════ COMP:edge fab 气泡播报(具身化第一步): 收起时在悬浮球上方说当前步骤; 🫧 可开关(settings 持久化) ════ */"),
    ("  /* ── 群聊状态(在场即共享)与瞬态状态行: renderTranscript/renderMembers/send 共用, 须先于它们声明 ── */",
     "  /* ── COMP:collab bridge 群聊状态(在场即共享)与瞬态状态行: renderTranscript/renderMembers/send 共用, 须先于它们声明 ── */"),
    ("  /* ── 群聊 UI 是桥带来的(功能随块): 桥不在场 dock 降级为纯全能 agent 对话——标题去\"群聊\"、隐成员行(@键行/互动按钮各自已判空自隐) ── */",
     "  /* ── COMP:collab bridge UI 是桥带来的(功能随块): 桥不在场 dock 降级为纯全能 agent 对话——标题去\"群聊\"、隐成员行(@键行/互动按钮各自已判空自隐) ── */"),
    ("  /* ── 群聊(语义归桥): 参与名单/已读游标/@解析/delta 组装都在桥块 Agent.Group, 本块只做 dock 薄接线 —",
     "  /* ── COMP:collab bridge 群聊(语义归桥): 参与名单/已读游标/@解析/delta 组装都在桥块 Agent.Group, 本块只做 dock 薄接线 —"),
    ("  /* ════ 多会话(chat.sessions / chat.currentSession / chat.transcript.<sid>) ════ */",
     "  /* ════ COMP:ui sessions 多会话(chat.sessions / chat.currentSession / chat.transcript.<sid>) ════ */"),
    ("  /* ════ 群聊成员胶囊(内置 + bridge 在线成员): 点击=参与/退出群聊; 全能 agent 常驻不可退 — 与独立页同一交互 ════ */",
     "  /* ════ COMP:collab bridge 群聊成员胶囊(内置 + bridge 在线成员): 点击=参与/退出群聊; 全能 agent 常驻不可退 — 与独立页同一交互 ════ */"),
    ("  /* ════ @快捷键行: 只列参与成员+@所有人; 单击插@名, 双击锁定连聊; 没有@全能键 — 无@默认就是对他说 ════ */",
     "  /* ════ COMP:collab bridge @快捷键行: 只列参与成员+@所有人; 单击插@名, 双击锁定连聊; 没有@全能键 — 无@默认就是对他说 ════ */"),
    ("  /* ════ 互动模式(状态/次数/发言序/轮转都归桥 Group; 本块只留 running 瞬态 + 执行发言 + UI) ════",
     "  /* ════ COMP:collab bridge 互动模式(状态/次数/发言序/轮转都归桥 Group; 本块只留 running 瞬态 + 执行发言 + UI) ════"),
    ("  /* ════ 兜底大脑(LLMLite)配置行: petri:ai 不在岗时的最低限度配置面(colony 与独立穿衣通用) ════ */",
     "  /* ════ COMP:shared llmlite-ui 兜底大脑配置行: petri:ai 不在岗时的最低限度配置面(colony 与独立穿衣通用) ════ */"),
    ("  /* ════ 大脑选择(provider+model+🎙); petri:ai 不在岗 → LLMLite 兜底配置行 ════ */",
     "  /* ════ COMP:collab ai 大脑选择(provider+model+🎙); petri:ai 不在岗 → LLMLite 兜底配置行 ════ */"),
    ("  /* ════ 语音设置弹层(STT/TTS 厂商 + 音色 + 语速 → voice.prefs; 模型不落库, 现场由能力自报推导) ════ */",
     "  /* ════ COMP:edge voice 语音设置弹层(STT/TTS 厂商 + 音色 + 语速 → voice.prefs; 模型不落库, 现场由能力自报推导) ════ */"),
    ("  /* ════ 消息/步骤渲染(appendMsg/appendUserMsg/appendStep) + [[show:]] 出屏 ════",
     "  /* ════ COMP:ui render 消息/步骤渲染(appendMsg/appendUserMsg/appendStep) + [[show:]] 出屏 ════"),
    ("  /* ── 工具链面板: 每次任务一条链, 运行中展开, 结束折叠成\"⛓ N 步·点击展开\"; 行可点开看 args/result ── */",
     "  /* ── COMP:ui traces 工具链面板: 每次任务一条链, 运行中展开, 结束折叠成\"⛓ N 步·点击展开\"; 行可点开看 args/result ── */"),
    ("  /* ════ 朗读(口语化总结 → TTS → 缓存 → 播放/暂停) ════ */",
     "  /* ════ COMP:edge tts 朗读(口语化总结 → TTS → 缓存 → 播放/暂停) ════ */"),
    ("  /* ════ 附件(文本读内容/图片音频转 base64 + chips) ════ */",
     "  /* ════ COMP:edge attach 附件(文本读内容/图片音频转 base64 + chips) ════ */"),
    ("  /* ════ 发送(@路由: bridge 成员 / 内置引擎) ════ */",
     "  /* ════ CORE:send 发送(@路由: bridge 成员 / 内置引擎) ════ */"),
    ("  /* ════ 语音输入(一次授权终身复用) ════ */",
     "  /* ════ COMP:edge stt 语音输入(一次授权终身复用) ════ */"),

    # ai
    ("/* ── 外部大脑来源(RB-7): 其它块(桥端点等)经服务面注册记录来源, 读路径合并、永不落盘 settings ——",
     "/* ── COMP:collab bridge 外部大脑来源(RB-7): 其它块(桥端点等)经服务面注册记录来源, 读路径合并、永不落盘 settings ——"),
    ("/* ── 生图: POST /image_generation (image-01); 与 chat 完全不同的专用端点 ── */",
     "/* ── COMP:edge imagine 生图: POST /image_generation (image-01); 与 chat 完全不同的专用端点 ── */"),
    ("/* ── 生视频: POST /video_generation → task_id; 轮询 GET /query/video_generation?task_id=; 完成后 GET /files/retrieve?file_id= 取 download_url(三段式) ── */",
     "/* ── COMP:edge video 生视频: POST /video_generation → task_id; 轮询 GET /query/video_generation?task_id=; 完成后 GET /files/retrieve?file_id= 取 download_url(三段式) ── */"),
    ("/* ── 音乐: POST /music_generation → data.audio(hex)。统一层 LLM.generateMusic 按 music.generate 能力分发至此 ── */",
     "/* ── COMP:edge music 音乐: POST /music_generation → data.audio(hex)。统一层 LLM.generateMusic 按 music.generate 能力分发至此 ── */"),
    ("/* ── 设置区: renderProviderChips / renderProviderDetail(协议下拉从适配器注册表生成; 样式统一在顶部组件库) ── */",
     "/* ── COMP:ui settings 设置区: renderProviderChips / renderProviderDetail(协议下拉从适配器注册表生成; 样式统一在顶部组件库) ── */"),
    ("/* ── 音色模板: 按协议分发(MiniMax 动态拉取+兜底, 其余静态官方表; 未知协议如实返回空) ── */",
     "/* ── COMP:edge voices 音色模板: 按协议分发(MiniMax 动态拉取+兜底, 其余静态官方表; 未知协议如实返回空) ── */"),
    ("/* ── 配置种子: 保存→随块源码出走→导入方一次性播种(运输走现成的 saveBlock 覆盖层/wrapBlock 导出/adopt 检疫, 零新机制) ── */",
     "/* ── COMP:edge seed-pack 配置种子: 保存→随块源码出走→导入方一次性播种(运输走现成的 saveBlock 覆盖层/wrapBlock 导出/adopt 检疫, 零新机制) ── */"),
    ("/* ── 装配与出口 ── */",
     "/* ── CORE:export 装配与出口 ── */"),
    ("/* ── miniapp SDK 能力全套注册(谁提供能力谁注册; 全部过 allowMiniAppSDK 权限闸) ──",
     "/* ── CORE:sdk miniapp SDK 能力全套注册(谁提供能力谁注册; 全部过 allowMiniAppSDK 权限闸) ──"),
    ("/* ── agent 自配置门面: 用户把 Key 交给 agent → agent 自己配厂商/测通路/记台账/标注模型问题。",
     "/* ── COMP:collab agent 自配置门面: 用户把 Key 交给 agent → agent 自己配厂商/测通路/记台账/标注模型问题。"),

    # bridge
    ("  /* ════ 信箱档管理(纯 CLI agent, 折叠为\"高级\"): 审批 / 名单 / 撤销删除 ════ */",
     "  /* ════ COMP:edge mailbox 信箱档管理(纯 CLI agent, 折叠为\"高级\"): 审批 / 名单 / 撤销删除 ════ */"),
    ("  /* ════ 设置区(colony dock 内): 本机 agent 在插件管理, 页面管云端 webhook 接入 ════ */",
     "  /* ════ COMP:ui settings 设置区(colony dock 内): 本机 agent 在插件管理, 页面管云端 webhook 接入 ════ */"),
    ("  /* ════ 独立态(孤儿): 完整群聊 IM — 干净输入行/时间戳/状态行合并 ════ */",
     "  /* ════ COMP:ui solo 独立态(孤儿): 完整群聊 IM — 干净输入行/时间戳/状态行合并 ════ */"),
    ("  /* ═══════ Agent.Group — 群聊语义核(H-1 游标制: 在场即共享, 无开关无放行) ═══════",
     "  /* ═══════ CORE:group Agent.Group — 群聊语义核(H-1 游标制: 在场即共享, 无开关无放行) ═══════"),
    ("  /* ════ Bridge 门面: 统一「信箱档成员(BridgeClient)」+「直连端点成员(Endpoints)」两族 + 群聊语义(Group) ════",
     "  /* ════ CORE:facade Bridge 门面: 统一「信箱档成员(BridgeClient)」+「直连端点成员(Endpoints)」两族 + 群聊语义(Group) ════"),
    ("  /* ════ 装载与广播 ════ */",
     "  /* ════ CORE:boot 装载与广播 ════ */"),
    ("  /* ── miniapp SDK 面(桥自己注册, 谁提供能力谁注册; 无 ai 块也完整可用): 权限闸=插件成员行「SDK」勾选 ── */",
     "  /* ── CORE:sdk miniapp SDK 面(桥自己注册, 谁提供能力谁注册; 无 ai 块也完整可用): 权限闸=插件成员行「SDK」勾选 ── */"),

    # code
    ("  /* ── LLMLite: 最低限度 AI 兜底(S1 分摊; 原 const llm 是零消费者死代码, 删) — 解读真身在 iframe 里走 colony.ai.chat,",
     "  /* ── COMP:shared llmlite: 最低限度 AI 兜底(S1 分摊; 原 const llm 是零消费者死代码, 删) — 解读真身在 iframe 里走 colony.ai.chat,"),
    ("  /* ════ 解析引擎: 串行架构师 + 并发闸下的区域并发 ════ */",
     "  /* ════ CORE:engine 解析引擎: 串行架构师 + 并发闸下的区域并发 ════ */"),
    ("  /* ════ 源码管理器 + 阅读/搜索/解析视图 ════ */",
     "  /* ════ CORE:manager 源码管理器 + 阅读/搜索/解析视图 ════ */"),
    ("  /* ════ 解读页: 真身以 miniapp 形态挂载 ════ */",
     "  /* ════ COMP:ui reader 解读页: 真身以 miniapp 形态挂载 ════ */"),
    ("  /* ════ 桥接处理器: 真身的 miniapp/agent 能力由本块代答 ════ */",
     "  /* ════ COMP:collab agent 桥接处理器: 真身的 miniapp/agent 能力由本块代答 ════ */"),
    ("  /* ════ 卡片解读芯片: 数据=记录本体 analysis/analysisDraft, 随导出走 ════ */",
     "  /* ════ COMP:collab ui-shell 卡片解读芯片: 数据=记录本体 analysis/analysisDraft, 随导出走 ════ */"),

    # plugin-manager
    ("  /* ── 复用 porter 的 fs 能力面(直调已注册 handler; 缺席如实报) ── */",
     "  /* ── COMP:collab porter 复用 porter 的 fs 能力面(直调已注册 handler; 缺席如实报) ── */"),
    ("  /* ── 插件桥(复用 bg.js 原生 reload/ping 口, 零改插件): postMessage 请求 + 监听回包 ── */",
     "  /* ── COMP:collab plugin 插件桥(复用 bg.js 原生 reload/ping 口, 零改插件): postMessage 请求 + 监听回包 ── */"),
    ("  /* ── 能力面(agent 经 run call: 直达; 不注册任何 fs.* 同名 handler — 那是 porter 的地盘) ── */",
     "  /* ── CORE:sdk 能力面(agent 经 run call: 直达; 不注册任何 fs.* 同名 handler — 那是 porter 的地盘) ── */"),
    ("  /* ── skill 播种(知识随块): 教 agent 完整闭环 ── */",
     "  /* ── COMP:seed skills 播种(知识随块): 教 agent 完整闭环 ── */"),
    ("  /* ── 块页 UI: 状态总览 + 桥操作; 连接文件夹引导去 porter 设置区(不重造授权 UI) ── */",
     "  /* ── COMP:ui panel 块页 UI: 状态总览 + 桥操作; 连接文件夹引导去 porter 设置区(不重造授权 UI) ── */"),

    # porter
    ("  /* ── 外部连接: 一个不截断、不吞错的 net.fetch ──",
     "  /* ── CORE:net 外部连接: 一个不截断、不吞错的 net.fetch ──"),
    ("  /* ── 导入应用 ── */",
     "  /* ── COMP:collab apps 导入应用 ── */"),
    ("  /* ── 系统块导入: 检疫(禁用待激活) / 待孵化 ── */",
     "  /* ── COMP:collab stem 系统块导入: 检疫(禁用待激活) / 待孵化 ── */"),
    ("  /* ── 设置区: 仅导入/导出。新生与系统块管理统一在界面的源码管理入口, 不在此重复 ── */",
     "  /* ── COMP:ui settings 设置区: 仅导入/导出。新生与系统块管理统一在界面的源码管理入口, 不在此重复 ── */"),
    ("  /* ── 代际数据继承(修订#7 配套): stem换代 → 库名随 hash 变 → 新库空 → 从最近活跃的旧代库搬运用户数据。",
     "  /* ── COMP:collab stem 代际数据继承(修订#7 配套): stem换代 → 库名随 hash 变 → 新库空 → 从最近活跃的旧代库搬运用户数据。"),
    ("  /* ── fs.* 本地文件通道(S1 分摊): File System Access — 口袋通向真实磁盘, 工作区=用户磁盘上的真实文件夹。",
     "  /* ── COMP:edge fs 本地文件通道(S1 分摊): File System Access — 口袋通向真实磁盘, 工作区=用户磁盘上的真实文件夹。"),

    # ui-shell
    ("  /* ── 通用 modal / toast ── */",
     "  /* ── CORE:chrome 通用 modal / toast ── */"),
    ("  /* ── 窗口管理器: runner/文件夹窗登记进任务栏, 可最小化/恢复/置顶(inline z 限 56-84, 顶不过工作流90/agent dock130) ── */",
     "  /* ── CORE:windows 窗口管理器: runner/文件夹窗登记进任务栏, 可最小化/恢复/置顶(inline z 限 56-84, 顶不过工作流90/agent dock130) ── */"),
    ("  /* ── apps CRUD + store.*(全 Colony 唯一实现): 桌面是 miniapp 的家, 注册表与壳生死同频, 壳为提供者。",
     "  /* ── CORE:apps apps CRUD + store.*(全 Colony 唯一实现): 桌面是 miniapp 的家, 注册表与壳生死同频, 壳为提供者。"),
    ("  /* ── Runner(iframe): 应用运行窗, 登记进窗口管理器 ── */",
     "  /* ── CORE:runner Runner(iframe): 应用运行窗, 登记进窗口管理器 ── */"),
    ("  /* ── 桌面: 绝对定位图标 + 指针拖拽 + 文件夹(位置/文件夹存 settings:ui.desktop.*, 壳私有数据) ── */",
     "  /* ── COMP:edge desktop 桌面: 绝对定位图标 + 指针拖拽 + 文件夹(位置/文件夹存 settings:ui.desktop.*, 壳私有数据) ── */"),
    ("  /* ── 应用网格: 绝对定位桌面(位置持久化, 冲突自动找空位) ── */",
     "  /* ── COMP:edge desktop 应用网格: 绝对定位桌面(位置持久化, 冲突自动找空位) ── */"),
    ("  /* ── 开始菜单 Petri 列表: 错误/已改徽章; 已改徽章点击=恢复出厂 ── */",
     "  /* ── COMP:ui start 开始菜单 Petri 列表: 错误/已改徽章; 已改徽章点击=恢复出厂 ── */"),
    ("  /* ── 块页: 点开始菜单 Petri 条目 → 打开该块自己的功能界面 ── */",
     "  /* ── CORE:pages 块页: 点开始菜单 Petri 条目 → 打开该块自己的功能界面 ── */"),
    ("  /* ── 设置 modal: 壳出骨架, 各块经插槽注册自己的区 ── */",
     "  /* ── CORE:slots 设置 modal: 壳出骨架, 各块经插槽注册自己的区 ── */"),
    ("  /* ── 侧栏抽屉 + 任务栏 + 开始菜单接线 ── */",
     "  /* ── CORE:shell 侧栏抽屉 + 任务栏 + 开始菜单接线 ── */"),
    ("  /* ── 壁纸: kv settings:ui.wallpaper, 默认 picsum 随机; 预载失败保留当前(诚实 toast) ── */",
     "  /* ── COMP:ui wallpaper 壁纸: kv settings:ui.wallpaper, 默认 picsum 随机; 预载失败保留当前(诚实 toast) ── */"),
    ("  /* ── 视图定位(为 agent): 语义骨架 = 真实用户所见(当前在哪个界面/桌面有谁/开着什么); 主读运行时 DOM, 与 agent 眼手 runtime.snapshot(DOM 细节)/waitFor 互补 ── */",
     "  /* ── COMP:collab agent 视图定位: 语义骨架 = 真实用户所见(当前在哪个界面/桌面有谁/开着什么); 主读运行时 DOM, 与 agent 眼手 runtime.snapshot(DOM 细节)/waitFor 互补 ── */"),
    ("  /* ── 服务与事件(state=agent 视图定位) ── */",
     "  /* ── CORE:services 服务与事件(state=agent 视图定位) ── */"),
    ("  /* ── 界面样式(壳自己的功能页): 改设计 token, 立即生效并持久化 ── */",
     "  /* ── COMP:ui skin 界面样式(壳自己的功能页): 改设计 token, 立即生效并持久化 ── */"),
    ("  /* ── 气泡说话: 零改 agent。单击=录音/再点结束; 双击=打开对话框; 拖动=原样放行。",
     "  /* ── COMP:collab agent 气泡说话: 零改 agent。单击=录音/再点结束; 双击=打开对话框; 拖动=原样放行。"),
    ("  /* ══ 点选编辑器: 一个编辑器两种作用域 — 桌面右键=全局(宿主+一切可及帧) / runner ✎=只限该应用(差异只有 scope 字段)。",
     "  /* ══ COMP:edge editor 点选编辑器: 一个编辑器两种作用域 — 桌面右键=全局(宿主+一切可及帧) / runner ✎=只限该应用(差异只有 scope 字段)。"),

    # workflow
    ("  /* ═══════════════════ ① stem工具: 纯函数无依赖(esc/pad2/uid/mergeUp/foldEdgeInputs), 全文件零前向引用的地基 ═══════════════════ */",
     "  /* ═══════════════════ CORE:tools ① 纯函数地基(esc/pad2/uid/mergeUp/foldEdgeInputs), 全文件零前向引用 ═══════════════════ */"),
    ("  /* ═══════════════════ ② 引擎: 并行 DAG + 动态扩图 + 内建 kind — agent 读得最多的核 ═══════════════════ */",
     "  /* ═══════════════════ CORE:engine ② 并行 DAG + 动态扩图 + 内建 kind — agent 读得最多的核 ═══════════════════ */"),
    ("  /* ═══════════════════ ③ AI 自足区: 六模态唯一执行器 + LLMLite 兜底 — AI 节点不再有 miniapp 身体, 引擎 builtin 直执(双实现分叉就此消灭) ═══════════════════ */",
     "  /* ═══════════════════ COMP:collab ai ③ 六模态唯一执行器 + LLMLite 兜底 — AI 节点不再有 miniapp 身体, 引擎 builtin 直执 ═══════════════════ */"),
    ("  /* ── LLMLite: 最低限度 AI 兜底(S1 分摊) — openai 兼容; petri:ai 不在岗时模型节点(节点内 colony.ai.chat)仍可用。",
     "  /* ── COMP:shared llmlite: 最低限度 AI 兜底(S1 分摊) — openai 兼容; petri:ai 不在岗时模型节点(节点内 colony.ai.chat)仍可用。"),
    ("  /* ════ 内置「AI 节点」(种子 miniapp): 一个节点六模态(对话/生图/生视频/语音合成/语音转写/音乐), 模态是旋钮不是节点种类。",
     "  /* ════ COMP:collab ai 内置「AI 节点」(种子 miniapp): 一个节点六模态(对话/生图/生视频/语音合成/语音转写/音乐), 模态是旋钮不是节点种类。"),
    ("  /* ═══════════════════ ④ 数据层: 资产 / 定义存储 / 运行记录持久化 / 即焚运行时(一切运行的唯一管道) ═══════════════════ */",
     "  /* ═══════════════════ CORE:data ④ 资产 / 定义存储 / 运行记录持久化 / 即焚运行时 ═══════════════════ */"),
    ("  /* ═══════════════════ ⑤ 对外门面: provide + SDK 能力 + catalog(产品自述唯一集中地, skill 只放心法) ═══════════════════ */",
     "  /* ═══════════════════ CORE:facade ⑤ provide + SDK + catalog(产品自述唯一集中地, skill 只放心法) ═══════════════════ */"),
    ("  /* ═══════════════════ ⑥ 样式(wf- 前缀, 消费 GENE token; z-index 工作流=90) ═══════════════════ */",
     "  /* ═══════════════════ COMP:ui styles ⑥ wf- 前缀, 消费 GENE token; z-index 工作流=90 ═══════════════════ */"),
    ("  /* ═══════════════════ ⑦ 可视化编辑器: 画布/面板/运行视图/侧栏 ═══════════════════ */",
     "  /* ═══════════════════ COMP:ui editor ⑦ 画布/面板/运行视图/侧栏 ═══════════════════ */"),
    ("  /* ── 导入导出 .workflow.json: 工作流从\"寄生在浏览器\"变\"攥在手里的文件\"。导出懂套娃(▣ 节点连零件深打包), 导入=拖 json 进画布即现 ── */",
     "  /* ── COMP:edge iofile 导入导出 .workflow.json: 工作流从\"寄生在浏览器\"变\"攥在手里的文件\"。导出懂套娃(▣ 节点连零件深打包), 导入=拖 json 进画布即现 ── */"),
    ("  /* ════ 框选打包(工作流即节点): 选中的一组节点 → 存成子工作流 + 生成包装节点(miniapp, 进目录人人可复用) → 原地替换。",
     "  /* ════ COMP:collab apps 框选打包(工作流即节点): 选中的一组节点 → 存成子工作流 + 生成包装节点(miniapp, 进目录人人可复用) → 原地替换。"),
    ("  /* ════ 在壳侧栏(Desktop 下方): 工作流列表 + 即焚运行中; 点击切主区页(零闪), ✕ 删除。\"+新工作流\"在此单点建(首页/打开/切回都经此, 故首次首页即有入口) ════ */",
     "  /* ════ COMP:collab ui-shell 在壳侧栏(Desktop 下方): 工作流列表 + 即焚运行中; 点击切主区页(零闪), ✕ 删除。\"+新工作流\"在此单点建 ════ */"),
    ("  /* ════ 兜底首页(无宿主壳): 同一套主从工作室直挂 ctx.root, 独立导出不再全黑 ════ */",
     "  /* ════ COMP:ui solo 兜底首页(无宿主壳): 同一套主从工作室直挂 ctx.root, 独立导出不再全黑 ════ */"),
    ("  /* ═══════════════════ ⑧ 种子: 技能(心法) + 数据自报 ═══════════════════ */",
     "  /* ═══════════════════ COMP:seed ⑧ 技能(心法) + 数据自报 ═══════════════════ */"),
    ("  /* ═══════════════════ ⑨ 实例化(boot) ═══════════════════ */",
     "  /* ═══════════════════ CORE:boot ⑨ 实例化 ═══════════════════ */"),
]

# ai/bridge @module headers — prefix with CORE/COMP on the @module line
MODULE_RELABELS = [
    ("* @module      Foundation.Relay", "* @module      COMP:collab plugin Foundation.Relay"),
    ("* @module      Foundation.Net", "* @module      CORE:net Foundation.Net"),
    ("* @module      Foundation.Settings", "* @module      CORE:settings Foundation.Settings"),
    ("* @module      Agent.LLM\n", "* @module      CORE:llm Agent.LLM\n"),
    ("* @module      Agent.LLM.providers.openai-compatible", "* @module      CORE:llm Agent.LLM.providers.openai-compatible"),
    ("* @module      Agent.LLM.providers.local", "* @module      CORE:llm Agent.LLM.providers.local"),
    ("* @module      Agent.LLM.providers.anthropic", "* @module      CORE:llm Agent.LLM.providers.anthropic"),
    ("* @module      Agent.LLM.providers.gemini", "* @module      CORE:llm Agent.LLM.providers.gemini"),
    ("* @module      Agent.BridgeClient", "* @module      CORE:protocol Agent.BridgeClient"),
    ("* @module      Agent.Endpoints", "* @module      CORE:endpoints Agent.Endpoints"),
    ("* @module      Agent.Brain", "* @module      COMP:collab ai Agent.Brain"),
]

missing = []
for old, new in RELABELS:
    n = text.count(old)
    if n != 1:
        missing.append((n, old[:90]))
    else:
        text = text.replace(old, new, 1)

for old, new in MODULE_RELABELS:
    n = text.count(old)
    if n == 0:
        missing.append((n, old[:90]))
    else:
        text = text.replace(old, new)

# agent / ai identity one-liners
ID_RELABELS = [
    ("  /* sys:agent — 全能 agent。dock 完整自带(气泡拖动/停靠/缩放/多会话/群聊成员/大脑选择/语音/附件/朗读/做事步骤);",
     "  /* ════ CORE:identity 全能 agent。dock 完整自带(气泡拖动/停靠/缩放/多会话/群聊成员/大脑选择/语音/附件/朗读/做事步骤);"),
    ("  /* sys:bridge — 远程 agent 桥接: Foundation.Net + Agent.BridgeClient(colony-agent-v2 协议: 持久名单/在线圆点/chatId 关联/msgId 幂等/离线留言); 服务器/接入器随接入包分发(本仓 blocks/ 下只有 7 个块源, 无它们的副本)。",
     "  /* ════ CORE:identity 远程 agent 桥接: Foundation.Net + Agent.BridgeClient(colony-agent-v2 协议: 持久名单/在线圆点/chatId 关联/msgId 幂等/离线留言); 服务器/接入器随接入包分发(本仓 blocks/ 下只有 7 个块源, 无它们的副本)。"),
    ("  /* petri:code — 代码解读。两层解耦:",
     "  /* ════ CORE:identity 代码解读。两层解耦:"),
    ("  /* petri:plugin-manager v1 — 让全能 agent 能改浏览器插件(Colony Bridge)源码并自动重载: \"读→改→重载→验活→回滚\"闭环。",
     "  /* ════ CORE:identity 让全能 agent 能改浏览器插件(Colony Bridge)源码并自动重载: \"读→改→重载→验活→回滚\"闭环。"),
    ("  /* petri:porter — 次元口袋 / 数据进出口岸:",
     "  /* ════ CORE:identity 次元口袋 / 数据进出口岸:"),
    ("  /* petri:ui-shell v2 — 界面设计(默认界面 Petri), 全尺寸自适应:",
     "  /* ════ CORE:identity 界面设计(默认界面 Petri), 全尺寸自适应:"),
    ("  /* petri:workflow — 通用工作流工作室(引擎 + 即焚运行时 + 可视化编辑器)。",
     "  /* ════ CORE:identity 通用工作流工作室(引擎 + 即焚运行时 + 可视化编辑器)。"),
]

for old, new in ID_RELABELS:
    n = text.count(old)
    if n != 1:
        missing.append((n, "ID " + old[:80]))
    else:
        text = text.replace(old, new, 1)

# ai identity is a different shape
ai_id = "  /* AI 配置模块: Foundation.Net + Foundation.Settings(providers) + Agent.LLM + 协议适配器(openai兼容/anthropic/gemini/minimax/stepfun)。"
if text.count(ai_id) == 1:
    text = text.replace(ai_id, "  /* ════ CORE:identity AI 配置: Foundation.Net + Foundation.Settings(providers) + Agent.LLM + 协议适配器(openai兼容/anthropic/gemini/minimax/stepfun)。", 1)
else:
    missing.append((text.count(ai_id), "AI identity"))

# agent dock CSS — mark as COMP:ui (first ctx.css in agent)
css_mark = '  ctx.css("/* ───────────────────────── Agent dock ───────────────────────── */\\n.agent-dock {\\n  position: fixed;\\n  background: var(--bg-2);"'
if text.count(css_mark) == 1:
    text = text.replace(
        css_mark,
        '  /* ════ COMP:ui styles dock 皮肤（组件；可换皮/可被拿走）════ */\n' + css_mark,
        1,
    )
else:
    missing.append((text.count(css_mark), "agent css mark"))

# ai settings CSS
ai_css = '  ctx.css("/* 设置表单组件库(v3 真身) — ai 是全量源; bridge 自带其用到的 6 类同名副本(孤儿完整), ui-shell 搭车此份(它缺席时设置区本就不在) */\\n.settings-card { max-width: 680px; max-height: 86vh;"'
if text.count(ai_css) == 1:
    text = text.replace(
        ai_css,
        '  /* ════ COMP:shared form-css 设置表单组件库（ai 为源；bridge 可拿走同名副本）════ */\n' + ai_css,
        1,
    )
else:
    missing.append((text.count(ai_css), "ai css mark"))

if missing:
    print("UNIQ FAIL")
    for n, s in missing:
        print(f"  count={n}  {s}")
    raise SystemExit(1)

if text == orig:
    raise SystemExit("no changes")

path.write_text(text)
print("ok", "delta chars", len(text) - len(orig))
