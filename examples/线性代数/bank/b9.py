# -*- coding: utf-8 -*-
"""2025-2026 学年第二学期 甲卷(A) —— 据《历年试题合集/答案（26-10-28）》录入。
答案与步骤依答案卷（含评分点）整理，数值均经脚本复核。"""

QS = [
  # ---------------- 一、判断题 ----------------
  {"y": "2025-26-2", "paper": "甲A", "t": "judge", "n": 1,
   "stem": r"设 $A,B$ 为 $n$ 阶可逆矩阵，则 $(A+B)^{-1}=A^{-1}+B^{-1}$。",
   "opts": [], "ans": r"错误",
   "steps": r"矩阵的逆不满足“分式相加”的规律，$(A+B)^{-1}\neq A^{-1}+B^{-1}$。<br>反例：$A=E,\ B=E$，则 $(A+B)^{-1}=\frac12E$，而 $A^{-1}+B^{-1}=2E$。<br><b>要点</b>：$(A+B)^{-1}$ 一般只能靠 $(A+B\mid E)$ 行变换求，没有“拆开”的公式。",
   "kp": ["inverse-matrix"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "judge", "n": 2,
   "stem": r"若向量组 $\alpha_1,\alpha_2,\cdots,\alpha_s$ 线性相关，则其中任意部分向量组也线性相关。",
   "opts": [], "ans": r"错误",
   "steps": r"相关性不能“往下传”：整体相关推不出部分相关。<br>反例：$\alpha_1=(1,0),\ \alpha_2=(0,1),\ \alpha_3=(1,1)$，三者相关（$\alpha_3=\alpha_1+\alpha_2$），但其中 $\alpha_1,\alpha_2$ 线性无关。<br><b>要点</b>：能传递的只有“整体无关 $\Rightarrow$ 部分无关”（逆否即“部分相关 $\Rightarrow$ 整体相关”）。",
   "kp": ["vector-dep"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "judge", "n": 3,
   "stem": r"齐次线性方程组 $A_{m\times n}x=0$，若 $m<n$，则必有非零解。",
   "opts": [], "ans": r"正确",
   "steps": r"$r(A)\le\min\{m,n\}=m<n$，即系数矩阵的秩小于未知量个数 $n$，故基础解系至少含 $n-r\ge1$ 个向量，方程组必有非零解。<br><b>要点</b>：齐次方程组“有非零解 $\iff r(A)<n$”；方程个数少于未知量个数时一定成立。",
   "kp": ["system-structure"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "judge", "n": 4,
   "stem": r"$n$ 阶矩阵 $A$ 与 $A^{\mathrm T}$ 有相同的特征值和特征向量。",
   "opts": [], "ans": r"错误",
   "steps": r"特征值相同是对的：$\lvert\lambda E-A^{\mathrm T}\rvert=\lvert(\lambda E-A)^{\mathrm T}\rvert=\lvert\lambda E-A\rvert$。<br>但特征向量一般不同。反例：$A=\begin{pmatrix}1&1\\0&2\end{pmatrix}$，$A^{\mathrm T}=\begin{pmatrix}1&0\\1&2\end{pmatrix}$；$\lambda=1$ 时 $A$ 的特征向量为 $(1,0)^{\mathrm T}$，$A^{\mathrm T}$ 的为 $(1,-1)^{\mathrm T}$。",
   "kp": ["eigen-prop"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "judge", "n": 5,
   "stem": r"若 $A$ 为 $m\times n$ 矩阵，$B$ 为 $n\times m$ 矩阵，$m>n$，则 $\lvert AB\rvert=0$。",
   "opts": [], "ans": r"正确",
   "steps": r"$AB$ 是 $m$ 阶方阵，而 $r(AB)\le r(A)\le n<m$，秩小于阶数，故 $\lvert AB\rvert=0$，命题成立。<br>也可由秩不等式直接看：$r(AB)\le\min\{r(A),r(B)\}\le n<m$，$m$ 阶方阵不满秩 ⇒ 行列式为 0。<br><b>要点</b>：$m>n$ 时 $AB$ 必然不可逆；但注意这只说明行列式为 0，<b>不能</b>推出 $AB=O$（反例 $A=\begin{pmatrix}1\\0\end{pmatrix},B=(1\ \ 0)$，$AB=\begin{pmatrix}1&0\\0&0\end{pmatrix}\ne O$）。",
   "kp": ["rank-ineq", "matrix-op"]},

  # ---------------- 二、单项选择题 ----------------
  {"y": "2025-26-2", "paper": "甲A", "t": "choice", "n": 6,
   "stem": r"行列式 $\begin{vmatrix}0&1&4\\x&-2&2\\-5&5&1\end{vmatrix}$ 中，元素 $x$ 的代数余子式是（　）。",
   "opts": [r"$\begin{vmatrix}5&1\\1&4\end{vmatrix}$",
            r"$-\begin{vmatrix}1&4\\5&1\end{vmatrix}$",
            r"$-\begin{vmatrix}5&1\\1&4\end{vmatrix}$",
            r"$\begin{vmatrix}1&4\\5&1\end{vmatrix}$"],
   "ans": r"B",
   "steps": r"$x$ 位于第 2 行第 1 列，故 $A_{21}=(-1)^{2+1}M_{21}=-M_{21}$。<br>划掉第 2 行、第 1 列，剩下第 1、3 行与第 2、3 列：$M_{21}=\begin{vmatrix}1&4\\5&1\end{vmatrix}$。<br>所以 $A_{21}=-\begin{vmatrix}1&4\\5&1\end{vmatrix}$，选 B。<br><b>要点</b>：先定位 $(i,j)$，再“划行划列”，最后乘 $(-1)^{i+j}$；$i+j=3$ 为奇数，必须带负号。",
   "kp": ["cofactor-sum"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "choice", "n": 7,
   "stem": r"设 $A,B$ 为同阶方阵，且满足 $(AB)^{2}=E$，则下列选项一定正确的是（　）。",
   "opts": [r"$AB=E$", r"$BA=E$", r"$A^{-1}=BAB$", r"$A^{-1}=B$"],
   "ans": r"C",
   "steps": r"由 $(AB)^{2}=E$ 得 $AB\cdot AB=E$，即 $AB$ 可逆且 $(AB)^{-1}=AB$，从而 $A,B$ 都可逆。<br>把 $ABAB=E$ 两边左乘 $A^{-1}$：$BAB=A^{-1}$，故 C 正确。<br>其余：A、B 需要额外条件（$AB=E$ 不能由 $(AB)^2=E$ 推出，例如 $AB=-E$ 时平方也是 $E$）；D 要求 $A^{-1}=B$，即 $AB=E$，同样不一定成立。",
   "kp": ["inverse-matrix", "matrix-op"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "choice", "n": 8,
   "stem": r"设 $A$ 为 $m\times n$ 矩阵，则其秩 $R(A)=r$ 的充分必要条件是（　）。",
   "opts": [r"$A$ 中有 $r$ 阶子式不等于零",
            r"$A$ 中所有 $r+1$ 阶子式全都等于零",
            r"$A$ 中非零子式的最高阶数小于 $r+1$",
            r"$A$ 中非零子式的最高阶数等于 $r$"],
   "ans": r"D",
   "steps": r"秩的定义就是“非零子式的最高阶数”。<br>A 只说“存在”一个非零 $r$ 阶子式，可能是 5 阶矩阵里只有 2 阶非零子式却硬说 $r=3$，不充分；B 只保证秩 $\le r$，也可能更小；C 与 B 等价，同样只给上界。<br>只有 D 同时给出“存在 $r$ 阶非零”和“更高阶全为零”，是充要条件。",
   "kp": ["rank-basic"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "choice", "n": 9,
   "stem": r"设 $A=\begin{pmatrix}1&k&k&k\\k&1&k&k\\k&k&1&k\\k&k&k&1\end{pmatrix}$，若 $A$ 的伴随矩阵 $A^{*}$ 的秩为 $1$，则 $k=(\quad)$。",
   "opts": [r"$-1$", r"$1$", r"$\dfrac13$", r"$-\dfrac13$"],
   "ans": r"D",
   "steps": r"这类“对角 1、其余 $k$”的矩阵，特征值为 $\lambda_1=1+3k$（一重）与 $\lambda_2=1-k$（三重）。<br>由 $r(A^{*})=1\iff r(A)=n-1=3$，即 $A$ 恰有一个零特征值：<br>① 若 $1+3k=0$，$k=-\frac13$，此时另外三个特征值为 $\frac43\ne0$，$r(A)=3$ ✓；<br>② 若 $1-k=0$，$k=1$，此时另有一个特征值 $4\ne0$，其余三个为 0，$r(A)=1\ne3$ ✗。<br>故 $k=-\frac13$。<br><b>要点</b>：$r(A)=n-1\Rightarrow r(A^{*})=1$，等价于“零是单根”。",
   "kp": ["adjugate", "eigenvalue"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "choice", "n": 10,
   "stem": r"$n$ 阶方阵 $A$ 相似于对角矩阵的充要条件是 $A$ 有 $n$ 个（　）。",
   "opts": [r"互不相同的特征值", r"互不相同的特征向量", r"线性无关的特征向量", r"两两正交的特征向量"],
   "ans": r"C",
   "steps": r"$A$ 可对角化 $\iff$ 存在可逆 $P$ 使 $P^{-1}AP=\Lambda$，而 $P$ 的列就是 $A$ 的 $n$ 个线性无关的特征向量，故 C 是充要条件。<br>A 只是充分条件（特征值互异一定可对角化，但可对角化不要求互异，如 $A=E$）；B 说法本身没意义（同一个特征向量乘倍数仍不同）；D 只有实对称矩阵才保证能取到正交特征向量，一般矩阵不必。",
   "kp": ["diagonalize"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "choice", "n": 11,
   "stem": r"设 $\alpha_1,\alpha_2$ 是齐次线性方程组 $Ax=0$ 的两个解向量，$\beta_1,\beta_2$ 是非齐次线性方程组 $Ax=b$ 的两个解向量，则（　）。",
   "opts": [r"$\beta_1-\beta_2$ 是 $Ax=0$ 的解", r"$\alpha_1+\alpha_2$ 是 $Ax=b$ 的解",
            r"$\alpha_1+\beta_1$ 是 $Ax=0$ 的解", r"$\alpha_1-\beta_1$ 是 $Ax=b$ 的解"],
   "ans": r"A",
   "steps": r"逐项用 $A(\cdot)$ 验算：<br>A：$A(\beta_1-\beta_2)=b-b=0$ ✓ 是齐次的解；<br>B：$A(\alpha_1+\alpha_2)=0+0=0\ne b$ ✗；<br>C：$A(\alpha_1+\beta_1)=0+b=b\ne0$ ✗；<br>D：$A(\alpha_1-\beta_1)=0-b=-b\ne b$ ✗。<br><b>要点</b>：非齐次方程组的两个解之差是齐次的解；齐次的解加非齐次的解仍是非齐次的解。",
   "kp": ["system-structure"]},

  # ---------------- 三、填空题 ----------------
  {"y": "2025-26-2", "paper": "甲A", "t": "fill", "n": 12,
   "stem": r"若行列式 $D=\begin{vmatrix}1&1&1\\1&2&3\\1&4&9\end{vmatrix}$，则 $M_{21}+M_{22}+M_{23}=$ ______。",
   "opts": [], "ans": r"$16$",
   "steps": r"逐个数余子式（注意是 $M$，不是代数余子式，<b>不带</b>符号）：<br>$M_{21}=\begin{vmatrix}1&1\\4&9\end{vmatrix}=9-4=5$，$M_{22}=\begin{vmatrix}1&1\\1&9\end{vmatrix}=9-1=8$，$M_{23}=\begin{vmatrix}1&1\\1&4\end{vmatrix}=4-1=3$。<br>故和为 $5+8+3=16$。<br><b>另法</b>：$\sum_j(-1)^{2+j}M_{2j}=\lvert D\rvert$，本题各项符号为 $-1,+1,-1$，若题目换成“代数余子式之和”，则等于“把第 2 行换成 $(1,1,1)$”的行列式 $=0$。",
   "kp": ["cofactor-sum"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "fill", "n": 13,
   "stem": r"设 $A,B$ 为 $3$ 阶方阵，且 $\lvert A\rvert=2,\ \lvert B\rvert=-3$，则 $\left\lvert-(AB)^{\mathrm T}\right\rvert^{-1}=$ ______。",
   "opts": [], "ans": r"$\dfrac16$",
   "steps": r"$\lvert AB\rvert=\lvert A\rvert\lvert B\rvert=2\times(-3)=-6$，转置不改变行列式：$\lvert(AB)^{\mathrm T}\rvert=-6$。<br>数乘要带阶数：$\lvert-(AB)^{\mathrm T}\rvert=(-1)^{3}\times(-6)=6$。<br>故其倒数为 $\dfrac16$。<br><b>要点</b>：$\lvert kA\rvert=k^{n}\lvert A\rvert$，$n=3$ 时负号提出来为 $-1$。",
   "kp": ["determinant-prop"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "fill", "n": 14,
   "stem": r"设矩阵 $A=\begin{pmatrix}0&1&0&0\\0&0&1&0\\0&0&0&1\\0&0&0&0\end{pmatrix}$，则 $A^{3}$ 的秩为 ______。",
   "opts": [], "ans": r"$1$",
   "steps": r"这个矩阵的作用是“把元素往上挪一位”。直接乘：<br>$A^{2}=\begin{pmatrix}0&0&1&0\\0&0&0&1\\0&0&0&0\\0&0&0&0\end{pmatrix}$，$A^{3}=\begin{pmatrix}0&0&0&1\\0&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}$，$A^{4}=O$。<br>$A^{3}$ 只有一个非零元素，故 $r(A^{3})=1$。<br><b>要点</b>：这类“移位矩阵”满足 $A^{k}\ne O$ 但 $A^{n}=O$（幂零），每乘一次非零元就少一列。",
   "kp": ["rank-basic", "matrix-power"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "fill", "n": 15,
   "stem": r"若向量组 $A$ 可由向量组 $B$ 线性表示，则 $R(A)$ ______ $R(B)$。（填 $\le$、$=$ 或 $\ge$）",
   "opts": [], "ans": r"$\le$",
   "steps": r"$A$ 组每个向量都是 $B$ 组的线性组合，故 $A$ 组落在 $B$ 组张成的空间里，张成空间不会变大，秩不会增加：$R(A)\le R(B)$。<br>等号成立当且仅当两组等价。<br><b>要点</b>：秩是“信息量”，被表示的组信息量不会超过表示它的组。",
   "kp": ["rank-ineq", "vector-represent"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "fill", "n": 16,
   "stem": r"设 $3$ 阶矩阵 $A$ 的特征值为 $2,-2,1$，$B=A^{2}-A+E$，其中 $E$ 为 $3$ 阶单位矩阵，则行列式 $\lvert B\rvert=$ ______。",
   "opts": [], "ans": r"$21$",
   "steps": r"$B=f(A)$ 的特征值为 $f(\lambda)=\lambda^{2}-\lambda+1$：<br>$\lambda=2\Rightarrow 4-2+1=3$；$\lambda=-2\Rightarrow 4+2+1=7$；$\lambda=1\Rightarrow 1-1+1=1$。<br>$\lvert B\rvert$ 等于特征值之积：$3\times7\times1=21$。<br><b>要点</b>：$f(A)$ 与 $A$ 的特征向量相同，特征值逐个代入 $f$。",
   "kp": ["eigen-prop"]},

  # ---------------- 四、计算与证明题 ----------------
  {"y": "2025-26-2", "paper": "甲A", "t": "big", "n": 17,
   "stem": r"（8 分）计算行列式 $D=\begin{vmatrix}3&2&1&1\\2&3&5&9\\-1&2&5&-2\\1&0&-1&3\end{vmatrix}$。",
   "opts": [], "ans": r"$D=-18$",
   "steps": r"<b>第 1 步（换行造 1 作主元）</b>：把第 4 行与第 1 行对调（行列式变号），使左上角为 1：<br>$D=-\begin{vmatrix}1&0&-1&3\\2&3&5&9\\-1&2&5&-2\\3&2&1&1\end{vmatrix}$。<br><b>第 2 步（消第 1 列）</b>：$r_2-2r_1,\ r_3+r_1,\ r_4-3r_1$：<br>$D=-\begin{vmatrix}1&0&-1&3\\0&3&7&3\\0&2&4&1\\0&2&4&-8\end{vmatrix}$。<br><b>第 3 步（消第 2 列）</b>：$r_3-\frac23r_2$ 有分数，改用 $3r_3-2r_2$ 会改变值，故用 $r_4-r_3$ 先造零：<br>$D=-\begin{vmatrix}1&0&-1&3\\0&3&7&3\\0&2&4&1\\0&0&0&-9\end{vmatrix}$。<br><b>第 4 步（按第 4 行展开）</b>：只剩一个非零元 $-9$，位于 $(4,4)$，符号 $(-1)^{4+4}=+1$：<br>$D=-\Big[(-9)\cdot\begin{vmatrix}1&0&-1\\0&3&7\\0&2&4\end{vmatrix}\Big]=9\times(3\times4-7\times2)=9\times(-2)=-18$。<br><b>答案</b>：$D=-18$。<br><b>要点</b>：4 阶行列式的标准套路是“换行造 1 → 逐列消 0 → 化上三角或按行展开”；对调两行必须补负号。",
   "kp": ["determinant-calc"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "big", "n": 18,
   "stem": r"（8 分）设 $A=\begin{pmatrix}2&2&3\\1&-1&0\\-1&2&1\end{pmatrix}$，用初等变换法求 $A^{-1}$。",
   "opts": [], "ans": r"$A^{-1}=\begin{pmatrix}1&-4&-3\\1&-5&-3\\-1&6&4\end{pmatrix}$",
   "steps": r"构造 $(A\mid E)$ 并对<b>整行</b>作初等行变换，目标是把左边化成 $E$：<br>$\left(\begin{array}{ccc|ccc}2&2&3&1&0&0\\1&-1&0&0&1&0\\-1&2&1&0&0&1\end{array}\right)$<br><b>第 1 步</b>：$r_1\leftrightarrow r_2$，$r_2-2r_1$，$r_3+r_1$：<br>$\to\left(\begin{array}{ccc|ccc}1&-1&0&0&1&0\\0&4&3&1&-2&0\\0&1&1&0&1&1\end{array}\right)$<br><b>第 2 步</b>：$r_2\leftrightarrow r_3$，$r_2$ 保持为 $(0,1,1\mid0,1,1)$，$r_3-4r_2$：<br>$\to\left(\begin{array}{ccc|ccc}1&-1&0&0&1&0\\0&1&1&0&1&1\\0&0&-1&1&-6&-4\end{array}\right)$<br><b>第 3 步</b>：$r_3\times(-1)$，再把第 3 行消去上方：$r_2-r_3,\ r_1+r_2$：<br>$\to\left(\begin{array}{ccc|ccc}1&0&0&1&-4&-3\\0&1&0&1&-5&-3\\0&0&1&-1&6&4\end{array}\right)$<br>左边已是 $E$，右边即 $A^{-1}=\begin{pmatrix}1&-4&-3\\1&-5&-3\\-1&6&4\end{pmatrix}$。<br><b>验算</b>：$A$ 的第 1 行乘 $A^{-1}$ 的第 1 列 $=2\cdot1+2\cdot1+3\cdot(-1)=1$ ✓（其余同理）。<br><b>要点</b>：求逆只能做行变换；若左边出现全零行，说明 $\lvert A\rvert=0$，不可逆。",
   "kp": ["inverse-matrix", "elementary"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "big", "n": 19,
   "stem": r"（10 分）解线性方程组 $\begin{cases}x_1-2x_2+x_3+x_4=1\\ x_1-2x_2+x_3-x_4=-1\\ x_1-2x_2+x_3+5x_4=5\end{cases}$",
   "opts": [], "ans": r"$x=\begin{pmatrix}0\\0\\0\\1\end{pmatrix}+c_1\begin{pmatrix}2\\1\\0\\0\end{pmatrix}+c_2\begin{pmatrix}-1\\0\\1\\0\end{pmatrix},\ c_1,c_2\in\mathbb R$（无穷多解）",
   "steps": r"<b>第 1 步（写增广矩阵）</b>：$(A,b)=\begin{pmatrix}1&-2&1&1&1\\1&-2&1&-1&-1\\1&-2&1&5&5\end{pmatrix}$。<br><b>第 2 步（行变换）</b>：$r_2-r_1,\ r_3-r_1$：<br>$\to\begin{pmatrix}1&-2&1&1&1\\0&0&0&-2&-2\\0&0&0&4&4\end{pmatrix}\xrightarrow{r_3+2r_2}\begin{pmatrix}1&-2&1&1&1\\0&0&0&-2&-2\\0&0&0&0&0\end{pmatrix}$<br><b>第 3 步（化最简形）</b>：$r_2\div(-2)$ 后 $r_1-r_2$：<br>$\to\begin{pmatrix}1&-2&1&0&0\\0&0&0&1&1\\0&0&0&0&0\end{pmatrix}$<br><b>第 4 步（判解）</b>：$r(A)=r(A,b)=2<4$，故有<b>无穷多解</b>，自由未知量 $4-2=2$ 个（$x_2,x_3$）。<br><b>第 5 步（写通解）</b>：同解方程组为 $\begin{cases}x_1=2x_2-x_3\\x_4=1\end{cases}$，令 $x_2=c_1,\ x_3=c_2$：<br>$x=\begin{pmatrix}0\\0\\0\\1\end{pmatrix}+c_1\begin{pmatrix}2\\1\\0\\0\end{pmatrix}+c_2\begin{pmatrix}-1\\0\\1\\0\end{pmatrix}$。<br><b>要点</b>：主元列（1、4 列）对应基本未知量，其余为自由未知量；特解取自由元为 0。",
   "kp": ["system-solve", "system-structure"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "big", "n": 20,
   "stem": r"（12 分）给定向量组 $\alpha_1=(1,-1,2,4)^{\mathrm T},\ \alpha_2=(0,3,1,2)^{\mathrm T},\ \alpha_3=(3,0,7,14)^{\mathrm T},\ \alpha_4=(1,-2,2,0)^{\mathrm T},\ \alpha_5=(2,1,5,10)^{\mathrm T}$，求：(1) 向量组的秩；(2) 一个极大无关组，并将其余向量用它线性表示。",
   "opts": [], "ans": r"(1) 秩为 $3$；(2) 极大无关组 $\alpha_1,\alpha_2,\alpha_4$，且 $\alpha_3=3\alpha_1+\alpha_2$，$\alpha_5=2\alpha_1+\alpha_2$",
   "steps": r"<b>第 1 步（按列摆矩阵）</b>：$(\alpha_1,\alpha_2,\alpha_3,\alpha_4,\alpha_5)=\begin{pmatrix}1&0&3&1&2\\-1&3&0&-2&1\\2&1&7&2&5\\4&2&14&0&10\end{pmatrix}$。<br><b>第 2 步（只做行变换）</b>：$r_2+r_1,\ r_3-2r_1,\ r_4-4r_1$：<br>$\to\begin{pmatrix}1&0&3&1&2\\0&3&3&-1&3\\0&1&1&0&1\\0&2&2&-4&2\end{pmatrix}$<br>再 $r_2-3r_3,\ r_4-2r_3$，然后交换 $r_2\leftrightarrow r_3$：<br>$\to\begin{pmatrix}1&0&3&1&2\\0&1&1&0&1\\0&0&0&-1&0\\0&0&0&-4&0\end{pmatrix}\xrightarrow{r_4-4r_3,\ r_3\times(-1)}\begin{pmatrix}1&0&3&1&2\\0&1&1&0&1\\0&0&0&1&0\\0&0&0&0&0\end{pmatrix}$<br><b>第 3 步（化最简形）</b>：$r_1-r_3$：<br>$\to\begin{pmatrix}1&0&3&1&2\\0&1&1&0&1\\0&0&0&1&0\\0&0&0&0&0\end{pmatrix}\xrightarrow{r_1-r_3}\begin{pmatrix}1&0&3&0&2\\0&1&1&0&1\\0&0&0&1&0\\0&0&0&0&0\end{pmatrix}$<br><b>第 4 步（读答案）</b>：非零行 3 行，故 $R=3$；主元在第 1、2、4 列，故极大无关组为 $\alpha_1,\alpha_2,\alpha_4$。<br>最简形的第 3 列为 $(3,1,0,0)^{\mathrm T}$ ⇒ $\alpha_3=3\alpha_1+\alpha_2$；第 5 列为 $(2,1,0,0)^{\mathrm T}$ ⇒ $\alpha_5=2\alpha_1+\alpha_2$。<br><b>要点</b>：向量必须<b>按列</b>摆；只能做行变换（列变换会破坏“列向量之间的线性关系”）。",
   "kp": ["vector-max", "vector-represent", "rank-basic"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "big", "n": 21,
   "stem": r"（10 分）设 $A,B$ 为 $n$ 阶矩阵，满足 $3AB-B-3A=O$，证明：(1) $3A-E$ 可逆；(2) $AB=BA$。",
   "opts": [], "ans": r"(1) $(3A-E)^{-1}=B-E$；(2) 由 $(3A-E)(B-E)=E$ 且乘法可交换得 $AB=BA$",
   "steps": r"<b>(1)</b> 对已知等式做“配凑”，目标是出现 $3A-E$ 与 $B-E$：<br>$3AB-B-3A=O\ \Rightarrow\ 3AB-B-3A+E=E\ \Rightarrow\ (3A-E)(B-E)=E$。<br>（直接按多项式乘法展开验证：$(3A-E)(B-E)=3AB-3A-B+E=E$ ✓）<br>由 $XY=E$ 知 $X$ 可逆且 $X^{-1}=Y$，故 $3A-E$ 可逆，且 $(3A-E)^{-1}=B-E$。<br><b>(2)</b> 由 (1) 的 $(3A-E)(B-E)=E$，两边在右边再乘 $(3A-E)$：<br>$(3A-E)(B-E)(3A-E)=3A-E$，即 $(3A-E)\big[(B-E)(3A-E)\big]=(3A-E)$，左乘 $(3A-E)^{-1}$ 得 $(B-E)(3A-E)=E$。<br>于是 $(3A-E)(B-E)=(B-E)(3A-E)$，两边展开：$3AB-3A-B+E=3BA-B-3A+E$，消去相同项得 $3AB=3BA$，即 $AB=BA$。<br><b>要点</b>：$XY=E\Rightarrow YX=E$（同阶方阵），这一步是“可交换”的桥梁；证可逆一律用“凑成 $kE$”。",
   "kp": ["proof-invertible", "matrix-op"]},

  {"y": "2025-26-2", "paper": "甲A", "t": "big", "n": 22,
   "stem": r"（9 分）已知矩阵 $A=\begin{pmatrix}1&2&0\\2&1&0\\0&0&3\end{pmatrix}$，(1) 求 $A$ 的特征值和特征向量；(2) 求 $A^{100}$。",
   "opts": [], "ans": r"(1) $\lambda_1=\lambda_2=3$（特征向量 $k_1(1,1,0)^{\mathrm T}+k_2(0,0,1)^{\mathrm T}$），$\lambda_3=-1$（特征向量 $k(1,-1,0)^{\mathrm T}$，$k\ne0$）；(2) $A^{100}=\begin{pmatrix}\frac{3^{100}+1}{2}&\frac{3^{100}-1}{2}&0\\[2pt]\frac{3^{100}-1}{2}&\frac{3^{100}+1}{2}&0\\[2pt]0&0&3^{100}\end{pmatrix}$",
   "steps": r"<b>(1) 求特征值</b>：$\lvert\lambda E-A\rvert=\begin{vmatrix}\lambda-1&-2&0\\-2&\lambda-1&0\\0&0&\lambda-3\end{vmatrix}=(\lambda-3)\big[(\lambda-1)^{2}-4\big]=(\lambda-3)^{2}(\lambda+1)$，故 $\lambda_1=\lambda_2=3,\ \lambda_3=-1$。<br><b>求 $\lambda=3$ 的特征向量</b>：$A-3E=\begin{pmatrix}-2&2&0\\2&-2&0\\0&0&0\end{pmatrix}\to\begin{pmatrix}1&-1&0\\0&0&0\\0&0&0\end{pmatrix}$，得 $x_1=x_2$，基础解系 $\xi_1=(1,1,0)^{\mathrm T},\ \xi_2=(0,0,1)^{\mathrm T}$，特征向量为 $k_1\xi_1+k_2\xi_2$（$k_1,k_2$ 不全为 0）。<br><b>求 $\lambda=-1$ 的特征向量</b>：$A+E=\begin{pmatrix}2&2&0\\2&2&0\\0&0&4\end{pmatrix}\to\begin{pmatrix}1&1&0\\0&0&1\\0&0&0\end{pmatrix}$，得 $x_1=-x_2,\ x_3=0$，基础解系 $\xi_3=(1,-1,0)^{\mathrm T}$。<br><b>(2) 求 $A^{100}$</b>：取 $P=(\xi_1,\xi_2,\xi_3)=\begin{pmatrix}1&0&1\\1&0&-1\\0&1&0\end{pmatrix}$，则 $P^{-1}AP=\Lambda=\mathrm{diag}(3,3,-1)$，故<br>$A^{100}=P\Lambda^{100}P^{-1}=P\,\mathrm{diag}(3^{100},3^{100},1)\,P^{-1}$。<br>算得 $P^{-1}=\begin{pmatrix}\frac12&\frac12&0\\0&0&1\\\frac12&-\frac12&0\end{pmatrix}$，相乘得<br>$A^{100}=\begin{pmatrix}\frac{3^{100}+1}{2}&\frac{3^{100}-1}{2}&0\\\frac{3^{100}-1}{2}&\frac{3^{100}+1}{2}&0\\0&0&3^{100}\end{pmatrix}$。<br><b>验算</b>：令 $100$ 换成 $2$，得 $\begin{pmatrix}5&4&0\\4&5&0\\0&0&9\end{pmatrix}$，而 $A^{2}=\begin{pmatrix}5&4&0\\4&5&0\\0&0&9\end{pmatrix}$ ✓。<br><b>要点</b>：$A^{n}=P\Lambda^{n}P^{-1}$；$P$ 的列序与 $\Lambda$ 对角元必须一一对应；$(-1)^{100}=1$。",
   "kp": ["eigenvalue", "diagonalize", "matrix-power"]},
]
