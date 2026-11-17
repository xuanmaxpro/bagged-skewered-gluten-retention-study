# 袋装竹签面筋脱签机理与防脱结构设计研究

本仓库收录论文《袋装竹签面筋脱签机理与防脱结构设计研究》的公开发布版、LaTeX 源文件，以及用于构建和校验 PDF 的辅助脚本。

## 论文内容

论文从袋壁拖曳、薄膜摩擦、开口边缘阻力和竹签保持力之间的关系出发，研究袋装竹签面筋在取出过程中发生脱签的机理。主要设计思路是：

1. 采用沿产品轴向展开的全纵长剥离包装，先解除袋壁的周向夹持；
2. 在竹签靠近尖端的一侧设置无倒刺、圆滑过渡的环形挡肩；
3. 通过轻微孔径过盈和竹签表面状态提供辅助摩擦；
4. 用操作提示、起剥缺口和撕开线降低错误抽拉概率。

文中还给出了以包装构型、签体形状和孔径过盈量为核心因素的分阶段试验设计，以及完整脱签率、稳健安全比、相对滑移、破损等级和开包时间等评价指标。

## 文件说明

- `paper/main.tex`：可编辑的 LaTeX 源文件；
- `paper/袋装竹签面筋脱签机理与防脱结构设计研究.pdf`：已编译的论文；
- `scripts/build.ps1`：使用 Tectonic 构建论文；
- `scripts/verify_pdf.py`：检查 PDF 页数、章节、图表和引用状态；
- `requirements.txt`：PDF 校验脚本的 Python 依赖；
- `LICENSE`：论文及相关材料的使用条款。

## 构建

安装 Tectonic 后，在仓库根目录运行：

```powershell
.\scripts\build.ps1
```

如果 `tectonic` 不在 `PATH` 中，可以传入可执行文件路径：

```powershell
.\scripts\build.ps1 -Tectonic "C:\path\to\tectonic.exe"
```

构建结果会写入 `build/main.pdf`，并同步复制为 `paper/袋装竹签面筋脱签机理与防脱结构设计研究.pdf`。

## 校验

安装 Python 依赖后运行：

```powershell
python -m pip install -r requirements.txt
python scripts/verify_pdf.py
```

也可以指定其他 PDF：

```powershell
python scripts/verify_pdf.py "paper/袋装竹签面筋脱签机理与防脱结构设计研究.pdf"
```

## 研究边界

本论文目前是机理分析、结构方案和实验设计研究，不是已完成的实证研究。文中没有报告尚未获得的真实力值、批次数据或消费者试验结果。文中的 `R_r >= 1.5`、开包时间不超过 8 s 和 30 次连续验证等数值均为待验证的研究门槛，正式结论需要通过样件试验校准。

## 权利声明

Copyright © 2026 沈林轩。All Rights Reserved。

本仓库公开可见不等于授予论文复制、转载、改编、再分发或商业使用权。具体条款见 [LICENSE](LICENSE)。公开仓库仍可能受到 GitHub 平台服务条款所规定的展示、索引和 fork 等机制约束；如需公开分享，建议只分享仓库链接，不应将论文内容另行复制到不受控制的平台。
