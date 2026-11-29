# pairwise-inside-painting

## 领域

游戏、图形与多媒体

## 主题

内画的焦栈配准与曲面校正

## 说明

焦栈按尺度不变配准、畸变按深度分层校正、白平衡按拍摄序列标定。

初始状态下 `imaging/insidepaint.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
