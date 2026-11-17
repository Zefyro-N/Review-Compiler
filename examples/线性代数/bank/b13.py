# -*- coding: utf-8 -*-
"""安徽工业大学 2020-2021 学年第一学期《线性代数 B》期终考试（甲 A 卷）。
按题面 q_2020-21-1A.txt（第 1、2 页）与答案卷 ans_2020-21-1A.txt（含评分点）录入。
卷面结构：一、选择题 1—6（18 分）；二、填空题 7—14（24 分）；三、判断题 15—19（10 分）；
          四、解答题 20—25（48 分）。
录入说明：
1) 试卷为两栏扫描件，公式常被拆散：减号、上标、行列式竖线、下标普遍丢失。凡按答案卷
   反推的题面，均在 steps 末尾以“说明”注明；全题数值（行列式、逆矩阵、秩、基础解系、
   特征值特征向量、随机验证）均用 python3（fractions 精确计算）复算通过。
2) n 取卷面印刷题号（选择 1—6、填空 7—14、判断 15—19、解答 20—25）。
3) 答案卷抬头写“第一学期”，与题面“第二学期”不一致，y 按答案卷取 2020-21-1。
"""

QS = [
  # ======================= 一、选择题（每题 3 分，共 18 分） =======================
  {"y": "2020-21-1", "paper": "甲A", "t": "choice", "n": 1,
   "stem": r"在 $f(x)=\begin{vmatrix}2x&x&-1&1\\-1&-x&1&2\\3&2&-x&3\\0&0&0&1\end{vmatrix}$ 中 $x^{3}$ 项的系数是（　）。",
   "opts": [r"$0$", r"$-1$", r"$1$", r"$2$"],
   "ans": r"D",
   "steps": r"<b>第 1 步（挑最容易展开的行）</b>：第 4 行为 $(0,0,0,1)$，只有一个非零元 $a_{44}=1$，符号 $(-1)^{4+4}=+1$，故<br>$f(x)=1\cdot\begin{vmatrix}2x&x&-1\\-1&-x&1\\3&2&-x\end{vmatrix}$。<br><b>第 2 步（按第 1 行展开三阶行列式）</b>：<br>$2x\big[(-x)(-x)-1\cdot2\big]-x\big[(-1)(-x)-1\cdot3\big]+(-1)\big[(-1)\cdot2-(-x)\cdot3\big]$<br>$=2x(x^{2}-2)-x(x-3)-(-2+3x)$<br>$=2x^{3}-4x-x^{2}+3x+2-3x=2x^{3}-x^{2}-4x+2$。<br><b>第 3 步（读系数）</b>：$x^{3}$ 项的系数为 $2$，对应选项 D。<br><b>验算</b>：取 $x=1$，行列式为 $\begin{vmatrix}2&1&-1&1\\-1&-1&1&2\\3&2&-1&3\\0&0&0&1\end{vmatrix}$，按公式 $2-1-4+2=-1$，直接算也等于 $-1$ ✓。<br><b>要点</b>：含参数的行列式先按“非零元最少的行/列”降阶，再按参数幂次合并同类项；只有完全由 $x$ 组成的乘积（如主对角线 $2x\cdot(-x)\cdot(-x)$）才贡献 $x^{3}$，含常数元的项最多贡献 $x^{2}$。<br><b>说明</b>：卷面“$x^{3}$ 项”的上标 3 被扫描丢失，按答案 D（数值 2）与展开式还原。",
   "kp": ["determinant-calc", "cofactor-sum"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "choice", "n": 2,
   "stem": r"设 $A=\begin{pmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{pmatrix}$，$B=\begin{pmatrix}a_{21}&a_{22}&a_{23}\\a_{11}&a_{12}&a_{13}\\a_{31}+a_{11}&a_{32}+a_{12}&a_{33}+a_{13}\end{pmatrix}$，$P_1=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix}$，$P_2=\begin{pmatrix}1&0&0\\0&1&0\\1&0&1\end{pmatrix}$，则（　）。",
   "opts": [r"$P_1P_2A=B$", r"$P_2P_1A=B$", r"$P_1AP_2=B$", r"$AP_1P_2=B$"],
   "ans": r"A",
   "steps": r"<b>第 1 步（认清两个初等矩阵）</b>：左乘初等矩阵等于对 $A$ 作同样的<b>行</b>变换。<br>$P_1$ 是交换第 1、2 行的初等矩阵，记 $P_1=E(1,2)$；$P_2$ 的第 3 行是 $(1,0,1)$，即“第 3 行加上第 1 行”，记 $P_2=E(3+1)$。<br><b>第 2 步（按从右到左的顺序作用）</b>：$P_1P_2A$ 先作 $P_2$：<br>$\begin{pmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}+a_{11}&a_{32}+a_{12}&a_{33}+a_{13}\end{pmatrix}$，再作 $P_1$（交换 1、2 两行）得 $\begin{pmatrix}a_{21}&a_{22}&a_{23}\\a_{11}&a_{12}&a_{13}\\a_{31}+a_{11}&a_{32}+a_{12}&a_{33}+a_{13}\end{pmatrix}$，恰为 $B$ ✓，故 A 成立。<br><b>第 3 步（排除其余）</b>：B 项 $P_2P_1A$ 是先换行再 $r_3+r_1$，此时第 1 行已是 $A$ 的第 2 行，结果是 $a_{3j}+a_{2j}\ne a_{3j}+a_{1j}$ ✗。C、D 项把初等矩阵乘在右边，是<b>列</b>变换，只能改动列而无法把第 2 行搬到第 1 行 ✗。<br><b>验算</b>：取 $A=\begin{pmatrix}1&2&3\\4&5&6\\7&8&10\end{pmatrix}$，算得 $P_1P_2A=\begin{pmatrix}4&5&6\\1&2&3\\8&10&13\end{pmatrix}=B$ ✓，而 $P_2P_1A$ 的第 3 行为 $(11,13,16)$ ✗。<br><b>要点</b>：左乘管行、右乘管列；多个初等矩阵连乘时，作用次序是<b>从右往左</b>，$P_1P_2A$ 表示“先 $P_2$ 再 $P_1$”。",
   "kp": ["elementary", "matrix-op"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "choice", "n": 3,
   "stem": r"设 $n$ 维向量 $\alpha_1,\alpha_2,\cdots,\alpha_m\ (m\lt n)$ 线性无关，则 $n$ 维向量 $\beta_1,\beta_2,\cdots,\beta_m$ 线性无关的充要条件是（　）。",
   "opts": [r"向量组 $\{\alpha_1,\alpha_2,\cdots,\alpha_m\}$ 可由向量组 $\{\beta_1,\beta_2,\cdots,\beta_m\}$ 线性表示",
            r"向量组 $\{\beta_1,\beta_2,\cdots,\beta_m\}$ 可由向量组 $\{\alpha_1,\alpha_2,\cdots,\alpha_m\}$ 线性表示",
            r"向量组 $\{\alpha_1,\alpha_2,\cdots,\alpha_m\}$ 与向量组 $\{\beta_1,\beta_2,\cdots,\beta_m\}$ 等价",
            r"矩阵 $A=[\alpha_1\ \alpha_2\ \cdots\ \alpha_m]$ 和矩阵 $B=[\beta_1\ \beta_2\ \cdots\ \beta_m]$ 等价"],
   "ans": r"D",
   "steps": r"<b>第 1 步（翻译成秩）</b>：$A,B$ 都是 $n\times m$ 矩阵。由 $\alpha$ 组线性无关得 $r(A)=m$；而 $\beta$ 组线性无关 $\iff r(B)=m$。于是问题变成：哪个条件与 $r(B)=m$ 等价。<br><b>第 2 步（逐项判断）</b><br>D 项：同型矩阵等价 $\iff$ 秩相等，即 $r(B)=r(A)=m$，正好等价于 $\beta$ 组线性无关，是充要条件 ✓。<br>A 项：$\alpha$ 组可由 $\beta$ 组表示 $\Rightarrow r(A)\le r(B)$，即 $m\le r(B)\le m$，故 $r(B)=m$，只能“充分”；反过来 $\beta$ 组无关时 $\alpha$ 未必落在 $\beta$ 的张成空间里，不必要。<br>B 项：$\beta$ 组可由 $\alpha$ 组表示 $\Rightarrow r(B)\le r(A)=m$，只给上界，$\beta$ 组可能相关（如取 $\beta_1=\alpha_1,\ \beta_2=2\alpha_1$ 时 $r(B)=1\lt m$），不充分 ✗。<br>C 项：两组等价 $\Rightarrow$ 秩相等 $\Rightarrow r(B)=m$，同样只充分；等价还要求 $\alpha$ 组能被 $\beta$ 组表示，条件比需要的强，不必要。<br><b>要点</b>：“线性无关”$=$“以它们为列构成的矩阵满列秩”；同型矩阵等价只看秩，所以只有 D 是充要的。向量组的“表示”只给出秩的不等式，得不出等式。",
   "kp": ["vector-dep", "rank-ineq"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "choice", "n": 4,
   "stem": r"设 $A,B$ 为 $n$ 阶方阵，则下列结论成立的是（　）。",
   "opts": [r"$AB=BA\iff A^{-1}B^{-1}=B^{-1}A^{-1}$",
            r"$\lvert kAB\rvert=k\lvert A\rvert\lvert B\rvert$",
            r"$\lvert AB\rvert=0\iff\lvert A\rvert=0$ 或 $\lvert B\rvert=0$",
            r"$AB=O\iff A=O$ 或者 $B=O$"],
   "ans": r"C",
   "steps": r"<b>第 1 步（找恒成立的公式）</b>：C 项只需行列式的乘法公式与“数乘积为零”的性质：<br>$\lvert AB\rvert=\lvert A\rvert\cdot\lvert B\rvert$，而两个数之积为 0 当且仅当其中至少一个为 0，故 $\lvert AB\rvert=0\iff\lvert A\rvert=0$ 或 $\lvert B\rvert=0$，对任意 $n$ 阶方阵都成立 ✓。<br><b>第 2 步（排除 B）</b>：数乘要按阶数提出来，正确式子是 $\lvert kAB\rvert=k^{n}\lvert A\rvert\lvert B\rvert$。取 $n=2,\ k=2,\ A=B=E$：左边 $\lvert 2E\rvert=4$，右边 $2\cdot1\cdot1=2$，不相等 ✗。<br><b>第 3 步（排除 D）</b>：矩阵里有大量“零因子”。取 $A=\begin{pmatrix}1&0\\0&0\end{pmatrix}$，$B=\begin{pmatrix}0&0\\0&1\end{pmatrix}$，则 $AB=O$，但 $A\ne O$、$B\ne O$ ✗。<br><b>第 4 步（排除 A）</b>：A 项两边出现 $A^{-1},B^{-1}$，前提是 $A,B$ 都可逆，而题干只说“$n$ 阶方阵”，$A$ 或 $B$ 不可逆时该式无意义（例如 $A=O$），故不能作为恒成立的结论；即使补上可逆条件，它也只是把 $AB=BA$ 两边同时求逆得到的同一件事，属于“前提不成立”的陷阱 ✗。<br><b>要点</b>：$\lvert kA\rvert=k^{n}\lvert A\rvert$；$AB=O$ 推不出“有一个是零矩阵”；凡出现逆矩阵的选项先检查“是否已知可逆”。<br><b>说明</b>：A 项上下标在扫描件中残缺（只剩 $AB\ BA\ A\ B\ B\ A$），按其语气还原为含 $A^{-1},B^{-1}$ 的等价式；无论细节如何，它都因“需先假设可逆”而不能选。",
   "kp": ["determinant-prop", "matrix-op"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "choice", "n": 5,
   "stem": r"$m\times n$ 型齐次线性方程组 $AX=0$ 只有零解的充要条件是（　）。",
   "opts": [r"$A$ 的列向量线性无关", r"$A$ 的列向量线性相关", r"$A$ 的行向量线性无关", r"$A$ 的行向量线性相关"],
   "ans": r"A",
   "steps": r"<b>第 1 步（把“只有零解”翻译成秩）</b>：$AX=0$ 的解集是 $A$ 的零空间 $N(A)$，其维数 $=n-r(A)$（$n$ 为未知量个数）。只有零解 $\iff\dim N(A)=0\iff r(A)=n$。<br><b>第 2 步（把秩翻译成列向量）</b>：$A=(\alpha_1,\cdots,\alpha_n)$，$r(A)=n$ 就是 $n$ 个列向量线性无关 ✓，选 A。<br><b>第 3 步（排除其余）</b>：B 项列向量相关 $\iff r(A)\lt n\iff$ 有非零解，恰好与题意相反 ✗。C、D 说的是行向量：行秩 $=$ 列秩，但“行向量线性无关”给出的是 $r(A)=m$，只有当 $m=n$ 时才与 $r(A)=n$ 一致，一般 $m\ne n$ 时不成立 ✗（例如 $m\lt n$ 时行向量必相关却仍可能 $r(A)=m\lt n$，此时方程组必有非零解）。<br><b>要点</b>：齐次方程组只有零解 $\iff r(A)=n\iff$ 列满秩 $\iff$ <b>列</b>向量组线性无关；与“行向量无关”只在方阵时一致。另外 $m\lt n$ 时必有非零解。",
   "kp": ["system-structure", "rank-basic"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "choice", "n": 6,
   "stem": r"向量组 $\{\alpha_1,\alpha_2,\alpha_3\}$ 线性无关，$\beta_1=\alpha_1-\alpha_2$，$\beta_2=\alpha_2-\alpha_3$，$\beta_3=k\alpha_3-t\alpha_1$ 也线性无关，则（　）。",
   "opts": [r"$k=t$", r"$k=t=1$", r"$k\ne t$", r"$k=2t$"],
   "ans": r"C",
   "steps": r"<b>第 1 步（写成矩阵等式）</b>：把 $\beta$ 用 $\alpha$ 表示，得<br>$(\beta_1,\beta_2,\beta_3)=(\alpha_1,\alpha_2,\alpha_3)C$，其中<br>$C=\begin{pmatrix}1&0&-t\\-1&1&0\\0&-1&k\end{pmatrix}$（第 1 列是 $\beta_1=\alpha_1-\alpha_2$ 的系数，第 2 列 $\beta_2=\alpha_2-\alpha_3$，第 3 列 $\beta_3=k\alpha_3-t\alpha_1$）。<br><b>第 2 步（无关性由过渡矩阵决定）</b>：$\alpha$ 组无关，故 $\beta$ 组无关 $\iff C$ 可逆 $\iff\lvert C\rvert\ne0$。<br><b>第 3 步（算行列式）</b>：按第 1 行展开：<br>$\lvert C\rvert=1\cdot\begin{vmatrix}1&0\\-1&k\end{vmatrix}-0\cdot(\cdots)+(-t)\cdot\begin{vmatrix}-1&1\\0&-1\end{vmatrix}$<br>$=1\cdot k+(-t)\cdot\big[(-1)(-1)-1\cdot0\big]=k-t$。<br><b>第 4 步（下结论）</b>：$\lvert C\rvert=k-t\ne0\iff k\ne t$，选 C。<br><b>验算</b>：取 $k=t=1$，则 $\beta_1+\beta_2+\beta_3=(\alpha_1-\alpha_2)+(\alpha_2-\alpha_3)+(\alpha_3-\alpha_1)=0$，后者确实线性相关（$\lvert C\rvert=0$）✓；取 $k=2,t=1$，$\lvert C\rvert=1\ne0$，无关 ✓。<br><b>要点</b>：两组同个数向量之间的“过渡矩阵”可逆 $\iff$ 无关性可以互推；把 $k,t$ 放进一个行列式里算，比硬凑线性组合快得多。",
   "kp": ["vector-dep", "determinant-calc"]},

  # ======================= 二、填空题（每题 3 分，共 24 分） =======================
  {"y": "2020-21-1", "paper": "甲A", "t": "fill", "n": 7,
   "stem": r"四阶行列式 $D=\lvert a_{ij}\rvert$ 中第三列元素依次为 $-1,2,0,1$，它们的余子式依次为 $5,-3,-7,4$，则 $D=$ ______。",
   "opts": [],
   "ans": r"$-3$",
   "steps": r"<b>第 1 步（用按列展开定理）</b>：$D=\sum_{i=1}^{4}a_{i3}A_{i3}$，其中代数余子式 $A_{i3}=(-1)^{i+3}M_{i3}$。注意题给的是<b>余子式</b> $M$（不带符号），必须自己补 $(-1)^{i+3}$。<br><b>第 2 步（逐项配符号）</b>：第三列的符号依次是 $(-1)^{1+3}=+1$、$(-1)^{2+3}=-1$、$(-1)^{3+3}=+1$、$(-1)^{4+3}=-1$：<br>$i=1$：$a_{13}=-1,\ M_{13}=5\Rightarrow A_{13}=+5$，贡献 $(-1)\times5=-5$；<br>$i=2$：$a_{23}=2,\ M_{23}=-3\Rightarrow A_{23}=-(-3)=3$，贡献 $2\times3=6$；<br>$i=3$：$a_{33}=0$，无论符号如何贡献为 $0$；<br>$i=4$：$a_{43}=1,\ M_{43}=4\Rightarrow A_{43}=-4$，贡献 $1\times(-4)=-4$。<br><b>第 3 步（求和）</b>：$D=-5+6+0-4=-3$。<br><b>要点</b>：$(i,j)$ 位置的符号是 $(-1)^{i+j}$，第 3 列自上而下是 $+,-,+,-$；题目若给“余子式”却要算行列式，两个负号（元素本身与代数符号）都要照顾到，这是最常见的失分点。",
   "kp": ["cofactor-sum"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "fill", "n": 8,
   "stem": r"已知向量组 $\alpha_1=(1,a,-2)$，$\alpha_2=(b,6,-6)$ 线性相关，则 $a+b=$ ______。",
   "opts": [],
   "ans": r"$5$",
   "steps": r"<b>第 1 步（两个向量相关即成比例）</b>：$\alpha_1,\alpha_2$ 都非零，相关 $\iff$ 存在 $\lambda$ 使 $\alpha_1=\lambda\alpha_2$。<br><b>第 2 步（用能定比例的分量先定 $\lambda$）</b>：比较第 3 个分量：$-2=\lambda\cdot(-6)\Rightarrow\lambda=\dfrac13$。<br><b>第 3 步（回代求 $a,b$）</b>：第 1 个分量 $1=\lambda b\Rightarrow b=3$；第 2 个分量 $a=\lambda\cdot6=2$。<br>故 $a+b=2+3=5$。<br><b>验算</b>：$\alpha_1=(1,2,-2)$，$\alpha_2=(3,6,-6)=3\alpha_1$，确实成比例 ✓。<br><b>另法</b>：相关的等价说法是 $\begin{pmatrix}1&a&-2\\ b&6&-6\end{pmatrix}$ 的秩为 1，即全部二阶子式为 0：$\begin{vmatrix}a&-2\\6&-6\end{vmatrix}=0\Rightarrow-6a+12=0\Rightarrow a=2$；$\begin{vmatrix}1&-2\\b&-6\end{vmatrix}=0\Rightarrow-6+2b=0\Rightarrow b=3$，结论相同。<br><b>要点</b>：“$\alpha_2$ 的某个分量为 0”时不能用该分量定比例，要挑非零的那个；先定 $\lambda$ 再回代，比解三个方程快。",
   "kp": ["vector-dep"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "fill", "n": 9,
   "stem": r"设 $A=\begin{pmatrix}1&3&0&0\\2&4&0&0\\0&0&2&3\\0&0&3&4\end{pmatrix}$，则 $A^{-1}=$ ______。",
   "opts": [],
   "ans": r"$A^{-1}=\begin{pmatrix}-2&3/2&0&0\\1&-1/2&0&0\\0&0&-4&3\\0&0&3&-2\end{pmatrix}$",
   "steps": r"<b>第 1 步（识别分块对角结构）</b>：$A=\begin{pmatrix}B_1&O\\O&B_2\end{pmatrix}$，$B_1=\begin{pmatrix}1&3\\2&4\end{pmatrix}$，$B_2=\begin{pmatrix}2&3\\3&4\end{pmatrix}$。分块对角阵的逆仍是对角块分别求逆：$A^{-1}=\begin{pmatrix}B_1^{-1}&O\\O&B_2^{-1}\end{pmatrix}$。<br><b>第 2 步（用二阶求逆公式）</b>：$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$（主对角互换、副对角变号、除以行列式）。<br>$\lvert B_1\rvert=1\cdot4-3\cdot2=-2$，$B_1^{-1}=\dfrac{1}{-2}\begin{pmatrix}4&-3\\-2&1\end{pmatrix}=\begin{pmatrix}-2&3/2\\1&-1/2\end{pmatrix}$；<br>$\lvert B_2\rvert=2\cdot4-3\cdot3=-1$，$B_2^{-1}=\dfrac{1}{-1}\begin{pmatrix}4&-3\\-3&2\end{pmatrix}=\begin{pmatrix}-4&3\\3&-2\end{pmatrix}$。<br><b>第 3 步（合并）</b>：把两块放回原位、其余位置补 0，即得答案。<br><b>验算</b>：第 1 行乘第 1 列 $1\times(-2)+3\times1=1$ ✓，第 1 行乘第 2 列 $1\times\frac32+3\times(-\frac12)=0$ ✓；第 3 行乘第 3 列 $2\times(-4)+3\times3=1$ ✓，第 4 行乘第 3 列 $4\times3+3\times(-4)=0$ ✓。<br><b>要点</b>：块对角阵求逆“各块各自求逆”；分块三角阵求逆则要用 $B^{-1}$ 与 $C$ 的乘积 $-B^{-1}CD^{-1}$ 修正，切勿混淆。二阶求逆务必除以行列式。",
   "kp": ["inverse-matrix", "block-matrix"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "fill", "n": 10,
   "stem": r"设 5 阶方阵 $A$ 的行列式 $\lvert A\rvert=2$，则 $\left\lvert 2A^{*}-3A^{-1}\right\rvert=$ ______。",
   "opts": [],
   "ans": r"$\dfrac12$",
   "steps": r"<b>第 1 步（把伴随化成逆）</b>：$\lvert A\rvert=2\ne0$，故 $A$ 可逆。由恒等式 $AA^{*}=\lvert A\rvert E$ 得<br>$A^{*}=\lvert A\rvert A^{-1}=2A^{-1}$。<br><b>第 2 步（代入化简）</b>：$2A^{*}-3A^{-1}=2\cdot(2A^{-1})-3A^{-1}=4A^{-1}-3A^{-1}=A^{-1}$。<br><b>第 3 步（取行列式）</b>：$\lvert A^{-1}\rvert=\dfrac{1}{\lvert A\rvert}=\dfrac12$。<br><b>值得注意的是</b>：这题里 $A^{*}$ 与 $A^{-1}$ 是同类项，可以先合并再取行列式，绝不要试图先求 $\lvert 2A^{*}-3A^{-1}\rvert$ 的展开（行列式对加法没有分配律）。<br><b>验算</b>：取 $A=\mathrm{diag}(2,1,1,1,1)$（$n=5$，$\lvert A\rvert=2$），则 $A^{-1}=\mathrm{diag}(\frac12,1,1,1,1)$，$2A^{*}-3A^{-1}=A^{-1}$，其行列式 $=\frac12$ ✓。<br><b>要点</b>：高频桥梁 $A^{*}=\lvert A\rvert A^{-1}$（要求 $A$ 可逆）；收尾用 $\lvert A^{-1}\rvert=1/\lvert A\rvert$，本题 $n=5$ 只是干扰信息。",
   "kp": ["adjugate", "determinant-prop"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "fill", "n": 11,
   "stem": r"若 $4$ 阶方阵 $A$ 的 4 个列向量 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$ 满足条件 $4\alpha_1+\alpha_2-\alpha_3+2\alpha_4=0$，且 $r(A)=3$，则方程 $AX=0$ 的通解为 ______。",
   "opts": [],
   "ans": r"$X=k\begin{pmatrix}4\\1\\-1\\2\end{pmatrix}$，$k$ 为任意常数",
   "steps": r"<b>第 1 步（把线性关系写成矩阵形式）</b>：$A=(\alpha_1,\alpha_2,\alpha_3,\alpha_4)$，于是<br>$4\alpha_1+\alpha_2-\alpha_3+2\alpha_4=(\alpha_1,\alpha_2,\alpha_3,\alpha_4)\begin{pmatrix}4\\1\\-1\\2\end{pmatrix}=A\xi$，其中 $\xi=(4,1,-1,2)^{\mathrm T}$。题给该式等于 0，即 $\xi$ 是 $AX=0$ 的一个<b>非零</b>解。<br><b>第 2 步（用秩确定解空间维数）</b>：$A$ 是 4 阶方阵，$r(A)=3$，未知量个数 $n=4$，故基础解系含 $n-r(A)=1$ 个向量，$\dim N(A)=1$。<br><b>第 3 步（写出通解）</b>：既然 $N(A)$ 一维且非零向量 $\xi\in N(A)$，则 $N(A)=\mathrm{span}\{\xi\}$，$\xi$ 本身就是一个基础解系，通解为 $X=k(4,1,-1,2)^{\mathrm T}$，$k\in\mathbb R$。<br><b>要点</b>：题给的“某个线性组合等于零”等于把 $AX=0$ 的一个解直接写在纸上，只需再用 $r(A)=3$ 说明“解空间只有一维”，从而它就是基础解系。<br><b>说明</b>：卷面该关系式中 $\alpha_1$ 前的系数 4 与各减号均有残缺（残迹为 $4\ \alpha_2\ \alpha_3\ 2\alpha_4\ 0$），按答案卷给出的解向量 $(4,1,-1,2)^{\mathrm T}$ 反推还原。",
   "kp": ["system-structure", "system-solve"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "fill", "n": 12,
   "stem": r"设 $A=\begin{pmatrix}0&10&6\\1&-3&-3\\-2&10&8\end{pmatrix}$，$\alpha=\begin{pmatrix}2\\-1\\2\end{pmatrix}$ 是它的一个特征向量，则 $\alpha$ 对应的特征值 $\lambda=$ ______。",
   "opts": [],
   "ans": r"$1$",
   "steps": r"<b>第 1 步（用定义，不算特征多项式）</b>：特征向量满足 $A\alpha=\lambda\alpha$，所以只要算出 $A\alpha$，看它是 $\alpha$ 的几倍。<br><b>第 2 步（逐行相乘）</b>：<br>第 1 行：$0\cdot2+10\cdot(-1)+6\cdot2=-10+12=2$；<br>第 2 行：$1\cdot2+(-3)\cdot(-1)+(-3)\cdot2=2+3-6=-1$；<br>第 3 行：$(-2)\cdot2+10\cdot(-1)+8\cdot2=-4-10+16=2$。<br>所以 $A\alpha=\begin{pmatrix}2\\-1\\2\end{pmatrix}=1\cdot\alpha$。<br><b>第 3 步（读倍数）</b>：$\lambda=1$。<br><b>反查</b>：$\lvert\lambda E-A\rvert$ 在 $\lambda=1$ 处应为 0。$\lvert E-A\rvert=\begin{vmatrix}1&-10&-6\\-1&4&3\\2&-10&-7\end{vmatrix}$，展开得 $1\cdot(4\cdot(-7)-3\cdot(-10))-(-10)\cdot((-1)(-7)-3\cdot2)+(-6)\cdot((-1)(-10)-4\cdot2)=1\cdot2+10\cdot1+(-6)\cdot2=2+10-12=0$ ✓。<br><b>要点</b>：已知特征向量求特征值，一次矩阵乘向量即可，比重解三次方程快得多；反之已知特征值求特征向量才需要解 $(A-\lambda E)X=0$。<br><b>说明</b>：卷面矩阵与向量的负号大量丢失（残迹为 $0\ 10\ 6\,/\,1\ 3\ 3\,/\,2\ 10\ 8$ 与 $2\ 1\ 2$），按答案 $\lambda=1$ 反推为上述矩阵与 $\alpha=(2,-1,2)^{\mathrm T}$，三方验算全部吻合。",
   "kp": ["eigenvalue"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "fill", "n": 13,
   "stem": r"已知 $A^{2}=3A-E$，则 $(A-E)^{-1}=$ ______。",
   "opts": [],
   "ans": r"$A-2E$",
   "steps": r"<b>第 1 步（把已知式改写为“乘积等于 $E$”）</b>：由 $A^{2}=3A-E$ 得 $A^{2}-3A+E=O$，即 $A^{2}-3A=-E$。<br><b>第 2 步（凑因式）</b>：待求的是 $A-E$ 的逆，于是试着乘 $A-2E$（因为 $(x-1)(x-2)=x^{2}-3x+2$，而 $x^{2}-3x$ 正好是我们手里的 $-E$）：<br>$(A-E)(A-2E)=A^{2}-2A-A+2E=A^{2}-3A+2E$。<br>把 $A^{2}-3A=-E$ 代入：$(A-E)(A-2E)=-E+2E=E$。<br><b>第 3 步（下结论）</b>：两个同阶方阵相乘得 $E$，则二者互为逆，故 $A-E$ 可逆，且 $(A-E)^{-1}=A-2E$。<br><b>验算</b>：$(A-2E)(A-E)=A^{2}-3A+2E=E$ ✓，左右乘都得 $E$，说明结论正确。<br><b>要点</b>：给多项式关系求逆的标准动作——“把关系式配成 $(A-kE)\cdot(\ )\ =E$”，配的方法就是把这个多项式除以 $x-k$；本题 $x^{2}-3x+1=0$ 的两根不是整数，故用恒等式 $x^{2}-3x+2=1$ 而不是解方程。<br><b>说明</b>：卷面 $A^{2}$ 的上标 2 与 $(A-E)^{-1}$ 的上标 $-1$ 均被扫描丢失，按答案 $A-2E$ 还原。",
   "kp": ["inverse-matrix", "matrix-op"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "fill", "n": 14,
   "stem": r"方阵 $A,B$ 相似是方阵 $A,B$ 等价的 ______ 条件（填“充分”、“必要”或“充要”）。",
   "opts": [],
   "ans": r"充分",
   "steps": r"<b>第 1 步（相似 $\Rightarrow$ 等价）</b>：$A\sim B$ 指存在可逆矩阵 $P$ 使 $P^{-1}AP=B$。可逆矩阵是有限个初等矩阵之积，故 $B$ 可由 $A$ 经一系列初等变换（左乘、右乘初等矩阵）得到，即 $A\simeq B$。所以“相似”是“等价”的<b>充分</b>条件。<br><b>第 2 步（反之不成立）</b>：等价只要求同型且秩相等，比相似弱得多。反例：$A=\begin{pmatrix}1&0\\0&1\end{pmatrix}=E$，$B=\begin{pmatrix}1&1\\0&1\end{pmatrix}$，两者秩都是 2，故等价；但 $A$ 可对角化，$B$ 以 $\lambda=1$ 为二重根且 $B\ne E$，$(B-E)=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ 的秩为 1，特征子空间只有 1 维，$B$ 不可对角化，故 $A$ 与 $B$ 不相似。<br><b>第 3 步（结论）</b>：“相似”是“等价”的充分不必要条件，填<b>充分</b>。<br><b>要点</b>：关系强度从弱到强是 等价（同型同秩）$\subset$ 合同（同型同秩且对称阵惯性指数相同）$\subset$ 相似（同特征值）$\subset$ 正交相似（实对称）。判断方向时牢记“条件强的推条件弱的”。",
   "kp": ["similar"]},

  # ======================= 三、判断题（每题 2 分，共 10 分） =======================
  {"y": "2020-21-1", "paper": "甲A", "t": "judge", "n": 15,
   "stem": r"如果 $n$ 维向量组 $\{\alpha_1,\alpha_2,\cdots,\alpha_m\}$ 线性相关，则 $n$ 维向量组 $\{\alpha_1,\alpha_2,\cdots,\alpha_m,\alpha_{m+1}\}$ 也线性相关。",
   "opts": [],
   "ans": r"正确",
   "steps": r"<b>证明</b>：$\alpha_1,\cdots,\alpha_m$ 线性相关，即存在<b>不全为零</b>的数 $k_1,\cdots,k_m$ 使<br>$k_1\alpha_1+k_2\alpha_2+\cdots+k_m\alpha_m=0$。<br>把它看作 $m+1$ 个向量的线性组合，只需补一个系数 $k_{m+1}=0$：<br>$k_1\alpha_1+\cdots+k_m\alpha_m+0\cdot\alpha_{m+1}=0$，而系数 $k_1,\cdots,k_m,0$ 仍然不全为零，按定义这 $m+1$ 个向量线性相关 ✓。<br><b>直观理解</b>：相关的向量组“张成的空间维数”小于向量个数；再加入新向量，张成空间最多不变，维数更不会追上个数，故仍相关。<br><b>要点</b>：可传递的方向是“部分相关 $\Rightarrow$ 整体相关”，其逆否命题为“整体无关 $\Rightarrow$ 部分无关”。反向（整体相关推部分相关）是错的，例如 $(1,0),(0,1),(1,1)$ 相关但前两个无关。",
   "kp": ["vector-dep"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "judge", "n": 16,
   "stem": r"齐次线性方程组 $AX=0$ 有一个非零解等价于它有无穷多个解。",
   "opts": [],
   "ans": r"正确",
   "steps": r"<b>必要性</b>：设 $x_0\ne0$ 是 $AX=0$ 的解。对任意数 $k$，由 $A$ 线性得 $A(kx_0)=kAx_0=0$，故 $kx_0$ 全是解；又 $x_0\ne0$ 时不同的 $k$ 给出不同的向量（$k_1\ne k_2\Rightarrow k_1x_0\ne k_2x_0$），所以解有无穷多个 ✓。<br><b>充分性</b>：齐次方程组必有零解 $X=0$；若解有无穷多个，则解集中除零向量之外必还有别的向量，否则解集只有一个元素，与“无穷多”矛盾，故存在非零解 ✓。<br><b>统一说法</b>：设 $A$ 为 $m\times n$ 矩阵，则“有非零解 $\iff$ 有无穷多解 $\iff r(A)\lt n\iff$ 基础解系非空”。齐次方程组的解集是 $n-r(A)$ 维子空间，维数只能是 $0$（唯一零解）或 $\ge1$（无穷多解），绝不会“恰有有限个非零解”。<br><b>要点</b>：解集对加法、数乘封闭，是向量空间；向量空间只要含非零向量就一定含无穷多向量。",
   "kp": ["system-structure"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "judge", "n": 17,
   "stem": r"对称矩阵的逆矩阵一定是对称矩阵。",
   "opts": [],
   "ans": r"正确",
   "steps": r"<b>前提</b>：只有可逆的对称矩阵才谈得上逆，设 $A^{\mathrm T}=A$ 且 $A$ 可逆。<br><b>证法一（用转置与求逆可交换）</b>：$(A^{-1})^{\mathrm T}=(A^{\mathrm T})^{-1}=A^{-1}$，故 $A^{-1}$ 满足对称的定义 ✓。<br><b>证法二（用逆的定义）</b>：$AA^{-1}=E$，两边转置得 $(A^{-1})^{\mathrm T}A^{\mathrm T}=E^{\mathrm T}=E$，即 $(A^{-1})^{\mathrm T}A=E$；再在右边乘 $A^{-1}$ 得 $(A^{-1})^{\mathrm T}=A^{-1}$ ✓（这里用到同阶方阵“左逆即右逆”）。<br><b>要点</b>：核心恒等式 $(A^{-1})^{\mathrm T}=(A^{\mathrm T})^{-1}$，即转置与求逆可交换。同一思路还可推出：对称阵的伴随矩阵 $A^{*}=\lvert A\rvert A^{-1}$ 也对称，对称阵的多项式 $f(A)$ 也对称。注意“对称阵之积仍对称”是错的（$(AB)^{\mathrm T}=BA$）。",
   "kp": ["inverse-matrix", "matrix-op"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "judge", "n": 18,
   "stem": r"向量集合 $V=\{\alpha=[x_1,x_2,\cdots,x_n]^{\mathrm T}\mid x_i\ \text{为整数}\}$ 是向量空间。",
   "opts": [],
   "ans": r"错误",
   "steps": r"<b>第 1 步（回顾判据）</b>：$V$ 要成为（实数域上的）向量空间，必须对<b>加法</b>和<b>数乘</b>都封闭，且含零向量。前两条中最容易出问题的是数乘。<br><b>第 2 步（找反例）</b>：取 $\alpha=(1,0,\cdots,0)^{\mathrm T}\in V$（各分量都是整数），取实数 $k=\dfrac12$，则<br>$k\alpha=\left(\dfrac12,0,\cdots,0\right)^{\mathrm T}$，第一个分量不是整数，故 $k\alpha\notin V$。<br><b>第 3 步（结论）</b>：$V$ 对实数数乘不封闭，所以不是向量空间（它只是整数环上的模，或说 $\mathbb Z^{n}$），说法错误 ✗。<br>注意 $V$ 对加法封闭、也含零向量，唯一的毛病就是数乘——这说明“封闭性”三条必须逐条检查。<br><b>要点</b>：凡定义中带“整数”“有理数分母”“非负”“$\le$”等限制的集合，几乎一定在某条封闭性上出问题；判断子空间的标准流程是“含零向量 + 对加法封闭 + 对数乘封闭”。",
   "kp": ["vector-space"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "judge", "n": 19,
   "stem": r"如果 $\lambda_i$ 是方阵 $A$ 的特征值，则 $\lambda_i$ 对应的特征向量构成的集合是 $N(\lambda_i E-A)=\{X\mid(\lambda_i E-A)X=0\}$。",
   "opts": [],
   "ans": r"错误",
   "steps": r"<b>第 1 步（看清两个集合）</b>：$N(\lambda_i E-A)$ 是齐次方程组 $(\lambda_i E-A)X=0$ 的解空间（零空间），它是一个子空间，维数 $=n-r(\lambda_i E-A)$（即 $\lambda_i$ 的几何重数）。<br><b>第 2 步（找差别）</b>：零向量 $X=0$ 恒满足 $(\lambda_i E-A)X=0$，所以 $0\in N(\lambda_i E-A)$；但特征向量按定义要求 $X\ne0$。因此两者相差一个零向量：<br>$\{\lambda_i\ \text{的特征向量}\}=N(\lambda_i E-A)\setminus\{0\}$，<br>并不是整个零空间，说“相等”错误 ✗。<br><b>第 3 步（补充正确说法）</b>：$N(\lambda_i E-A)$ 叫 $\lambda_i$ 的<b>特征子空间</b> $V_{\lambda_i}$；它的非零向量恰为 $\lambda_i$ 的全部特征向量；$\dim V_{\lambda_i}$ 是几何重数，满足 $1\le\dim V_{\lambda_i}\le$ 代数重数。<br><b>要点</b>：特征向量集不含零向量、因此不是子空间；零空间含零向量、是子空间。凡是把“特征向量的集合”直接等同于某个解空间的命题，都要先怀疑零向量。",
   "kp": ["eigenvalue", "eigen-prop"]},

  # ======================= 四、解答题（共 48 分） =======================
  {"y": "2020-21-1", "paper": "甲A", "t": "big", "n": 20,
   "stem": r"（8 分）求行列式 $D=\begin{vmatrix}1&2&3&4\\4&1&2&3\\3&4&1&2\\2&3&4&1\end{vmatrix}$ 的值。",
   "opts": [],
   "ans": r"$D=-160$",
   "steps": r"<b>第 1 步（观察结构：每列之和相同）</b>：每行都是上一行元素右移一位（循环行列式），所以每一列的元素之和都等于 $1+2+3+4=10$。把第 2、3、4 行都加到第 1 行：<br>$D=\begin{vmatrix}10&10&10&10\\4&1&2&3\\3&4&1&2\\2&3&4&1\end{vmatrix}=10\begin{vmatrix}1&1&1&1\\4&1&2&3\\3&4&1&2\\2&3&4&1\end{vmatrix}$。<br><b>第 2 步（用新的第 1 行把第 1 列打成 0）</b>：$r_2-4r_1,\ r_3-3r_1,\ r_4-2r_1$：<br>$D=10\begin{vmatrix}1&1&1&1\\0&-3&-2&-1\\0&1&-2&-1\\0&1&2&-1\end{vmatrix}$。<br><b>第 3 步（按第 1 列展开）</b>：只剩 $a_{11}=1$，符号 $(-1)^{1+1}=+1$：<br>$D=10\begin{vmatrix}-3&-2&-1\\1&-2&-1\\1&2&-1\end{vmatrix}$。<br><b>第 4 步（算三阶）</b>：$r_1+3r_2$ 得 $(0,-8,-4)$，$r_3-r_2$ 得 $(0,4,0)$：<br>$D=10\begin{vmatrix}0&-8&-4\\1&-2&-1\\0&4&0\end{vmatrix}=10\cdot(-1)^{2+1}\cdot1\cdot\begin{vmatrix}-8&-4\\4&0\end{vmatrix}=10\times(-1)\times(0+16)=-160$。<br><b>答案</b>：$D=-160$。<br><b>验算</b>：循环行列式的值等于 $f(1)f(\mathrm i)f(-1)f(-\mathrm i)$，其中 $f(x)=1+2x+3x^{2}+4x^{3}$：$f(1)=10$，$f(-1)=-2$，$f(\mathrm i)=-2-2\mathrm i$，$f(-\mathrm i)=-2+2\mathrm i$，乘积 $=10\times(-2)\times8=-160$ ✓。<br><b>要点</b>：循环行列式先看“列和是否相同”，相同就各行加到一起提出公因子，再逐列消零；展开时优先挑非零元最少的行或列。",
   "kp": ["determinant-calc"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "big", "n": 21,
   "stem": r"（8 分）设 $A=\begin{pmatrix}3&0&-1\\1&3&0\\-1&-1&3\end{pmatrix}$，$B=\begin{pmatrix}1&1\\0&1\\1&0\end{pmatrix}$，且满足 $AX-2X=B$，求 $X$。",
   "opts": [],
   "ans": r"$X=\begin{pmatrix}2&2\\-2&-1\\1&1\end{pmatrix}$",
   "steps": r"<b>第 1 步（化简矩阵方程）</b>：$AX-2X=(A-2E)X=B$，若 $A-2E$ 可逆，则 $X=(A-2E)^{-1}B$。矩阵不能“除”，必须先求逆（或对 $(A-2E\mid B)$ 作行变换）。<br><b>第 2 步（算出 $A-2E$）</b>：$A-2E=\begin{pmatrix}3-2&0&-1\\1&3-2&0\\-1&-1&3-2\end{pmatrix}=\begin{pmatrix}1&0&-1\\1&1&0\\-1&-1&1\end{pmatrix}$，$\lvert A-2E\rvert=1\cdot(1\cdot1-0\cdot(-1))-0+(-1)\cdot(1\cdot(-1)-1\cdot(-1))=1+0=1\ne0$，可逆。<br><b>第 3 步（$(A-2E\mid E)$ 行变换求逆）</b>：<br>$\left(\begin{array}{ccc|ccc}1&0&-1&1&0&0\\1&1&0&0&1&0\\-1&-1&1&0&0&1\end{array}\right)\xrightarrow{r_2-r_1,\ r_3+r_1}\left(\begin{array}{ccc|ccc}1&0&-1&1&0&0\\0&1&1&-1&1&0\\0&-1&0&1&0&1\end{array}\right)$<br>$\xrightarrow{r_3+r_2}\left(\begin{array}{ccc|ccc}1&0&-1&1&0&0\\0&1&1&-1&1&0\\0&0&1&0&1&1\end{array}\right)\xrightarrow{r_1+r_3,\ r_2-r_3}\left(\begin{array}{ccc|ccc}1&0&0&1&1&1\\0&1&0&-1&0&-1\\0&0&1&0&1&1\end{array}\right)$。<br>故 $(A-2E)^{-1}=\begin{pmatrix}1&1&1\\-1&0&-1\\0&1&1\end{pmatrix}$。<br><b>第 4 步（右乘 $B$）</b>：$X=\begin{pmatrix}1&1&1\\-1&0&-1\\0&1&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\\1&0\end{pmatrix}=\begin{pmatrix}1+0+1&1+1+0\\-1+0-1&-1+0+0\\0+0+1&0+1+0\end{pmatrix}=\begin{pmatrix}2&2\\-2&-1\\1&1\end{pmatrix}$。<br><b>答案</b>：$X=\begin{pmatrix}2&2\\-2&-1\\1&1\end{pmatrix}$，与答案卷一致。<br><b>验算</b>：$(A-2E)X=\begin{pmatrix}1&0&-1\\1&1&0\\-1&-1&1\end{pmatrix}\begin{pmatrix}2&2\\-2&-1\\1&1\end{pmatrix}=\begin{pmatrix}1&1\\0&1\\1&0\end{pmatrix}=B$ ✓。<br><b>要点</b>：矩阵方程一律“先整理成 $MX=B$ 再求 $M^{-1}$”；注意 $X$ 与 $B$ 同型（$3\times2$），求逆只能做行变换，最后是左乘逆右乘 $B$。",
   "kp": ["inverse-matrix", "matrix-op"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "big", "n": 22,
   "stem": r"（8 分）对于方程组 $\begin{cases}4x_1+3x_2-x_3+9x_4=5\\ x_1+2x_2-x_3+4x_4=2\\ x_1+ax_2-4x_3+11x_4=5\end{cases}$，根据 $a$ 的取值讨论方程组是否有解，并求其通解（用基础解系表示）。",
   "opts": [],
   "ans": r"$a$ 取任何值方程组都有解。$a\ne7$ 时 $r(A)=r(A,b)=3$，通解 $X=k\begin{pmatrix}-5/3\\0\\7/3\\1\end{pmatrix}+\begin{pmatrix}1\\0\\-1\\0\end{pmatrix}$；$a=7$ 时 $r(A)=r(A,b)=2$，通解 $X=k_1\begin{pmatrix}-1/5\\3/5\\1\\0\end{pmatrix}+k_2\begin{pmatrix}-6/5\\-7/5\\0\\1\end{pmatrix}+\begin{pmatrix}4/5\\3/5\\0\\0\end{pmatrix}$",
   "steps": r"<b>第 1 步（写增广矩阵并化成阶梯形）</b>：$(A\mid b)=\begin{pmatrix}4&3&-1&9&5\\1&2&-1&4&2\\1&a&-4&11&5\end{pmatrix}$，先 $r_1\leftrightarrow r_2$ 造主元 1，再 $r_2-4r_1,\ r_3-r_1$：<br>$\to\begin{pmatrix}1&2&-1&4&2\\0&-5&3&-7&-3\\0&a-2&-3&7&3\end{pmatrix}$，再 $r_3+r_2$（把第 3 行的 3、$-7$、$3$ 消掉）：<br>$\to\begin{pmatrix}1&2&-1&4&2\\0&-5&3&-7&-3\\0&a-7&0&0&0\end{pmatrix}$。<br><b>第 2 步（判解）</b>：关键在最后一列（右端项）也恰好被消成 0，所以阶梯形不会出现 $(0,0,0,0\mid d)$ 这种矛盾行，<b>对任何 $a$ 都有 $r(A)=r(A,b)$，方程组恒有解</b>。<br><b>第 3 步（$a=7$ 的情形）</b>：第 3 行全为 0，$r(A)=r(A,b)=2\lt4$，有无穷多解，自由未知量 2 个（$x_3,x_4$）。$r_2\div(-5)$ 得 $(0,1,-\frac35,\frac75,\frac35)$，再 $r_1-2r_2$：<br>$\to\begin{pmatrix}1&0&1/5&6/5&4/5\\0&1&-3/5&7/5&3/5\\0&0&0&0&0\end{pmatrix}$，同解方程组为 $x_1=\frac45-\frac15x_3-\frac65x_4$，$x_2=\frac35+\frac35x_3-\frac75x_4$。<br>取 $x_3=1,x_4=0$ 得 $\xi_1=(-\frac15,\frac35,1,0)^{\mathrm T}$；取 $x_3=0,x_4=1$ 得 $\xi_2=(-\frac65,-\frac75,0,1)^{\mathrm T}$；特解取 $x_3=x_4=0$ 得 $\eta=(\frac45,\frac35,0,0)^{\mathrm T}$，通解 $X=k_1\xi_1+k_2\xi_2+\eta$。<br><b>第 4 步（$a\ne7$ 的情形）</b>：此时 $a-7\ne0$，第 3 行可化为 $(0,1,0,0,0)$，$r(A)=r(A,b)=3\lt4$，仍有解且有无穷多解，自由未知量 1 个（$x_4$）。继续化标准形：$r_3\div(a-7)$ 后 $r_1-2r_3,\ r_2+5r_3$ 得 $\begin{pmatrix}1&0&-1&4&2\\0&0&3&-7&-3\\0&1&0&0&0\end{pmatrix}$，交换 $r_2\leftrightarrow r_3$、$r_2$（原第 2 行）$\div3$，再 $r_1+r_2$：<br>$\to\begin{pmatrix}1&0&0&5/3&1\\0&1&0&0&0\\0&0&1&-7/3&-1\end{pmatrix}$，同解方程组为 $x_1=1-\frac53x_4$，$x_2=0$，$x_3=-1+\frac73x_4$。<br>基础解系 $\xi=(-\frac53,0,\frac73,1)^{\mathrm T}$，特解 $\eta=(1,0,-1,0)^{\mathrm T}$，通解 $X=k\xi+\eta$。<br><b>要点</b>：含参数的方程组必须先化到阶梯形再讨论，判断依据只有“$r(A)$ 与 $r(A,b)$ 是否相等、是否等于未知量个数”；本例右端项被自然消成 0，是“恒有解”的原因。两类情形的通解要用各自的同解方程组回代，自由未知量个数 $=4-r(A)$。",
   "kp": ["system-param", "system-solve"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "big", "n": 23,
   "stem": r"（8 分）设有向量组 $\alpha_1=(2,1,4,3)^{\mathrm T}$，$\alpha_2=(-1,1,-6,6)^{\mathrm T}$，$\alpha_3=(-1,-2,2,-9)^{\mathrm T}$，$\alpha_4=(2,4,4,9)^{\mathrm T}$，求向量组的秩及其一个极大无关组，并将其余向量用这个极大无关组线性表示。",
   "opts": [],
   "ans": r"秩为 $3$，$\{\alpha_1,\alpha_2,\alpha_4\}$ 是一个极大无关组，且 $\alpha_3=-\alpha_1-\alpha_2$",
   "steps": r"<b>第 1 步（把向量<b>按列</b>摆成矩阵）</b>：$A=(\alpha_1,\alpha_2,\alpha_3,\alpha_4)=\begin{pmatrix}2&-1&-1&2\\1&1&-2&4\\4&-6&2&4\\3&6&-9&9\end{pmatrix}$。<br><b>第 2 步（只做行变换，$r_1\leftrightarrow r_2$ 造主元 1）</b>：<br>$r_2-2r_1,\ r_3-4r_1,\ r_4-3r_1\to\begin{pmatrix}1&1&-2&4\\0&-3&3&-6\\0&-10&10&-12\\0&3&-3&-3\end{pmatrix}$。<br><b>第 3 步（用第 2 行消去下方）</b>：$r_2\div(-3)$ 得 $(0,1,-1,2)$，再 $r_3+10r_2\to(0,0,0,8)$，$r_4-3r_2\to(0,0,0,-9)$：<br>$\to\begin{pmatrix}1&1&-2&4\\0&1&-1&2\\0&0&0&8\\0&0&0&-9\end{pmatrix}\xrightarrow{r_3\div8,\ r_4+9r_3}\begin{pmatrix}1&1&-2&4\\0&1&-1&2\\0&0&0&1\\0&0&0&0\end{pmatrix}$。<br><b>第 4 步（化为行最简形）</b>：$r_1-4r_3,\ r_2-2r_3$ 得 $(1,1,-2,0)$、$(0,1,-1,0)$，再 $r_1-r_2$：<br>$\to\begin{pmatrix}1&0&-1&0\\0&1&-1&0\\0&0&0&1\\0&0&0&0\end{pmatrix}$。<br><b>第 5 步（读数）</b>：非零行为 3，故 $r(\alpha_1,\alpha_2,\alpha_3,\alpha_4)=3$；主元位于第 1、2、4 列，故 $\{\alpha_1,\alpha_2,\alpha_4\}$ 是一个极大无关组。<br><b>第 6 步（写表示式）</b>：最简形第 3 列为 $(-1,-1,0,0)^{\mathrm T}$，读出的系数就是 $(\alpha_1,\alpha_2,\alpha_4)$ 的系数：$\alpha_3=-1\cdot\alpha_1-1\cdot\alpha_2=-\alpha_1-\alpha_2$；第 4 列是主元列，无表示式。<br><b>验算</b>：$-\alpha_1-\alpha_2=(-2,-1,-4,-3)^{\mathrm T}+(1,-1,6,-6)^{\mathrm T}=(-1,-2,2,-9)^{\mathrm T}=\alpha_3$ ✓。<br><b>要点</b>：向量必须<b>按列</b>摆放；只能做<b>行</b>变换（列变换会改变列向量之间的线性关系）；最后一定要用行最简形（而非阶梯形）才能直接读出系数，且读出的系数是相对“主元列对应的原向量”而言。",
   "kp": ["vector-max", "vector-represent", "rank-basic"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "big", "n": 24,
   "stem": r"（12 分）设矩阵 $A=\begin{pmatrix}-1&0&2\\0&1&2\\2&2&0\end{pmatrix}$，(1) 求可逆矩阵 $P$ 和对角阵 $\Lambda$，使 $P^{-1}AP=\Lambda$；(2) 求 $\lvert A^{2}-2A-3E\rvert$。",
   "opts": [],
   "ans": r"(1) 特征值 $\lambda_1=0,\lambda_2=3,\lambda_3=-3$；可取 $P=\begin{pmatrix}2&1&2\\-2&2&1\\1&2&-2\end{pmatrix}$，$\Lambda=\mathrm{diag}(0,3,-3)$；(2) $\lvert A^{2}-2A-3E\rvert=0$",
   "steps": r"<b>第 1 步（特征多项式）</b>：按第 1 行展开<br>$\lvert A-\lambda E\rvert=\begin{vmatrix}-1-\lambda&0&2\\0&1-\lambda&2\\2&2&-\lambda\end{vmatrix}$<br>$=(-1-\lambda)\big[(1-\lambda)(-\lambda)-4\big]+2\big[0\cdot2-(1-\lambda)\cdot2\big]$<br>$=(-1-\lambda)(\lambda^{2}-\lambda-4)-4+4\lambda=-\lambda^{3}+9\lambda=-\lambda(\lambda-3)(\lambda+3)$。<br>故 $\lambda_1=0,\ \lambda_2=3,\ \lambda_3=-3$。核对：$\lambda_1+\lambda_2+\lambda_3=0=\mathrm{tr}A$ ✓，$\lvert A\rvert=0$（有零特征值）✓。<br><b>第 2 步（$\lambda_1=0$）</b>：$A-0E=\begin{pmatrix}-1&0&2\\0&1&2\\2&2&0\end{pmatrix}\to\begin{pmatrix}1&0&-2\\0&1&2\\0&0&0\end{pmatrix}$（$r_1\times(-1)$，再 $r_3+2r_1$、$r_3-2r_2$），得 $x_1=2x_3,\ x_2=-2x_3$，取 $x_3=1$ 得 $p_1=(2,-2,1)^{\mathrm T}$。<br><b>第 3 步（$\lambda_2=3$）</b>：$A-3E=\begin{pmatrix}-4&0&2\\0&-2&2\\2&2&-3\end{pmatrix}\to\begin{pmatrix}1&0&-1/2\\0&1&-1\\0&0&0\end{pmatrix}$，得 $x_1=\frac12x_3,\ x_2=x_3$，取 $x_3=2$ 得 $p_2=(1,2,2)^{\mathrm T}$。<br><b>第 4 步（$\lambda_3=-3$）</b>：$A+3E=\begin{pmatrix}2&0&2\\0&4&2\\2&2&3\end{pmatrix}\to\begin{pmatrix}1&0&1\\0&1&1/2\\0&0&0\end{pmatrix}$，得 $x_1=-x_3,\ x_2=-\frac12x_3$，取 $x_3=-2$ 得 $p_3=(2,1,-2)^{\mathrm T}$。<br><b>第 5 步（写 $P,\Lambda$）</b>：特征值互异，$A$ 必可对角化。取 $P=(p_1,p_2,p_3)=\begin{pmatrix}2&1&2\\-2&2&1\\1&2&-2\end{pmatrix}$，$\lvert P\rvert=-27\ne0$，$\Lambda=\mathrm{diag}(0,3,-3)$，则 $P^{-1}AP=\Lambda$。<b>列的次序必须与对角元次序一致</b>（$p_1\leftrightarrow0$、$p_2\leftrightarrow3$、$p_3\leftrightarrow-3$）。$A$ 是实对称阵，三个特征向量两两正交（$p_1\cdot p_2=2-4+2=0$、$p_1\cdot p_3=4-2-2=0$、$p_2\cdot p_3=2+2-4=0$），故也可把 $P$ 的列单位化取正交阵。<br><b>第 6 步（第 (2) 问）</b>：设 $f(\lambda)=\lambda^{2}-2\lambda-3$，则 $f(A)$ 的特征值为 $f(0)=-3,\ f(3)=9-6-3=0,\ f(-3)=9+6-3=12$，行列式等于特征值之积：$\lvert A^{2}-2A-3E\rvert=(-3)\times0\times12=0$。<br><b>答案</b>：(1) $P$、$\Lambda$ 如上；(2) $\lvert A^{2}-2A-3E\rvert=0$。<br><b>要点</b>：先解 $\lvert A-\lambda E\rvert=0$ 求特征值，再对每个 $\lambda$ 解 $(\lambda E-A)X=0$ 取基础解系；$f(A)$ 的特征值是 $f(\lambda)$，行列式是特征值之积——只需出现一个零特征值，行列式立即为 0。",
   "kp": ["eigenvalue", "diagonalize", "eigen-prop"]},

  {"y": "2020-21-1", "paper": "甲A", "t": "big", "n": 25,
   "stem": r"（4 分）证明题：若 $n$ 阶方阵 $A$ 可逆，证明 $(A^{*})^{-1}=(A^{-1})^{*}$。",
   "opts": [],
   "ans": r"证明见 steps：由 $A^{*}=\lvert A\rvert A^{-1}$ 得 $(A^{*})^{-1}=\dfrac{A}{\lvert A\rvert}$，又 $(A^{-1})^{*}=\lvert A^{-1}\rvert A=\dfrac{A}{\lvert A\rvert}$，故两者相等",
   "steps": r"<b>证明</b>：<br><b>第 1 步（$A^{*}$ 可逆，并求其逆）</b>：由伴随矩阵的基本恒等式 $A^{*}A=\lvert A\rvert E$。因 $A$ 可逆有 $\lvert A\rvert\ne0$，把上式两边除以 $\lvert A\rvert$：<br>$A^{*}\cdot\dfrac{A}{\lvert A\rvert}=E$。<br>两个同阶方阵之积为 $E$，故 $A^{*}$ 可逆，且 $(A^{*})^{-1}=\dfrac{A}{\lvert A\rvert}$（即 $\dfrac{1}{\lvert A\rvert}A$）。<br><b>第 2 步（求 $(A^{-1})^{*}$）</b>：对可逆矩阵 $A^{-1}$ 用同一个恒等式：$(A^{-1})^{*}(A^{-1})=\lvert A^{-1}\rvert E$，而 $\lvert A^{-1}\rvert=\dfrac{1}{\lvert A\rvert}$，两边右乘 $A$ 得<br>$(A^{-1})^{*}=\lvert A^{-1}\rvert A=\dfrac{A}{\lvert A\rvert}$。<br><b>第 3 步（比较）</b>：$(A^{*})^{-1}=\dfrac{A}{\lvert A\rvert}=(A^{-1})^{*}$，结论得证。<br><b>另证（用 $A^{*}=\lvert A\rvert A^{-1}$）</b>：$A$ 可逆时 $A^{*}=\lvert A\rvert A^{-1}$，于是 $(A^{*})^{-1}=\big(\lvert A\rvert A^{-1}\big)^{-1}=\dfrac{1}{\lvert A\rvert}A$；另一方面 $A^{-1}$ 的伴随 $=(A^{-1})^{*}=\lvert A^{-1}\rvert(A^{-1})^{-1}=\dfrac{1}{\lvert A\rvert}A$，两者相等 ✓。<br><b>要点</b>：一切伴随矩阵的问题都从 $AA^{*}=A^{*}A=\lvert A\rvert E$ 出发；证明“$X$ 可逆且 $X^{-1}=Y$”的标准写法是凑出 $XY=E$（或 $YX=E$）再引用“同阶方阵左逆即右逆”。注意 $\lvert A^{-1}\rvert=\lvert A\rvert^{-1}$ 与 $A^{*}=\lvert A\rvert A^{-1}$ 这两步都用到 $A$ 可逆，条件不可省。",
   "kp": ["proof-invertible", "adjugate"]},
]
