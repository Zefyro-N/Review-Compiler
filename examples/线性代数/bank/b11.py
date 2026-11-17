# -*- coding: utf-8 -*-
r"""安徽工业大学 2022-2023 学年第一学期 线性代数 B 期末考试 乙卷（A）。
题面据 q_2022-23-1A.txt 录入（公式被拆散处已还原），答案与步骤依 ans_2022-23-1A.txt 整理，
数值均用 python3(Fraction) 独立复算过。"""

QS = [
  # ---------------- 一、判断题 ----------------
  {"y": r"2022-23-1", "paper": r"乙A", "t": r"judge", "n": 1,
   "stem": r"奇数阶反对称矩阵的行列式的值一定等于零。",
   "opts": [], "ans": r"正确",
   "steps": r"设 $A$ 为 $n$ 阶反对称矩阵，即 $A^{\mathrm T}=-A$，且 $n$ 为奇数。<br>两边取行列式：$\lvert A^{\mathrm T}\rvert=\lvert A\rvert$；而 $\lvert-A\rvert=(-1)^{n}\lvert A\rvert=-\lvert A\rvert$（$n$ 为奇数，$(-1)^n=-1$）。<br>于是 $\lvert A\rvert=-\lvert A\rvert$，即 $2\lvert A\rvert=0$，故 $\lvert A\rvert=0$。<br>验证：$n=3$ 时 $A=\begin{pmatrix}0&1&2\\-1&0&3\\-2&-3&0\end{pmatrix}$，按定义算得 $\lvert A\rvert=0$ ✓。<br><b>要点</b>：数乘矩阵提行列式要带阶数 $\lvert kA\rvert=k^{n}\lvert A\rvert$；而偶数阶反对称矩阵不一定是零矩阵：$n$ 为偶数时 $(-1)^{n}=1$，该式恒成立、给不出 $\lvert A\rvert=0$，例如 $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ 反对称且 $\lvert A\rvert=1$。",
   "kp": [r"determinant-prop", r"determinant-calc"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"judge", "n": 2,
   "stem": r"设 $A,B$ 为 $n$ 阶方阵，若存在矩阵 $P,Q$ 使得 $A=PBQ$，则 $A$ 与 $B$ 等价。",
   "opts": [], "ans": r"错误",
   "steps": r"矩阵等价的定义是“存在<b>可逆</b>矩阵 $P,Q$ 使 $A=PBQ$”，等价于“$A$ 可经有限次初等变换化为 $B$”，其核心结论是 $r(A)=r(B)$。<br>本题只说“存在矩阵 $P,Q$”，没有要求可逆，条件太弱。反例：取 $B=E_2$，$A=P B Q=O$（令 $P=Q=O$），等式成立，但 $r(O)=0\ne2=r(E_2)$，二者不等价。<br><b>要点</b>：$P,Q$ 可逆（即初等矩阵之积）是“等价”不可缺少的条件；不可逆的乘法可以任意压低秩。",
   "kp": [r"elementary", r"rank-basic"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"judge", "n": 3,
   "stem": r"若一个 $n$ 阶行列式 $D$ 中为零的元素超过 $n^{2}-n$ 个，则 $D=0$。",
   "opts": [], "ans": r"正确",
   "steps": r"$n$ 阶行列式共 $n^{2}$ 个元素。零元素超过 $n^{2}-n$ 个，即非零元素个数 $\lt n$。<br>若每一行都至少有一个非零元素，则非零元素至少有 $n$ 个，与“少于 $n$ 个”矛盾。<br>所以必存在一行元素全为零。行列式按这一行展开，每一项都含该行的元素，全部为 $0$，故 $D=0$。<br><b>要点</b>：这是“零元素计数”的抽屉原理用法；只需保证<b>某一行或某一列</b>全零即可，不要求整体稀疏到什么程度。",
   "kp": [r"determinant-calc", r"determinant-prop"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"judge", "n": 4,
   "stem": r"向量个数小于 $n$ 的 $n$ 维向量组一定线性无关。",
   "opts": [], "ans": r"错误",
   "steps": r"向量个数少只排除了“个数超过维数必相关”，并不能保证无关，关键在于向量之间有没有倍数、组合关系。<br>反例（$n=3$）：$\alpha_1=(1,0,0)^{\mathrm T}$，$\alpha_2=(2,0,0)^{\mathrm T}$，个数 $2\lt3$，但 $\alpha_2=2\alpha_1$，二者线性相关。<br><b>要点</b>：正确的结论是“$n$ 维空间中<b>任意</b> $n+1$ 个向量必线性相关”；个数少只是“可能无关”，要判无关仍须算秩或行列式。",
   "kp": [r"vector-dep"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"judge", "n": 5,
   "stem": r"如果 $n$ 阶方阵 $A$ 的 $n$ 个特征值全为 $0$，则 $A$ 一定为零矩阵。",
   "opts": [], "ans": r"错误",
   "steps": r"特征值全为 $0$ 只说明特征多项式是 $\lambda^{n}$，即 $A$ 是幂零矩阵，幂零不等于零矩阵。<br>反例：$A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$，$\lvert\lambda E-A\rvert=\lambda^{2}$，两个特征值都是 $0$，但 $A\ne O$（且 $A^{2}=O$）。<br><b>要点</b>：$A$ 可对角化时“特征值全为 $0$ $\Rightarrow$ $A=O$”才成立；一般矩阵只能推出 $A$ 不可逆、$A^{n}=O$。",
   "kp": [r"eigenvalue", r"eigen-prop"]},

  # ---------------- 二、单项选择题 ----------------
  {"y": r"2022-23-1", "paper": r"乙A", "t": r"choice", "n": 6,
   "stem": r"设 $A$ 为 $n$ 阶方阵，且 $A^{2}=E$（$E$ 为单位矩阵），则（　）。",
   "opts": [r"$A$ 的行列式为 $1$", r"$A$ 的特征值都是 $1$", r"$A$ 的秩为 $n$", r"$A$ 一定是对称矩阵"],
   "ans": r"C",
   "steps": r"由 $A^{2}=E$ 取行列式：$\lvert A\rvert^{2}=1$，故 $\lvert A\rvert=\pm1\ne0$，即 $A$ 可逆。<br>$n$ 阶方阵可逆 $\iff r(A)=n$，故 C 一定成立。<br>逐项否定：A 错，$\lvert A\rvert$ 可能是 $-1$（如 $A=-E$）；B 错，$A=-E$ 的特征值全是 $-1$，又如 $A=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ 特征值为 $\pm1$；D 错，$A=\begin{pmatrix}1&1\\0&-1\end{pmatrix}$ 满足 $A^{2}=E$ 但不对称。<br><b>要点</b>：$A^{2}=E$ 只保证 $A$ 可逆、特征值只取 $\pm1$，推不出正定、对称等更强的结论。",
   "kp": [r"eigen-prop", r"rank-basic"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"choice", "n": 7,
   "stem": r"设 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$ 线性无关，则下列向量组线性无关的是（　）。",
   "opts": [r"$\alpha_1-\alpha_2,\ \alpha_2-\alpha_3,\ \alpha_3-\alpha_4,\ \alpha_4-\alpha_1$",
            r"$\alpha_1+\alpha_2,\ \alpha_2+\alpha_3,\ \alpha_3+\alpha_1$",
            r"$\alpha_1-\alpha_2+\alpha_3,\ \alpha_2-\alpha_3,\ \alpha_3-\alpha_4,\ \alpha_1+\alpha_3-\alpha_4$",
            r"$\alpha_1+\alpha_2,\ \alpha_2+\alpha_3,\ \alpha_3+\alpha_4,\ \alpha_4+\alpha_1$"],
   "ans": r"B",
   "steps": r"设新向量组为 $(\beta_1,\cdots,\beta_s)=(\alpha_1,\cdots,\alpha_4)C$。因 $\alpha$ 组无关，$\beta$ 组无关 $\iff$ 系数矩阵 $C$ 的列（$s=4$ 时即 $\lvert C\rvert$）线性无关、行列式非零。<br>A：四式相加 $=0$，相关（系数 $(1,1,1,1)$）。<br>B：$C=\begin{pmatrix}1&0&1\\1&1&0\\0&1&1\end{pmatrix}$，$\lvert C\rvert=1(1-0)-0+1(1-0)=2\ne0$，无关 ✓。<br>C：$\beta_1+\beta_2+\beta_3-\beta_4=0$（展开为 $\alpha_1-\alpha_2+\alpha_3+\alpha_2-\alpha_3+\alpha_3-\alpha_4-\alpha_1-\alpha_3+\alpha_4=0$），相关。<br>D：$\beta_1-\beta_2+\beta_3-\beta_4=0$，相关。<br><b>要点</b>：判“组合系数行列式”是否为零，比直接解方程快得多；三个向量时就是 $3\times3$ 行列式。",
   "kp": [r"vector-dep", r"vector-max"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"choice", "n": 8,
   "stem": r"设 $\alpha_1,\alpha_2$ 是齐次线性方程组 $Ax=0$ 的两个解向量，$\beta_1,\beta_2$ 是非齐次线性方程组 $Ax=b$ 的两个解向量，则（　）。",
   "opts": [r"$\beta_1-\beta_2$ 是 $Ax=0$ 的解", r"$\alpha_1+\alpha_2$ 是 $Ax=b$ 的解",
            r"$\alpha_1+\beta_1$ 是 $Ax=0$ 的解", r"$\alpha_1-\beta_1$ 是 $Ax=b$ 的解"],
   "ans": r"A",
   "steps": r"逐个代入 $A(\cdot)$ 检验：<br>A：$A(\beta_1-\beta_2)=A\beta_1-A\beta_2=b-b=0$，是齐次方程组的解 ✓。<br>B：$A(\alpha_1+\alpha_2)=0+0=0\ne b$（$b\ne0$）✗。<br>C：$A(\alpha_1+\beta_1)=0+b=b\ne0$ ✗。<br>D：$A(\alpha_1-\beta_1)=0-b=-b\ne b$ ✗。<br><b>要点</b>：解的“结构”口诀——齐次解 $\pm$ 齐次解 $=$ 齐次解；非齐次解 $-$ 非齐次解 $=$ 齐次解；齐次解 $+$ 非齐次解 $=$ 非齐次解；非齐次解之和一般不是解。",
   "kp": [r"system-structure"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"choice", "n": 9,
   "stem": r"设 $A$ 为 $n$ 阶方阵，则 $\lvert A\rvert=0$ 的必要条件是（　）。",
   "opts": [r"$A$ 有两行（列）元素对应成比例", r"$A$ 中必有一行为其余行的线性组合",
            r"$A$ 中有一行元素全为零", r"$A$ 的任一行为其余行的线性组合"],
   "ans": r"B",
   "steps": r"$\lvert A\rvert=0\iff A$ 的行（列）向量组线性相关 $\iff$ 至少有一行可由其余各行线性表示，这正是 B。<br>A、C 都只是充分条件。反例 $A=\begin{pmatrix}1&1&1\\1&2&3\\2&3&4\end{pmatrix}$：$\lvert A\rvert=1(8-9)-1(4-6)+1(3-4)=-1+2-1=0$，但它既无全零行，也无成比例的两行，故 A、C 不必要。<br>D 要求太强。反例 $A=\begin{pmatrix}1&0&0\\0&1&0\\0&0&0\end{pmatrix}$：$\lvert A\rvert=0$，第 $3$ 行是零向量（可由前两行表示），但第 $1$ 行 $(1,0,0)$ 无法由第 $2,3$ 行线性表示。<br><b>要点</b>：相关只保证“<b>存在</b>一个向量可由其余表示”，不能断言“每一个”。",
   "kp": [r"determinant-prop", r"rank-basic"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"choice", "n": 10,
   "stem": r"设 $A,B$ 都是 $n$ 阶方阵，且 $AB=O$，则下列情况绝对不可能出现的是（　）。",
   "opts": [r"$\lvert A\rvert=0,\ \lvert B\rvert=0$", r"$\lvert A\rvert=0,\ \lvert B\rvert\ne0$",
            r"$A$ 和 $B$ 的秩都等于 $n$", r"$A$ 的伴随矩阵 $A^{*}$ 可逆"],
   "ans": r"C",
   "steps": r"由 $AB=O$ 得 $r(A)+r(B)\le n$。若 $r(A)=r(B)=n$，则 $r(A)+r(B)=2n\gt n$，矛盾，故 C 绝不可能。<br>其余都可实现：A 取 $A=\begin{pmatrix}1&0\\0&0\end{pmatrix},B=\begin{pmatrix}0&0\\0&1\end{pmatrix}$；B 取 $A=O$、$B=E$（$A$ 不可逆、$B$ 可逆，$AB=O$）；D 取 $A=E$、$B=O$，此时 $A^{*}=E$ 可逆且 $AB=O$ ✓。<br><b>要点</b>：$AB=O$ 的常用推论是 $r(A)+r(B)\le n$；$\lvert B\rvert\ne0$ 时 $B$ 可逆，左乘 $B^{-1}$ 得 $A=O$。",
   "kp": [r"rank-ineq", r"adjugate"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"choice", "n": 11,
   "stem": r"设 $3$ 阶方阵 $A$ 有特征值 $1,-1,2$，则下列矩阵中可逆矩阵是（　）（$E$ 为单位矩阵）。",
   "opts": [r"$E-A$", r"$E+A$", r"$2E-A$", r"$2E+A$"],
   "ans": r"D",
   "steps": r"若 $\lambda$ 是 $A$ 的特征值，则 $f(A)$ 的特征值是 $f(\lambda)$，且 $\lvert f(A)\rvert=\prod f(\lambda)$。行列式非零即可逆。<br>A：$E-A$ 的特征值 $1-1,\ 1-(-1),\ 1-2$ 即 $0,2,-1$，有零 $\Rightarrow$ 不可逆。<br>B：$E+A$ 的特征值 $2,0,3$，有零 $\Rightarrow$ 不可逆。<br>C：$2E-A$ 的特征值 $1,3,0$，有零 $\Rightarrow$ 不可逆。<br>D：$2E+A$ 的特征值 $3,1,4$，乘积 $12\ne0$ $\Rightarrow$ 可逆 ✓。<br><b>要点</b>：$kE-A$ 不可逆 $\iff k$ 是 $A$ 的特征值；本题 $1,-1,2$ 分别被 A、B、C 撞上，故选 D。",
   "kp": [r"eigenvalue", r"eigen-prop"]},

  # ---------------- 三、填空题 ----------------
  {"y": r"2022-23-1", "paper": r"乙A", "t": r"fill", "n": 12,
   "stem": r"若 $3$ 阶行列式 $D$ 的第二行元素分别为 $1,2,3$，第三行元素的余子式分别为 $6,x,8$，则 $x=$ ______。",
   "opts": [], "ans": r"$15$",
   "steps": r"记第三行元素的余子式为 $M_{31}=6,\ M_{32}=x,\ M_{33}=8$，则代数余子式 $A_{3j}=(-1)^{3+j}M_{3j}$，即 $A_{31}=-6,\ A_{32}=x,\ A_{33}=-8$。<br>关键恒等式：把第 $3$ 行换成第 $2$ 行的元素后，行列式有两行相同，值为 $0$。按第 $3$ 行展开该行列式得<br>$1\cdot A_{31}+2\cdot A_{32}+3\cdot A_{33}=0$，即 $1\cdot(-6)+2x+3\cdot(-8)=0$。<br>解得 $2x=6+24=30$，故 $x=15$。<br>本题不必知道 $D$ 的其余元素：只要第二行为 $1,2,3$，上述恒等式就把 $x$ 唯一确定（可见满足条件的 $D$ 不唯一，但 $x$ 唯一）。<br>验算：把 $x=15$ 代回，$-6+30-24=0$ ✓。<br><b>要点</b>：这是“异乘变零”定理 $a_{i1}A_{j1}+a_{i2}A_{j2}+a_{i3}A_{j3}=0\ (i\ne j)$ 的逆向使用；注意余子式与代数余子式差符号。",
   "kp": [r"cofactor-sum", r"determinant-prop"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"fill", "n": 13,
   "stem": r"设 $A=\begin{pmatrix}0&0&2\\1&3&0\\2&4&0\end{pmatrix}$，则 $A^{-1}=$ ______。",
   "opts": [], "ans": r"$A^{-1}=\begin{pmatrix}0&-2&\frac32\\[2pt]0&1&-\frac12\\[2pt]\frac12&0&0\end{pmatrix}$",
   "steps": r"<b>第 1 步（算行列式）</b>：按第 $1$ 行展开（前两个元素为 $0$）：$\lvert A\rvert=2\cdot(-1)^{1+3}\begin{vmatrix}1&3\\2&4\end{vmatrix}=2(4-6)=-4\ne0$，可逆。<br><b>第 2 步（算各代数余子式）</b>：$A_{11}=0,\ A_{12}=-(1\cdot0-0\cdot2)=0,\ A_{13}=1\cdot4-3\cdot2=-2$；<br>$A_{21}=-(0\cdot0-2\cdot4)=8,\ A_{22}=0\cdot0-2\cdot2=-4,\ A_{23}=-(0\cdot4-0\cdot2)=0$；<br>$A_{31}=0\cdot0-2\cdot3=-6,\ A_{32}=-(0\cdot0-2\cdot1)=2,\ A_{33}=0\cdot3-0\cdot1=0$。<br><b>第 3 步（伴随矩阵转置）</b>：$A^{*}=(A_{ij})^{\mathrm T}=\begin{pmatrix}0&8&-6\\0&-4&2\\-2&0&0\end{pmatrix}$。<br><b>第 4 步（除以行列式）</b>：$A^{-1}=\frac{1}{-4}A^{*}=\begin{pmatrix}0&-2&\frac32\\0&1&-\frac12\\\frac12&0&0\end{pmatrix}$。<br><b>验算</b>：$A$ 第 1 行乘 $A^{-1}$ 第 1 列 $=0+0+2\cdot\frac12=1$；第 1 行乘第 2 列 $=0+0+0=0$ ✓。<br><b>要点</b>：$A^{-1}=\frac{1}{\lvert A\rvert}A^{*}$，$A^{*}$ 是“代数余子式矩阵的<b>转置</b>”，位置最容易错。",
   "kp": [r"inverse-matrix", r"adjugate"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"fill", "n": 14,
   "stem": r"设 $n$ 阶方阵 $A$ 的行列式 $\lvert A\rvert=\frac13$，则 $\left\lvert\left(\frac13A\right)^{-1}-15A^{*}\right\rvert=$ ______。",
   "opts": [], "ans": r"$3(-2)^{n}$",
   "steps": r"<b>第 1 步（化简第一项）</b>：数乘求逆要提阶数，$\left(\frac13A\right)^{-1}=3A^{-1}$。<br><b>第 2 步（用伴随矩阵公式）</b>：$A^{*}=\lvert A\rvert A^{-1}=\frac13A^{-1}$，故 $15A^{*}=15\cdot\frac13A^{-1}=5A^{-1}$。<br><b>第 3 步（合并）</b>：$3A^{-1}-5A^{-1}=-2A^{-1}$。<br><b>第 4 步（取行列式）</b>：$\lvert-2A^{-1}\rvert=(-2)^{n}\lvert A^{-1}\rvert=(-2)^{n}\cdot\frac{1}{\lvert A\rvert}=(-2)^{n}\cdot3$。<br>故所求为 $3(-2)^{n}$（$n=2$ 时为 $12$，$n=3$ 时为 $-24$，已用 python 复算）。<br><b>要点</b>：数乘提行列式必须带阶数 $n$：$\lvert kA\rvert=k^{n}\lvert A\rvert$；核心公式 $A^{*}=\lvert A\rvert A^{-1}$、$\lvert A^{-1}\rvert=\lvert A\rvert^{-1}$。",
   "kp": [r"adjugate", r"determinant-prop"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"fill", "n": 15,
   "stem": r"设 $\alpha$ 是三维列向量，$\alpha^{\mathrm T}$ 为 $\alpha$ 的转置，若 $\alpha\alpha^{\mathrm T}=\begin{pmatrix}1&-1&1\\-1&1&-1\\1&-1&1\end{pmatrix}$，则 $\alpha^{\mathrm T}\alpha=$ ______。",
   "opts": [], "ans": r"$3$",
   "steps": r"记 $\alpha=(a_1,a_2,a_3)^{\mathrm T}$，则 $\alpha\alpha^{\mathrm T}$ 的第 $(i,j)$ 元是 $a_ia_j$，而 $\alpha^{\mathrm T}\alpha=a_1^{2}+a_2^{2}+a_3^{2}$，正好是 $\alpha\alpha^{\mathrm T}$ 的<b>迹</b>（主对角线之和）。<br>由题给矩阵：$a_1^{2}=1,\ a_2^{2}=1,\ a_3^{2}=1$，即 $\alpha=(\pm1,\mp1,\pm1)^{\mathrm T}$（要求 $a_1a_2=-1,\ a_1a_3=1,\ a_2a_3=-1$，例如取 $\alpha=(1,-1,1)^{\mathrm T}$）。<br>故 $\alpha^{\mathrm T}\alpha=1+1+1=3$。<br><b>验算</b>：$(1,-1,1)\cdot(1,-1,1)^{\mathrm T}=3$ ✓，且 $(1,-1,1)^{\mathrm T}(1,-1,1)$ 的第 $2$ 行第 $2$ 列为 $(-1)(-1)=1$ ✓。<br><b>要点</b>：$\alpha\alpha^{\mathrm T}$ 是 $n$ 阶秩 $1$ 矩阵，$\operatorname{tr}(\alpha\alpha^{\mathrm T})=\alpha^{\mathrm T}\alpha=\lvert\alpha\rvert^{2}$，非零特征值恰为 $\alpha^{\mathrm T}\alpha$。",
   "kp": [r"matrix-op", r"eigen-prop"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"fill", "n": 16,
   "stem": r"设 $A=(A_1,A_2,A_3,A_4)$，$A_3=2A_1-A_2+A_4$，其中列向量 $A_1,A_2,A_4$ 线性无关，则齐次线性方程组 $Ax=0$ 的一个基础解系是 ______。",
   "opts": [], "ans": r"$\xi=(-2,1,1,-1)^{\mathrm T}$",
   "steps": r"<b>第 1 步（化为齐次关系式）</b>：由 $A_3=2A_1-A_2+A_4$ 移项得 $A_3-2A_1+A_2-A_4=0$，即 $-2A_1+A_2+A_3-A_4=0$。<br><b>第 2 步（写成矩阵形式）</b>：$A\begin{pmatrix}-2\\1\\1\\-1\end{pmatrix}=(-2)A_1+1\cdot A_2+1\cdot A_3+(-1)A_4=0$，故 $\xi=(-2,1,1,-1)^{\mathrm T}$ 是 $Ax=0$ 的解。<br><b>第 3 步（定基础解系所含个数）</b>：$A_1,A_2,A_4$ 线性无关 $\Rightarrow r(A)\ge3$；$A_3$ 可由这 $3$ 个向量表示 $\Rightarrow r(A)\le3$，故 $r(A)=3$。基础解系含 $4-3=1$ 个向量，于是 $\xi$ 本身就是基础解系。<br><b>验算</b>：$A\xi=-2A_1+A_2+A_3-A_4=-2A_1+A_2+(2A_1-A_2+A_4)-A_4=0$ ✓。<br><b>要点</b>：先由“列向量间的线性关系”写出解向量，再用秩确定基础解系所含向量个数；结果乘任意非零常数仍正确。",
   "kp": [r"system-structure", r"vector-dep"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"fill", "n": 17,
   "stem": r"设三阶矩阵 $A$ 有一个特征值为 $1$，且 $\lvert A\rvert=0$ 及 $A$ 的主对角线元素的和为 $0$，则 $\lvert A+2E\rvert=$ ______。",
   "opts": [], "ans": r"$6$",
   "steps": r"设三个特征值为 $\lambda_1=1,\ \lambda_2,\ \lambda_3$。<br>$\lvert A\rvert=\lambda_1\lambda_2\lambda_3=0\Rightarrow \lambda_2\lambda_3=0$，故 $\lambda_2,\lambda_3$ 中至少有一个为 $0$。<br>迹 $\operatorname{tr}A=\lambda_1+\lambda_2+\lambda_3=1+\lambda_2+\lambda_3=0\Rightarrow \lambda_2+\lambda_3=-1$。<br>于是 $\{\lambda_2,\lambda_3\}=\{0,-1\}$，三个特征值为 $1,0,-1$。<br>$A+2E$ 的特征值为 $1+2,\ 0+2,\ -1+2$ 即 $3,2,1$，故 $\lvert A+2E\rvert=3\times2\times1=6$。<br><b>要点</b>：$\lvert A\rvert=\prod\lambda_i$、$\operatorname{tr}A=\sum\lambda_i$ 这两个“特征值与不变量的桥”是解此类题的唯一钥匙。",
   "kp": [r"eigenvalue", r"eigen-prop"]},

  # ---------------- 四、计算与证明题 ----------------
  {"y": r"2022-23-1", "paper": r"乙A", "t": r"big", "n": 18,
   "stem": r"（8 分）若 $a_{ij}=\begin{cases}i-j,&\text{当 }i\ne j\text{ 时}\\ i+j,&\text{当 }i=j\text{ 时}\end{cases}$，计算 $4$ 阶行列式 $D_4=\lvert a_{ij}\rvert$。",
   "opts": [], "ans": r"$D_4=848$",
   "steps": r"<b>第 1 步（按定义写出元素）</b>：对角元 $a_{ii}=i+i=2i$（即 $2,4,6,8$），非对角元 $a_{ij}=i-j$，得<br>$D_4=\begin{vmatrix}2&-1&-2&-3\\1&4&-1&-2\\2&1&6&-1\\3&2&1&8\end{vmatrix}$。<br><b>第 2 步（换行造主元 1）</b>：$r_1\leftrightarrow r_2$，行列式变号：<br>$D_4=-\begin{vmatrix}1&4&-1&-2\\2&-1&-2&-3\\2&1&6&-1\\3&2&1&8\end{vmatrix}$。<br><b>第 3 步（消第 1 列）</b>：$r_2-2r_1,\ r_3-2r_1,\ r_4-3r_1$：<br>$D_4=-\begin{vmatrix}1&4&-1&-2\\0&-9&0&1\\0&-7&8&3\\0&-10&4&14\end{vmatrix}$。<br><b>第 4 步（按第 1 列展开）</b>：只剩左上角 $1$，符号 $(-1)^{1+1}=+1$：<br>$D_4=-\begin{vmatrix}-9&0&1\\-7&8&3\\-10&4&14\end{vmatrix}$。<br><b>第 5 步（算 3 阶）</b>：按第 2 列展开（两个非零元 $8$ 与 $4$）：<br>$\begin{vmatrix}-9&0&1\\-7&8&3\\-10&4&14\end{vmatrix}=8\cdot(-1)^{2+2}\begin{vmatrix}-9&1\\-10&14\end{vmatrix}+4\cdot(-1)^{3+2}\begin{vmatrix}-9&1\\-7&3\end{vmatrix}$<br>$=8(-126+10)-4(-27+7)=8(-116)-4(-20)=-928+80=-848$。<br>故 $D_4=-(-848)=848$。<br><b>验算</b>：用 python(Fraction) 按定义递归展开、以及“造上三角”两种方法都得 $848$ ✓（答案卷该行末亦写 $848$，其过程行的 $4$ 系笔误）。<br><b>要点</b>：先按分段定义把矩阵写对（本题对角元是 $2i$，不是 $i-j=0$）；4 阶一律“换行造 1 → 消列 → 降阶”。",
   "kp": [r"determinant-calc"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"big", "n": 19,
   "stem": r"（8 分）设 $b_1=\alpha_1+\alpha_2,\ b_2=\alpha_2+\alpha_3,\ b_3=\alpha_3+\alpha_4,\ b_4=\alpha_4+\alpha_1$，$\alpha_1,\alpha_2,\alpha_3,\alpha_4$ 为任意向量，证明向量组 $b_1,b_2,b_3,b_4$ 线性相关。",
   "opts": [], "ans": r"由 $b_1+b_3-b_2-b_4=0$（系数 $1,-1,1,-1$ 不全为零），故线性相关。",
   "steps": r"<b>思路</b>：要证相关，只需找<b>一组不全为零的数</b> $k_1,\cdots,k_4$ 使 $k_1b_1+k_2b_2+k_3b_3+k_4b_4=0$。观察四个式子首尾相接成环，取 $k=(1,-1,1,-1)$。<br><b>计算</b>：<br>$b_1-b_2+b_3-b_4=(\alpha_1+\alpha_2)-(\alpha_2+\alpha_3)+(\alpha_3+\alpha_4)-(\alpha_4+\alpha_1)$<br>$=\alpha_1+\alpha_2-\alpha_2-\alpha_3+\alpha_3+\alpha_4-\alpha_4-\alpha_1=0$。<br>（答案卷取的是 $b_1+b_3-b_2-b_4=0$，系数是同一组 $1,-1,1,-1$ 的另一种排列，本质相同。）<br><b>结论</b>：存在不全为零的系数 $(1,-1,1,-1)$ 使线性组合等于零向量，按定义即 $b_1,b_2,b_3,b_4$ 线性相关。<br><b>要点</b>：该结论与 $\alpha_i$ 的取值无关（$b$ 组恒相关）；证明抽象的线性相关，最稳妥的是<b>凑出一个等于零的非平凡组合</b>，不要试图去算 $\alpha$ 的坐标。",
   "kp": [r"vector-dep"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"big", "n": 20,
   "stem": r"（10 分）设 $\alpha_1=(1,3,2,0)^{\mathrm T},\ \alpha_2=(7,0,14,3)^{\mathrm T},\ \alpha_3=(2,-1,0,1)^{\mathrm T},\ \alpha_4=(5,1,6,2)^{\mathrm T},\ \alpha_5=(2,-1,4,1)^{\mathrm T}$，试求该向量组的一个极大无关组，并把其余的向量表示成极大无关组的线性组合。",
   "opts": [], "ans": r"$r=3$，极大无关组可取 $\alpha_1,\alpha_2,\alpha_3$，且 $\alpha_4=\frac23\alpha_1+\frac13\alpha_2+\alpha_3$，$\alpha_5=-\frac13\alpha_1+\frac13\alpha_2$",
   "steps": r"<b>第 1 步（按列摆矩阵）</b>：$A=(\alpha_1,\alpha_2,\alpha_3,\alpha_4,\alpha_5)=\begin{pmatrix}1&7&2&5&2\\3&0&-1&1&-1\\2&14&0&6&4\\0&3&1&2&1\end{pmatrix}$。<br><b>第 2 步（只做行变换）</b>：$r_2-3r_1,\ r_3-2r_1$：<br>$\to\begin{pmatrix}1&7&2&5&2\\0&-21&-7&-14&-7\\0&0&-4&-4&0\\0&3&1&2&1\end{pmatrix}$。<br><b>第 3 步（造阶梯）</b>：$r_2\leftrightarrow r_4$，再 $r_2\div3$ 得 $(0,1,\frac13,\frac23,\frac13)$；接着 $r_4+21r_2$ 化为全零行，$r_3\div(-4)$ 得 $(0,0,1,1,0)$：<br>$\to\begin{pmatrix}1&7&2&5&2\\0&1&\frac13&\frac23&\frac13\\0&0&1&1&0\\0&0&0&0&0\end{pmatrix}$。<br><b>第 4 步（化行最简形）</b>：$r_1-7r_2$ 得 $(1,0,-\frac13,\frac13,-\frac13)$，再 $r_1+\frac13r_3$、$r_2-\frac13r_3$：<br>$\to\begin{pmatrix}1&0&0&\frac23&-\frac13\\0&1&0&\frac13&\frac13\\0&0&1&1&0\\0&0&0&0&0\end{pmatrix}$。<br><b>第 5 步（读答案）</b>：非零行 $3$ 行，$r=3$；主元在第 $1,2,3$ 列，故 $\alpha_1,\alpha_2,\alpha_3$ 构成极大无关组。<br>最简形第 $4$ 列为 $(\frac23,\frac13,1,0)^{\mathrm T}$ $\Rightarrow$ $\alpha_4=\frac23\alpha_1+\frac13\alpha_2+\alpha_3$；第 $5$ 列为 $(-\frac13,\frac13,0,0)^{\mathrm T}$ $\Rightarrow$ $\alpha_5=-\frac13\alpha_1+\frac13\alpha_2$。<br><b>验算</b>（python 复算）：$\frac23\alpha_1+\frac13\alpha_2+\alpha_3=(5,1,6,2)^{\mathrm T}=\alpha_4$ ✓；$-\frac13\alpha_1+\frac13\alpha_2=(2,-1,4,1)^{\mathrm T}=\alpha_5$ ✓。<br><b>说明</b>：答案卷末行印成 $\alpha_4=-\frac43\alpha_1+\frac13\alpha_2+\frac13\alpha_3$，与其自身最简形块及代入检验均不符（印刷笔误），此处按复算结果给出。<br><b>要点</b>：向量必须<b>按列</b>摆；只能做行变换；极大无关组不唯一，但系数表示唯一。",
   "kp": [r"vector-max", r"vector-represent", r"rank-basic"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"big", "n": 21,
   "stem": r"（8 分）设矩阵 $A$ 和 $B$ 满足关系式 $AB=A+2B$，其中 $A=\begin{pmatrix}4&2&3\\1&1&0\\-1&2&3\end{pmatrix}$，求矩阵 $B$。",
   "opts": [], "ans": r"$B=\begin{pmatrix}3&-8&-6\\2&-9&-6\\-2&12&9\end{pmatrix}$",
   "steps": r"<b>第 1 步（解出 $B$ 的表达式）</b>：$AB=A+2B\Rightarrow AB-2B=A\Rightarrow (A-2E)B=A$。（注意 $B$ 在右因子处，不能写成 $B(A-2E)$。）<br><b>第 2 步（判断可逆）</b>：$A-2E=\begin{pmatrix}2&2&3\\1&-1&0\\-1&2&1\end{pmatrix}$，按第 1 行展开：$\lvert A-2E\rvert=2(-1-0)-2(1-0)+3(2-1)=-2-2+3=-1\ne0$，故 $A-2E$ 可逆，$B=(A-2E)^{-1}A$。<br><b>第 3 步（求逆，初等行变换）</b>：对 $(A-2E\mid A)=\left(\begin{array}{ccc|ccc}2&2&3&4&2&3\\1&-1&0&1&1&0\\-1&2&1&-1&2&3\end{array}\right)$ 作行变换：$r_1\leftrightarrow r_2$，$r_2-2r_1$，$r_3+r_1$，再 $r_2\leftrightarrow r_3$ 化出阶梯：<br>$\to\left(\begin{array}{ccc|ccc}1&-1&0&1&1&0\\0&1&1&0&3&3\\0&4&3&2&0&3\end{array}\right)\xrightarrow{r_1+r_2,\ r_3-4r_2}\left(\begin{array}{ccc|ccc}1&0&1&1&4&3\\0&1&1&0&3&3\\0&0&-1&2&-12&-9\end{array}\right)$，<br>再 $r_3\times(-1)$，$r_1-r_3$、$r_2-r_3$ 消去上方，得<br>$\left(\begin{array}{ccc|ccc}1&0&0&3&-8&-6\\0&1&0&2&-9&-6\\0&0&1&-2&12&9\end{array}\right)$。<br>右边即 $B=\begin{pmatrix}3&-8&-6\\2&-9&-6\\-2&12&9\end{pmatrix}$。<br><b>验算</b>（python 复算）：$AB$ 与 $A+2B$ 逐元相等 ✓。<br><b>要点</b>：含未知矩阵的矩阵方程，先“提取公因子”写成 $(A-2E)B=A$ 的形式，再判断系数矩阵可逆后左乘其逆；提取时注意左右顺序不可交换。",
   "kp": [r"inverse-matrix", r"matrix-op"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"big", "n": 22,
   "stem": r"（10 分）用基础解系表示下列方程组的通解：$\begin{cases}x_1-x_2+x_3+x_4=1\\2x_1+x_2+4x_3+5x_4=6\\x_1+2x_2+3x_3+4x_4=5\end{cases}$",
   "opts": [], "ans": r"$x=\begin{pmatrix}\frac73\\[2pt]\frac43\\[2pt]0\\[2pt]0\end{pmatrix}+k_1\begin{pmatrix}-\frac53\\[2pt]-\frac23\\[2pt]1\\[2pt]0\end{pmatrix}+k_2\begin{pmatrix}-2\\[2pt]-1\\[2pt]0\\[2pt]1\end{pmatrix}$（$k_1,k_2$ 任意）",
   "steps": r"<b>第 1 步（写增广矩阵）</b>：$(A,b)=\begin{pmatrix}1&-1&1&1&1\\2&1&4&5&6\\1&2&3&4&5\end{pmatrix}$。<br><b>第 2 步（行变换）</b>：$r_2-2r_1=(0,3,2,3\mid4)$，$r_3-r_1=(0,3,2,3\mid4)$，第 $2,3$ 行完全相同，$r_3-r_2$ 得全零行：<br>$\to\begin{pmatrix}1&-1&1&1&1\\0&3&2&3&4\\0&0&0&0&0\end{pmatrix}$。<br><b>第 3 步（化行最简形）</b>：$r_2\div3$，再 $r_1+r_2$：<br>$\to\begin{pmatrix}1&0&\frac53&2&\frac73\\0&1&\frac23&1&\frac43\\0&0&0&0&0\end{pmatrix}$。<br><b>第 4 步（判解）</b>：$r(A)=r(A,b)=2\lt4$，有无穷多解，自由未知量 $4-2=2$ 个，取 $x_3,x_4$。<br><b>第 5 步（写通解）</b>：同解方程组 $\begin{cases}x_1=\frac73-\frac53x_3-2x_4\\x_2=\frac43-\frac23x_3-x_4\end{cases}$。令 $x_3=x_4=0$ 得特解 $\eta_0=(\frac73,\frac43,0,0)^{\mathrm T}$；<br>导出组令 $(x_3,x_4)=(1,0)$ 得 $\eta_1=(-\frac53,-\frac23,1,0)^{\mathrm T}$，令 $(0,1)$ 得 $\eta_2=(-2,-1,0,1)^{\mathrm T}$。<br>故 $x=\eta_0+k_1\eta_1+k_2\eta_2$。<br><b>验算</b>（python 复算）：$\eta_0$ 代入三式分别得 $1,6,5$ ✓；$\eta_1,\eta_2$ 使左边恒为 $0$ ✓。<br><b>要点</b>：$r(A)=r(A,b)\lt n$ 时通解 $=$ 特解 $+$ 导出组通解；特解取自由元为 $0$ 最省事。",
   "kp": [r"system-solve", r"system-structure"]},

  {"y": r"2022-23-1", "paper": r"乙A", "t": r"big", "n": 23,
   "stem": r"（10 分）已知矩阵 $A=\begin{pmatrix}4&6&0\\-3&-5&0\\-3&-6&1\end{pmatrix}$，求 $A$ 的特征值和特征向量，并判断 $A$ 是否可对角化。若 $A$ 可对角化，求出可逆矩阵 $P$，使得 $P^{-1}AP$ 为对角阵。",
   "opts": [], "ans": r"$\lambda_1=\lambda_2=1$（特征向量 $k_1(-2,1,0)^{\mathrm T}+k_2(0,0,1)^{\mathrm T}$，$k_1,k_2$ 不全为 $0$），$\lambda_3=-2$（特征向量 $k(-1,1,1)^{\mathrm T}$，$k\ne0$）；$A$ 可对角化，取 $P=\begin{pmatrix}-2&0&-1\\1&0&1\\0&1&1\end{pmatrix}$，$P^{-1}AP=\mathrm{diag}(1,1,-2)$",
   "steps": r"<b>第 1 步（特征多项式）</b>：按第 $3$ 列展开（只有 $(1,3)$、$(3,3)$ 两处非零）：<br>$\lvert\lambda E-A\rvert=\begin{vmatrix}\lambda-4&-6&0\\3&\lambda+5&0\\3&6&\lambda-1\end{vmatrix}=(\lambda-1)\big[(\lambda-4)(\lambda+5)+18\big]=(\lambda-1)(\lambda^{2}+\lambda-2)=(\lambda-1)^{2}(\lambda+2)$。<br>故 $\lambda_1=\lambda_2=1$（二重），$\lambda_3=-2$。<br><b>第 2 步（$\lambda=1$ 的特征向量）</b>：$A-E=\begin{pmatrix}3&6&0\\-3&-6&0\\-3&-6&0\end{pmatrix}\to\begin{pmatrix}1&2&0\\0&0&0\\0&0&0\end{pmatrix}$，得 $x_1=-2x_2$，$x_3$ 自由。基础解系 $\xi_1=(-2,1,0)^{\mathrm T},\ \xi_2=(0,0,1)^{\mathrm T}$，特征向量 $k_1\xi_1+k_2\xi_2$（$k_1,k_2$ 不全为零）。<br><b>第 3 步（$\lambda=-2$ 的特征向量）</b>：$A+2E=\begin{pmatrix}6&6&0\\-3&-3&0\\-3&-6&3\end{pmatrix}\to\begin{pmatrix}1&1&0\\0&-1&1\\0&0&0\end{pmatrix}$，得 $x_1=-x_2,\ x_3=x_2$，基础解系 $\xi_3=(-1,1,1)^{\mathrm T}$。<br><b>第 4 步（判可对角化）</b>：二重特征值 $\lambda=1$ 对应 $n-r(A-E)=3-1=2$ 个线性无关特征向量（几何重数 $=$ 代数重数），加上 $\lambda=-2$ 的 $1$ 个，共 $3$ 个，故 $A$ 可对角化。<br><b>第 5 步（构造 $P$）</b>：令 $P=(\xi_1,\xi_2,\xi_3)=\begin{pmatrix}-2&0&-1\\1&0&1\\0&1&1\end{pmatrix}$，$\lvert P\rvert=1\ne0$，则 $P^{-1}AP=\mathrm{diag}(1,1,-2)$（python 复算 ✓）。<br><b>要点</b>：$P$ 的列序必须与对角阵特征值一一对应；可对角化 $\iff$ 每个重根的几何重数 $n-r(\lambda_iE-A)$ 等于其代数重数。",
   "kp": [r"eigenvalue", r"diagonalize", r"similar"]},
]
