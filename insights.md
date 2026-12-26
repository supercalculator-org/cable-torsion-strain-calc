# 0% to 1.536694%: One IEC 60794 Cable Twist Calculator, Four Parameter Sets, One Steep Threshold Ladder

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/iec-60794-gyta53-twist-strain-threshold-4-cases](https://www.supercalculator.top/insights/iec-60794-gyta53-twist-strain-threshold-4-cases)

## English

**Cable OD climbs from 14.806 mm to 50.324 mm and fiber strain multiplies 13.6× — yet the second rung is still flagged safe.**

> **Key takeaway**: Across four reproducible parameter sets, fiber strain reads 0%, 0.112633%, 0.850491% and 1.536694%. Only the last two trigger threshold index 2 (critical); the first two stay safe.

## A ladder cut by thresholds

Same calculator, same IEC 60794 test frame, same 180° twist angle and 10 twist cycles. Change only the cable outer diameter and the fiber radius ratio, and four parameter sets return fiber strain of **0% → 0.112633% → 0.850491% → 1.536694%**. That is not noise; it is a ladder sliced by threshold bands.

| Case | Cable OD (mm) | Fiber radius ratio | Twist mode | Fiber strain (%) | Status |
|---|---|---|---|---|---|
| safe | 14.806 | 0.10 | bidirectional | 0.000000 | safe |
| warning | 27.196 | 0.24 | unidirectional | 0.112633 | safe |
| critical | 40.825 | 0.39 | bidirectional | 0.850491 | critical |
| out-of-range BLOCK edge | 50.324 | 0.49 | unidirectional | 1.536694 | critical |

All four cases completed the full 6-step pipeline, so the spread comes from the inputs, not from an early exit.

## Contrast 1: the "critical" case is still safe

The second case already doubles the OD to 27.196 mm with a radius ratio of 0.24, and its label reads "warning". The engine, however, returns **safe** with triggered threshold index 0. At 0.112633% the model still considers the fiber inside the acceptable band — "warning" is a label we assigned, not a verdict.

## Contrast 2: crossing band 3 multiplies strain by 7.5×

From 0.112633% to 0.850491% the strain grows about **7.55×**, while the triggered threshold index jumps from 0 to 2 and the status flips from safe to critical. This is the steepest segment of the curve: OD 27.196 → 40.825 mm, radius ratio 0.24 → 0.39.

## Contrast 3: the most extreme case is only 1.8× the previous one

The fourth case (OD 50.324 mm, ratio 0.49) returns 1.536694%, just **1.81×** the third case — but **13.6×** the first. Note that its label says "out-of-range BLOCK edge" while the engine returns critical rather than a hard block. **Treat this case as an extreme-condition boundary reference**, useful for observing model behaviour under out-of-range input, not as an engineering acceptance value.

## Methodological caveat

The four sets are not a strict single-variable sweep: twist mode alternates between bidirectional and unidirectional, and OD and radius ratio move together. The multipliers above therefore describe the overall threshold-band response and **cannot be attributed to the fiber radius ratio alone**.

## Reproduce it yourself

Open the [IEC 60794 GYTA53 layer-stranded double-sheath direct-buried cable twist calculator](https://www.supercalculator.top/calc/e5-optical_fiber_passive-04-005--lt-3910) and enter the rows above one by one. For indoor wiring checks, pair it with the [BV 2.5mm² copper conductor conduit fill ratio](https://www.supercalculator.top/calc/lt-03-013--lt-1137).

## FAQ

### Why is the "warning" case still reported as safe?

Status is driven by the engine's triggered threshold index, not by the case label. That case returns 0.112633% fiber strain with triggered threshold index 0, which sits inside the first band, so the status is safe. "Warning" is simply the rung name chosen for this experiment.

### What do the 0.850491% and 1.536694% cases have in common?

Both trigger threshold index 2 and both return critical, and both complete all 6 calculation steps. The difference is magnitude: the latter is about 1.81× the former and about 13.6× the safe baseline.

### Can the out-of-range BLOCK edge case be used directly in design?

No. With a 50.324 mm OD and a 0.49 radius ratio it is a deliberately extreme stress input. It should be labelled an extreme-condition boundary reference, used only to observe how the model behaves beyond normal limits, never as a substitute for measured test data or standard limits.

### Do these four cases prove the fiber radius ratio is the only driver?

They do not. Twist mode alternates between bidirectional and unidirectional while OD and radius ratio change together, so the spread reflects a multi-variable response across threshold bands. Isolating a single driver would require a strict one-variable sweep.

---

## 简体中文

**光缆外径从 14.806 mm 加到 50.324 mm，光纤应变翻了 13.6 倍——而中间那一档，系统仍然判它「安全」。**

> **核心结论**：四组可复现参数下，光纤应变依次为 0%、0.112633%、0.850491%、1.536694%；只有后两组触发第 3 档阈值（critical），前两组均停留在 safe。

## 一条被阈值切开的阶梯

同一台计算器、同一套 IEC 60794 试验框架、同样的 180° 扭转角与 10 次扭转循环，只改动光缆外径与光纤半径比，四组参数跑出的光纤应变是 **0% → 0.112633% → 0.850491% → 1.536694%**。这不是随机抖动，而是一条被阈值分档切开的阶梯。

| 组别 | 光缆外径 (mm) | 光纤半径比 | 扭转模式 | 光纤应变 (%) | 判定 |
|---|---|---|---|---|---|
| safe 安全区 | 14.806 | 0.10 | 双向 | 0.000000 | safe |
| warning 临界区 | 27.196 | 0.24 | 单向 | 0.112633 | safe |
| critical 超限区 | 40.825 | 0.39 | 双向 | 0.850491 | critical |
| 越界 BLOCK 边界 | 50.324 | 0.49 | 单向 | 1.536694 | critical |

四组均完整走完 6 个计算步骤，说明差异来自输入本身，而非中途短路。

## 反差一：被判为「临界」的那一组，其实还是 safe

第二组的外径已经翻到 27.196 mm、光纤半径比 0.24，标签写着「warning 临界区」，但引擎给出的状态是 **safe**，触发阈值索引为 0。也就是说，在 0.112633% 这个量级上，系统认为光纤仍处在可接受区间——「临界」是人为贴的档位名，不是引擎的判决。

## 反差二：跨过第 3 档，应变跳了 7.5 倍

从 0.112633% 到 0.850491%，应变放大约 **7.55 倍**，同时触发阈值索引从 0 跳到 2，状态由 safe 变为 critical。这是整条曲线上最陡的一段：外径 27.196 → 40.825 mm，光纤半径比 0.24 → 0.39。

## 反差三：最极端的一组，只比上一组高 1.8 倍

第四组外径 50.324 mm、半径比 0.49，应变 1.536694%，相对第三组仅 **1.81 倍**，但相对第一组是 **13.6 倍**。注意：该组标签为「越界 BLOCK 边界」，引擎返回的却是 critical 而非阻断——**这一组应作为极端工况边界参考**，用于观察模型在超限输入下的行为，不宜直接当作工程验收值。

## 必须说明的方法学限制

四组参数并非严格的单变量扫描：扭转模式在「双向 / 单向」之间切换，外径与半径比同时变动。因此上述倍数差异**不能全部归因于光纤半径比**，只能作为阈值分档下的整体响应参考。

## 自己复现

打开 [IEC 60794 GYTA53 层绞式双护套直埋光缆扭转计算器](https://www.supercalculator.top/zh-cn/calc/e5-optical_fiber_passive-04-005--lt-3910)，按上表逐行填入即可复现；若你的场景是室内配线，可对照 [BV 2.5mm² 铜芯线穿管填充率](https://www.supercalculator.top/zh-cn/calc/lt-03-013--lt-1137) 一起做电气侧校核。

## 常见问题

### 为什么「warning 临界区」这一组的状态仍然是 safe？

因为状态由引擎的阈值索引决定，而不是由组别标签决定。该组光纤应变为 0.112633%，触发阈值索引为 0，落在第一档之内，所以返回 safe。「临界」只是本次实验为观察梯度而人为设定的档位名称。

### 0.850491% 和 1.536694% 这两组有什么共同点？

两组都触发了阈值索引 2，状态均为 critical，且都完整执行了 6 个计算步骤。区别在于应变绝对值：后者是前者的约 1.81 倍，是安全区基准的约 13.6 倍。

### 「越界 BLOCK 边界」这一组可以直接用于工程设计吗？

不建议。该组外径 50.324 mm、光纤半径比 0.49，属于明显偏向极值的压力测试输入，应标注为极端工况边界参考，仅用于观察模型在超限输入下的判定行为，不能替代实际试验数据或标准限值。

### 这四组差异能证明光纤半径比是唯一影响因素吗？

不能。四组之间扭转模式在双向与单向之间切换，光缆外径与光纤半径比同时变化，属于多变量联动。差异只能作为阈值分档下的整体响应参考，若要归因需做严格单变量扫描。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/iec-60794-gyta53-twist-strain-threshold-4-cases](https://www.supercalculator.top/insights/iec-60794-gyta53-twist-strain-threshold-4-cases)
