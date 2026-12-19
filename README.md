# network-topology-draw

用 Python + matplotlib 画两张综合布线课程参考图：

- 图1：三层工作区网络拓扑图（楼层配线间 FD、交换机、配线架、信息点）
- 图2：工作区信息点布置示意图（办公室工位 / 会议室桌面点 / 语音点）

## 用法

```bash
pip install matplotlib
python draw_topo.py
```

> 运行前把脚本里的 `OUT` 改成你自己的输出目录。中文字体默认读 Noto Sans CJK，其他字体改 `fp` 即可。

## 内容

- `draw_topo.py` — 绘图脚本（FancyBboxPatch / Rectangle / Ellipse 手工排版）
