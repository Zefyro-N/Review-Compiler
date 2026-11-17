# -*- coding: utf-8 -*-
r"""安徽工业大学 2016-2017 学年第一学期《线性代数 B》期终考试试卷甲（A）—— 题库录入。
题面据 q_2016-17-1A.txt 录入，答案与步骤以 ans_2016-17-1A.txt 为准，数值均用 python3(Fraction) 独立复算过。

【题面还原说明（OCR 缺陷）】
1) 解答题 1 的四阶行列式题面只留下三行（(1,2,0,-5)、(3,-1,-1,0)、(1,0,1,2)），缺首行；
   依答案卷首步“消元后第一行仍为 1 2 3 4、第二、三、四行分别得
   (0,0,-3,-9)、(0,-7,-10,-12)、(0,-2,-2,-2)”反推，原行列式为
   D=|1 2 3 4; 1 2 0 -5; 3 -1 -1 0; 1 0 1 2|，复算 D=24，与答案卷一致。
2) 选择题 2、5 的绝对值符号在抽取时整体丢失（“|A|=0” 变成 “A = 0”），
   按答案卷答案反推：第 2 题 (B) 为 |A|=0 或 |B|=0，第 5 题 (C)(D) 含 |A|、|B|。
3) 选择题 4 的不等号丢失，按答案卷答案 B 反推条件为“n\lt m 时必有非零解”
   （r(AB)\le n\lt m 时 AB 必奇异），复算成立。
4) 解答题 5 答案卷末行分式关系 OCR 错乱，按其自身化出的行最简形
   (1,0,0,2/3,-1/3)、(0,1,0,1/3,1/3)、(0,0,1,1,0) 取定
   α4=(2/3)α1+(1/3)α2+α3，α5=-(1/3)α1+(1/3)α2，两式均已代回验证。"""

QS = [
  # ---------------- 一、单项选择题 ----------------
  {"y": "2016-17-1", "paper": "甲A", "t": "choice", "n": 1,
   "stem": r"设 $4$ 阶方阵 $A$ 的行列式 $\lvert A\rvert=2$，则 $A$ 的伴随矩阵 $A^{*}$ 的行列式 $\lvert A^{*}\rvert=$（　）。",
   "opts": [r"$2$", r"$4$", r"$1$", r"$8$"],
   "ans": r"D",
   "steps": r"<b>第 1 步（用伴随矩阵的基本等式）</b>：$AA^{*}=\lvert A\rvert E$，两边取行列式：$\lvert A\rvert\cdot\lvert A^{*}\rvert=\lvert A\rvert^{n}$，其中 $\lvert \lvert A\rvert E\rvert=\lvert A\rvert^{n}$ 是因为数乘要带阶数。<br><b>第 2 步（解出通式）</b>：当 $\lvert A\rvert\ne0$ 时两边约去 $\lvert A\rvert$，得 $\lvert A^{*}\rvert=\lvert A\rvert^{\,n-1}$。<br><b>第 3 步（代入数值）</b>：本题 $n=4$，$\lvert A\rvert=2$，故 $\lvert A^{*}\rvert=2^{4-1}=2^{3}=8$，选 D。<br><b>验算</b>：取 $A=\mathrm{diag}(2,1,1,1)$ 则 $A^{*}=\mathrm{diag}(1,2,2,2)$，$\lvert A^{*}\rvert=8=2^{3}$ ✓。<br><b>要点</b>：$\lvert A^{*}\rvert=\lvert A\rvert^{n-1}$（不是 $\lvert A\rvert^{n}$）；数乘矩阵提行列式必须带阶数 $\lvert kA\rvert=k^{n}\lvert A\rvert$，本题错选 $2^{4}=16$ 或直接写 $2$ 都是把这两条混用了。",
   "kp": ["adjugate", "determinant-prop"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "choice", "n": 2,
   "stem": r"设 $A,B$ 为 $n$ 阶方阵，且满足等式 $AB=O$，则必有（　）。",
   "opts": [r"$A=O$ 且 $B=O$", r"$\lvert A\rvert=0$ 或 $\lvert B\rvert=0$", r"$A+B=O$", r"$\lvert A+B\rvert=0$"],
   "ans": r"B",
   "steps": r"<b>第 1 步（对 $AB=O$ 取行列式）</b>：$\lvert AB\rvert=\lvert A\rvert\lvert B\rvert=0$，于是 $\lvert A\rvert=0$ 或 $\lvert B\rvert=0$，即 $A,B$ 中至少有一个不可逆，B 必成立。<br><b>第 2 步（举反例否定其余）</b>：取 $A=E,\ B=O$，则 $AB=O$：但 $A=O$ 不成立，否掉 A；$A+B=E\ne O$，否掉 C；$\lvert A+B\rvert=\lvert E\rvert=1\ne0$，否掉 D。<br><b>第 3 步（补充典型反例）</b>：$A=\begin{pmatrix}1&0\\0&0\end{pmatrix}$，$B=\begin{pmatrix}0&0\\1&0\end{pmatrix}$，$AB=O$，而 $A,B$ 都不为零矩阵、$A+B\ne O$，可见零因子未必真为零。<br><b>要点</b>：$AB=O$ 只能推出“至少一个不可逆（行列式为 $0$）”，推不出具体哪一个为零矩阵；这是“零因子”与“零元”的区别。",
   "kp": ["matrix-op", "determinant-prop"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "choice", "n": 3,
   "stem": r"下列说法错误的是（　）。",
   "opts": [r"零向量可由任意一个向量组线性表出",
            r"向量组中的任一向量都可由该向量组线性表出",
            r"等价的两向量组含有的向量的个数相同",
            r"向量个数大于 $n$ 的 $n$ 维向量组一定线性相关"],
   "ans": r"C",
   "steps": r"<b>逐项检验</b>：<br>A：零向量 $0=0\alpha_1+0\alpha_2+\cdots+0\alpha_s$，系数全取 $0$ 即得，正确。<br>B：$\alpha_i=0\alpha_1+\cdots+1\alpha_i+\cdots+0\alpha_s$，取第 $i$ 个系数为 $1$ 即可，正确。<br>D：$n$ 维空间中任意 $n+1$ 个向量必线性相关，个数大于 $n$ 当然成立，正确。<br>C：向量组等价只要求<b>能相互线性表示</b>，其充要条件是二者秩相等，与向量个数无关。反例：$(1,0),(0,1),(1,1)$ 与 $(1,0),(0,1)$ 等价（秩都是 $2$），但个数分别是 $3$ 与 $2$。故 C 错误。<br><b>要点</b>：等价 $\Leftrightarrow$ 秩相同；个数相同既非必要也非充分，$r$ 秩向量组的任意极大无关组都含 $r$ 个向量，才是“个数”的确定结论。",
   "kp": ["vector-dep", "vector-represent"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "choice", "n": 4,
   "stem": r"设 $A$ 是 $m\times n$ 矩阵，$B$ 是 $n\times m$ 矩阵，则线性方程组 $(AB)x=0$（　）。",
   "opts": [r"当 $n\lt m$ 时仅有零解",
            r"当 $n\lt m$ 时必有非零解",
            r"当 $m\lt n$ 时仅有零解",
            r"当 $m\lt n$ 时必有非零解"],
   "ans": r"B",
   "steps": r"<b>第 1 步（看阶数与秩）</b>：$A$ 为 $m\times n$、$B$ 为 $n\times m$，故 $AB$ 是 $m$ 阶方阵；又 $r(AB)\le\min\{r(A),r(B)\}\le n$。<br><b>第 2 步（$n\lt m$ 的情形）</b>：此时 $r(AB)\le n\lt m$，即系数矩阵的秩小于未知量个数 $m$，$m$ 阶方阵 $AB$ 奇异（$\lvert AB\rvert=0$），基础解系含 $m-r(AB)\ge1$ 个向量，故必有非零解，B 正确、A 错误。<br><b>第 3 步（$m\lt n$ 的情形）</b>：$AB$ 仍为 $m$ 阶，秩可以等于 $m$。例：$m=1,n=2$，$A=(1\ \ 0)$，$B=(1\ \ 1)^{\mathrm T}$，则 $AB=(2)$ 可逆，$(AB)x=0$ 只有零解；也可取 $A=(0\ \ 1)$、$B=(1\ \ 0)^{\mathrm T}$ 得 $AB=(0)$ 有无穷多解。故此时“仅有零解”“必有非零解”都不一定，C、D 均错。<br><b>要点</b>：方程组 $(AB)x=0$ 的未知量个数是 $AB$ 的<b>阶数</b>（$m$），比较对象是 $r(AB)$ 与 $m$，不是 $n$。",
   "kp": ["system-structure", "rank-ineq"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "choice", "n": 5,
   "stem": r"设 $A$ 为 $n$ 阶方阵，$B$ 是 $A$ 经过若干次矩阵的初等变换所得到的矩阵，则有（　）。",
   "opts": [r"$\lvert A\rvert=\lvert B\rvert$",
            r"$\lvert A\rvert\ne\lvert B\rvert$",
            r"若 $\lvert A\rvert=0$，则一定有 $\lvert B\rvert=0$",
            r"若 $\lvert A\rvert\gt 0$，则一定有 $\lvert B\rvert\gt 0$"],
   "ans": r"C",
   "steps": r"<b>第 1 步（把初等变换翻译成乘法）</b>：一次初等行（列）变换等于左（右）乘一个初等矩阵 $P$，且 $\lvert P\rvert=k\ne0$（对调为 $-1$，倍乘为 $k\ne0$，倍加为 $1$）。<br><b>第 2 步（得到行列式关系）</b>：若干次后 $B=P_1\cdots P_s A Q_1\cdots Q_t$，故 $\lvert B\rvert=c\lvert A\rvert$，其中 $c=\lvert P_1\rvert\cdots\lvert Q_t\rvert\ne0$。<br><b>第 3 步（判断各项）</b>：C：$c\ne0$ 时 $\lvert B\rvert=c\lvert A\rvert=0$，正确 ✓。A：$c$ 一般不为 $1$（如对调两行得 $\lvert B\rvert=-\lvert A\rvert$），错误。B：$c\ne0$ 时二者要么同时为 $0$ 要么同号性不变，$\lvert A\rvert\ne\lvert B\rvert$ 不是必然，错误。D：$A=E$ 时 $\lvert A\rvert=1\gt 0$，把 $A$ 的第一行乘 $-1$ 得 $B$，$\lvert B\rvert=-1\lt 0$，错误。<br><b>要点</b>：初等变换只把行列式乘上非零常数，所以“是否为零”是不变量（等价矩阵秩相同、同不可逆），而“具体数值”会变。",
   "kp": ["elementary", "determinant-prop"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "choice", "n": 6,
   "stem": r"$n$ 阶方阵 $A$ 有 $n$ 个不同的特征值是 $A$ 与对角矩阵相似的（　）。",
   "opts": [r"充分必要条件", r"充分而非必要条件", r"必要而非充分条件", r"既非充分也非必要条件"],
   "ans": r"B",
   "steps": r"<b>第 1 步（充分性）</b>：不同特征值对应的特征向量线性无关，故 $n$ 个互异特征值给出 $n$ 个线性无关的特征向量 $\xi_1,\cdots,\xi_n$，取 $P=(\xi_1,\cdots,\xi_n)$ 可逆，则 $P^{-1}AP=\mathrm{diag}(\lambda_1,\cdots,\lambda_n)$，$A$ 可对角化。故条件充分。<br><b>第 2 步（非必要性）</b>：可对角化只要求有 $n$ 个线性无关特征向量，不要求特征值互异。如 $A=E$（$n$ 个特征值全为 $1$）、$A=\mathrm{diag}(1,1,2)$ 都可对角化，但特征值有重根。<br><b>第 3 步（结论）</b>：充分而不必要，选 B。<br><b>要点</b>：可对角化 $\iff$ 每个特征值的几何重数等于代数重数 $\iff A$ 有 $n$ 个线性无关的特征向量；“$n$ 个互异特征值”只是最省事的充分条件。",
   "kp": ["diagonalize", "similar"]},

  # ---------------- 二、填空题 ----------------
  {"y": "2016-17-1", "paper": "甲A", "t": "fill", "n": 7,
   "stem": r"已知四阶行列式 $D$ 中第三列元素依次为 $-1,2,0,1$，它们的余子式依次为 $5,3,-7,4$，则 $D=$ ______。",
   "opts": [], "ans": r"$-15$",
   "steps": r"<b>第 1 步（选展开方式）</b>：已知的是第三列的元素及其余子式，正好按第 $3$ 列展开：$D=\sum_{i=1}^{4}a_{i3}A_{i3}$，其中 $A_{i3}=(-1)^{i+3}M_{i3}$。<br><b>第 2 步（逐个定符号）</b>：$i=1$，$(-1)^{1+3}=1$，$A_{13}=5$；$i=2$，$(-1)^{2+3}=-1$，$A_{23}=-3$；$i=3$，$(-1)^{3+3}=1$，$A_{33}=-7$；$i=4$，$(-1)^{4+3}=-1$，$A_{43}=-4$。<br><b>第 3 步（乘加求和）</b>：$D=(-1)\cdot5+2\cdot(-3)+0\cdot(-7)+1\cdot(-4)=-5-6+0-4=-15$。<br><b>验算</b>：用 $a=(-1,2,0,1)$、$M=(5,3,-7,4)$ 代入脚本求和亦得 $-15$ ✓。<br><b>要点</b>：题目给的是余子式 $M_{ij}$ 不是代数余子式，符号 $(-1)^{i+j}$ 必须自己补；本题 $i+j$ 为 $4,5,6,7$，符号依次 $+,-,+,-$，稍一漏符号就会错成 $-1$ 或 $7$。",
   "kp": ["cofactor-sum"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "fill", "n": 8,
   "stem": r"矩阵乘积 $\begin{pmatrix}1&0&0\\0&-1&0\\0&0&1\end{pmatrix}\begin{pmatrix}1&2&3\\4&5&6\\7&8&9\end{pmatrix}\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}=$ ______。",
   "opts": [], "ans": r"$\begin{pmatrix}1&3&2\\-4&-6&-5\\7&9&8\end{pmatrix}$",
   "steps": r"<b>第 1 步（左乘对角阵）</b>：左乘 $\mathrm{diag}(1,-1,1)$ 就是把第二个因子的第 $2$ 行乘 $-1$：$\begin{pmatrix}1&2&3\\4&5&6\\7&8&9\end{pmatrix}\to\begin{pmatrix}1&2&3\\-4&-5&-6\\7&8&9\end{pmatrix}$（左乘作<b>行</b>变换）。<br><b>第 2 步（右乘置换阵）</b>：右乘 $\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}$ 是交换第 $2,3$ 列的初等矩阵，故把上一步结果的第 $2,3$ 列互换：$\begin{pmatrix}1&3&2\\-4&-6&-5\\7&9&8\end{pmatrix}$（右乘作<b>列</b>变换）。<br><b>第 3 步（复算）</b>：直接按矩阵乘法复算，第一行 $(1,0,0)$ 乘中间阵再乘右阵得 $(1,3,2)$，第二行 $(0,-1,0)$ 得 $-(4,5,6)$ 换列后 $(-4,-6,-5)$，第三行同第一行模式得 $(7,9,8)$ ✓。<br><b>要点</b>：$PA$ 换行、$AP$ 换列，且“后乘的先生效”顺序别搞反；对角阵乘在左边只缩放对应的行。",
   "kp": ["matrix-op", "elementary"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "fill", "n": 9,
   "stem": r"设 $A=\begin{pmatrix}1&1&0&0\\1&2&0&0\\0&0&3&2\\0&0&4&3\end{pmatrix}$，则 $A^{-1}=$ ______。",
   "opts": [], "ans": r"$\begin{pmatrix}2&-1&0&0\\-1&1&0&0\\0&0&3&-2\\0&0&-4&3\end{pmatrix}$",
   "steps": r"<b>第 1 步（识别分块对角）</b>：$A=\begin{pmatrix}B&O\\O&C\end{pmatrix}$，$B=\begin{pmatrix}1&1\\1&2\end{pmatrix}$，$C=\begin{pmatrix}3&2\\4&3\end{pmatrix}$。分块对角阵可逆 $\iff$ 每块可逆，且 $A^{-1}=\begin{pmatrix}B^{-1}&O\\O&C^{-1}\end{pmatrix}$。<br><b>第 2 步（两块各自求逆）</b>：$\lvert B\rvert=1\cdot2-1\cdot1=1$，故 $B^{-1}=\begin{pmatrix}2&-1\\-1&1\end{pmatrix}$；$\lvert C\rvert=3\cdot3-2\cdot4=1$，故 $C^{-1}=\begin{pmatrix}3&-2\\-4&3\end{pmatrix}$。<br><b>第 3 步（拼回）</b>：$A^{-1}=\begin{pmatrix}2&-1&0&0\\-1&1&0&0\\0&0&3&-2\\0&0&-4&3\end{pmatrix}$。<br><b>验算</b>：左块 $\begin{pmatrix}1&1\\1&2\end{pmatrix}\begin{pmatrix}2&-1\\-1&1\end{pmatrix}=E_2$ ✓，右块同理 ✓。<br><b>要点</b>：二阶阵 $\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$（主对角互换、副对角变号）。",
   "kp": ["block-matrix", "inverse-matrix"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "fill", "n": 10,
   "stem": r"当 $k=$ ______ 时，$\beta=(1,k,5)^{\mathrm T}$ 能由 $\alpha_1=(1,-3,2)^{\mathrm T},\ \alpha_2=(2,-1,1)^{\mathrm T}$ 线性表示。",
   "opts": [], "ans": r"$-8$",
   "steps": r"<b>第 1 步（设线性组合）</b>：要 $c_1\alpha_1+c_2\alpha_2=\beta$，即<br>$\begin{cases}c_1+2c_2=1\\-3c_1-c_2=k\\2c_1+c_2=5\end{cases}$<br><b>第 2 步（先解与 $k$ 无关的两式）</b>：由第 $1$、$3$ 式：$2\times(1)$ 得 $2c_1+4c_2=2$，减去 $(3)$ 得 $3c_2=-3$，故 $c_2=-1$，回代 $c_1=1-2c_2=3$。<br><b>第 3 步（代回求 $k$）</b>：$k=-3c_1-c_2=-9+1=-8$。<br><b>验证</b>：$3(1,-3,2)^{\mathrm T}-(2,-1,1)^{\mathrm T}=(1,-8,5)^{\mathrm T}=\beta$ ✓（脚本解方程亦得 $c_1=3,c_2=-1,k=-8$）。<br><b>要点</b>：判断“能否线性表示”等价于 $r(\alpha_1,\alpha_2)=r(\alpha_1,\alpha_2,\beta)$；本题 $\alpha_1,\alpha_2$ 无关（$2$ 个向量不成比例），故表示系数唯一，$k$ 也随之唯一确定。",
   "kp": ["vector-represent"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "fill", "n": 11,
   "stem": r"设 $3$ 元齐次线性方程组 $\begin{cases}x_1+x_2=0\\x_2-x_3=0\end{cases}$ 的基础解系中所含解向量的个数为 ______。",
   "opts": [], "ans": r"$1$",
   "steps": r"<b>第 1 步（写系数矩阵定秩）</b>：系数矩阵 $A=\begin{pmatrix}1&1&0\\0&1&-1\end{pmatrix}$，两行不成比例，$r(A)=2$。<br><b>第 2 步（用公式）</b>：$3$ 元齐次方程组基础解系所含向量个数 $=n-r(A)=3-2=1$。<br><b>第 3 步（直接解出来验证）</b>：令 $x_3=c$，则 $x_2=x_3=c$，$x_1=-x_2=-c$，故 $x=c(-1,1,1)^{\mathrm T}$，基础解系只含 $\xi=(-1,1,1)^{\mathrm T}$ 一个向量 ✓。<br><b>要点</b>：个数只由 $n-r(A)$ 决定，与方程怎么写无关；若有非齐次项则须先判相容，但“基础解系”只对导出组而言。",
   "kp": ["system-structure", "rank-basic"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "fill", "n": 12,
   "stem": r"设 $3$ 阶方阵 $A$ 的行列式 $\lvert A\rvert=8$，已知 $A$ 有 $2$ 个特征值为 $-1$ 和 $4$，则另一个特征值为 ______。",
   "opts": [], "ans": r"$-2$",
   "steps": r"<b>第 1 步（特征值与行列式的关系）</b>：$\lvert A\rvert$ 等于全部特征值之积（含重数）：$\lvert A\rvert=\lambda_1\lambda_2\lambda_3$。<br><b>第 2 步（列方程）</b>：设第三个特征值为 $\lambda$，则 $(-1)\cdot4\cdot\lambda=8$，即 $-4\lambda=8$。<br><b>第 3 步（求解）</b>：$\lambda=-2$。<br><b>验算</b>：$\lambda_1+\lambda_2+\lambda_3=-1+4-2=1$，应等于 $\mathrm{tr}(A)$，与特征多项式 $\lvert\lambda E-A\rvert=\lambda^{3}-\lambda^{2}-6\lambda+8$ 的系数一致（$\lambda^{2}$ 系数为零和、常数项 $-\lvert A\rvert=-8$）✓。<br><b>要点</b>：两个常用恒等式 $\sum\lambda_i=\mathrm{tr}(A)$、$\prod\lambda_i=\lvert A\rvert$；知道 $n-1$ 个特征值即可定出最后一个，不必求特征多项式。",
   "kp": ["eigen-prop", "determinant-prop"]},

  # ---------------- 三、计算解答题 ----------------
  {"y": "2016-17-1", "paper": "甲A", "t": "big", "n": 13,
   "stem": r"（8 分）计算行列式 $D=\begin{vmatrix}1&2&3&4\\1&2&0&-5\\3&-1&-1&0\\1&0&1&2\end{vmatrix}$。",
   "opts": [], "ans": r"$D=24$",
   "steps": r"<b>第 1 步（用 $(1,1)$ 位的 $1$ 消第一列）</b>：$r_2-r_1$、$r_3-3r_1$、$r_4-r_1$，得<br>$D=\begin{vmatrix}1&2&3&4\\0&0&-3&-9\\0&-7&-10&-12\\0&-2&-2&-2\end{vmatrix}$。<br><b>第 2 步（第二列选主元）</b>：$(2,2)$ 位是 $0$，取第 $4$ 行：先 $r_4\times(-\frac12)$ 得 $(0,1,1,1)$（行列式乘 $-\frac12$，即提出因子 $-2$），再与 $r_2$ 交换（变号一次），共提因子 $-(-2)=2$：<br>$D=2\begin{vmatrix}1&2&3&4\\0&1&1&1\\0&-7&-10&-12\\0&0&-3&-9\end{vmatrix}$。<br><b>第 3 步（消第三行的 $-7$）</b>：$r_3+7r_2$ 得 $(0,0,-3,-5)$：$D=2\begin{vmatrix}1&2&3&4\\0&1&1&1\\0&0&-3&-5\\0&0&-3&-9\end{vmatrix}$。<br><b>第 4 步（化上三角）</b>：$r_4-r_3$ 得 $(0,0,0,-4)$，已是上三角，$D=2\cdot1\cdot1\cdot(-3)\cdot(-4)=24$。<br><b>要点</b>：造 $1$ 作主元、逐列消 $0$、最后化上三角；换行必变号、提取因子必记数，本题因子 $-(-2)=2$ 最容易漏。",
   "kp": ["determinant-calc"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "big", "n": 14,
   "stem": r"（8 分）设实数 $a,b,c$ 不全为零，$\alpha,\beta,\gamma$ 为任意实数，且 $\begin{cases}a=b\cos\gamma+c\cos\beta\\ b=c\cos\alpha+a\cos\gamma\\ c=a\cos\beta+b\cos\alpha\end{cases}$，求证：$\cos^{2}\alpha+\cos^{2}\beta+\cos^{2}\gamma+2\cos\alpha\cos\beta\cos\gamma=1$。",
   "opts": [], "ans": r"由 $(a,b,c)$ 是齐次方程组 $\begin{cases}-a+b\cos\gamma+c\cos\beta=0\\ a\cos\gamma-b+c\cos\alpha=0\\ a\cos\beta+b\cos\alpha-c=0\end{cases}$ 的非零解，得系数行列式为 $0$，展开即得恒等式。",
   "steps": r"<b>第 1 步（改写成齐次方程组）</b>：把三式移项、视 $a,b,c$ 为未知量，得 $\begin{cases}-a+b\cos\gamma+c\cos\beta=0\\ a\cos\gamma-b+c\cos\alpha=0\\ a\cos\beta+b\cos\alpha-c=0\end{cases}$，系数行列式 $D=\begin{vmatrix}-1&\cos\gamma&\cos\beta\\ \cos\gamma&-1&\cos\alpha\\ \cos\beta&\cos\alpha&-1\end{vmatrix}$。<br><b>第 2 步（用非零解）</b>：题设 $(a,b,c)\ne(0,0,0)$ 为其非零解，而 $3$ 元齐次方程组有非零解 $\iff$ 系数行列式为零，故 $D=0$。<br><b>第 3 步（按第一行展开）</b>：$D=-(1-\cos^{2}\alpha)-\cos\gamma(-\cos\gamma-\cos\alpha\cos\beta)+\cos\beta(\cos\alpha\cos\gamma+\cos^{2}\beta)=\cos^{2}\alpha+\cos^{2}\beta+\cos^{2}\gamma+2\cos\alpha\cos\beta\cos\gamma-1$。<br><b>第 4 步</b>：由 $D=0$ 即得所证恒等式。<br><b>要点</b>：见“不全为零 + 齐次等式”即想到“非零解 $\Rightarrow$ 行列式为零”；展开时交叉项出现两次故有 $2$ 倍，漏一项就证不出 $1$。",
   "kp": ["determinant-calc", "system-structure"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "big", "n": 15,
   "stem": r"（14 分）已知 $A,B$ 为 $3$ 阶矩阵，且满足矩阵方程 $2A^{-1}B=B-4E$，其中 $E$ 为 $3$ 阶单位阵。(1) 证明：矩阵 $A-2E$ 可逆；(2) 若 $B=\begin{pmatrix}1&-2&0\\1&2&0\\0&0&2\end{pmatrix}$，求矩阵 $A$。",
   "opts": [], "ans": r"(1) $(A-2E)(B-4E)=8E$，故 $A-2E$ 可逆且 $(A-2E)^{-1}=\frac18(B-4E)$；(2) $A=2E+8(B-4E)^{-1}=\begin{pmatrix}0&2&0\\-1&-1&0\\0&0&-2\end{pmatrix}$。",
   "steps": r"<b>(1) 第 1 步（去分母）</b>：$A$ 可逆，两边左乘 $A$：$2B=AB-4A$。<br><b>第 2 步（移项凑因式）</b>：$AB-2B-4A=O$，两边加 $8E$ 得 $AB-4A-2B+8E=8E$，即 $(A-2E)(B-4E)=8E$。<br><b>第 3 步（断言可逆）</b>：$(A-2E)\cdot\frac18(B-4E)=E$，故 $A-2E$ 可逆且 $(A-2E)^{-1}=\frac18(B-4E)$，同时 $B-4E$ 也可逆。<br><b>(2) 第 4 步（解出 $A$）</b>：由上式 $A-2E=8(B-4E)^{-1}$，即 $A=2E+8(B-4E)^{-1}$。<br><b>第 5 步（求逆）</b>：$B-4E=\begin{pmatrix}-3&-2&0\\1&-2&0\\0&0&-2\end{pmatrix}$，左上二阶块行列式 $(-3)(-2)-(-2)(1)=8$，逆为 $\frac18\begin{pmatrix}-2&2\\-1&-3\end{pmatrix}$；右下一阶块逆为 $-\frac12$，故 $(B-4E)^{-1}=\begin{pmatrix}-\frac14&\frac14&0\\-\frac18&-\frac38&0\\0&0&-\frac12\end{pmatrix}$。<br><b>第 6 步（回代）</b>：$A=\begin{pmatrix}2&0&0\\0&2&0\\0&0&2\end{pmatrix}+\begin{pmatrix}-2&2&0\\-1&-3&0\\0&0&-4\end{pmatrix}=\begin{pmatrix}0&2&0\\-1&-1&0\\0&0&-2\end{pmatrix}$。<br><b>要点</b>：证可逆一律“凑成 $XY=kE$”；含 $A^{-1}$ 的方程先左乘 $A$ 去分母；分块对角求逆化整为零。",
   "kp": ["proof-invertible", "inverse-matrix"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "big", "n": 16,
   "stem": r"（12 分）设有线性方程组 $\begin{cases}(1+\lambda)x_1+x_2+x_3=0\\ x_1+(1+\lambda)x_2+x_3=3\\ x_1+x_2+(1+\lambda)x_3=\lambda\end{cases}$，问 $\lambda$ 取何值时，(1) 方程组有唯一解；(2) 无解；(3) 有无穷多个解？并在有无穷多个解时求其通解。",
   "opts": [], "ans": r"(1) $\lambda\ne0$ 且 $\lambda\ne-3$ 时唯一解；(2) $\lambda=0$ 时无解；(3) $\lambda=-3$ 时有无穷多解，通解 $x=c(1,1,1)^{\mathrm T}+(-1,-2,0)^{\mathrm T}$，$c\in\mathbb R$。",
   "steps": r"<b>第 1 步（系数行列式）</b>：$A$ 的每行元素之和都是 $\lambda+3$，故 $\lambda+3$ 是一个特征值；$A=\lambda E+J$（$J$ 为全 $1$ 阵），而 $J$ 的特征值为 $3,0,0$，故 $\lvert A\rvert=(\lambda+3)\lambda^{2}$。<br><b>第 2 步（唯一解）</b>：$\lvert A\rvert\ne0$ 即 $\lambda\ne0$ 且 $\lambda\ne-3$ 时，$r(A)=r(A,b)=3$，方程组有唯一解（可用 Cramer 法则）。<br><b>第 3 步（$\lambda=0$）</b>：$(A,b)=\begin{pmatrix}1&1&1&0\\1&1&1&3\\1&1&1&0\end{pmatrix}\to\begin{pmatrix}1&1&1&0\\0&0&0&3\\0&0&0&0\end{pmatrix}$，$r(A)=1$，$r(A,b)=2$，无解。<br><b>第 4 步（$\lambda=-3$）</b>：$(A,b)=\begin{pmatrix}-2&1&1&0\\1&-2&1&3\\1&1&-2&-3\end{pmatrix}\to\begin{pmatrix}1&1&-2&-3\\0&-3&3&6\\0&0&0&0\end{pmatrix}\to\begin{pmatrix}1&1&-2&-3\\0&1&-1&-2\\0&0&0&0\end{pmatrix}$，$r(A)=r(A,b)=2\lt3$，有无穷多解。<br><b>第 5 步（写通解）</b>：同解方程组 $x_1+x_2-2x_3=-3$，$x_2-x_3=-2$；令 $x_3=c$，得 $x_2=c-2$，$x_1=-3-x_2+2x_3=c-1$，即<br>$x=c\begin{pmatrix}1\\1\\1\end{pmatrix}+\begin{pmatrix}-1\\-2\\0\end{pmatrix}$，$c\in\mathbb R$（验算：$c=0$ 时 $A x=(0,3,-3)^{\mathrm T}$ ✓，且 $(1,1,1)^{\mathrm T}$ 是导出组解 ✓）。<br><b>要点</b>：先算 $\lvert A\rvert$ 定临界值，再逐个代入增广矩阵比较 $r(A)$ 与 $r(A,b)$；通解 = 特解 + 导出组基础解系的任意组合。",
   "kp": ["system-param", "system-solve"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "big", "n": 17,
   "stem": r"（10 分）设 $\alpha_1=(1,3,2,0)^{\mathrm T},\ \alpha_2=(7,0,14,3)^{\mathrm T},\ \alpha_3=(2,-1,0,1)^{\mathrm T},\ \alpha_4=(5,1,6,2)^{\mathrm T},\ \alpha_5=(2,-1,4,1)^{\mathrm T}$，求该向量组的秩和一个极大线性无关组，且把其余向量用极大无关组线性表示。",
   "opts": [], "ans": r"秩为 $3$；$\alpha_1,\alpha_2,\alpha_3$ 是一个极大线性无关组，且 $\alpha_4=\frac23\alpha_1+\frac13\alpha_2+\alpha_3$，$\alpha_5=-\frac13\alpha_1+\frac13\alpha_2$。",
   "steps": r"<b>第 1 步（按列摆矩阵）</b>：$(\alpha_1,\cdots,\alpha_5)=\begin{pmatrix}1&7&2&5&2\\3&0&-1&1&-1\\2&14&0&6&4\\0&3&1&2&1\end{pmatrix}$。<br><b>第 2 步（只做行变换消第一列）</b>：$r_2-3r_1$、$r_3-2r_1$、$r_4/(-7)$ 后与 $r_2$ 合并，得<br>$\to\begin{pmatrix}1&7&2&5&2\\0&3&1&2&1\\0&0&-4&-4&0\\0&0&0&0&0\end{pmatrix}$（第 $2$、$4$ 行成比例，$r_4-r_2\to O$）。<br><b>第 3 步（化行最简形）</b>：$r_3\div(-4)$、$r_2\div3$、$r_1-7r_2$，再用 $r_3$ 消 $r_1,r_2$ 的第三元，得<br>$\to\begin{pmatrix}1&0&0&\frac23&-\frac13\\0&1&0&\frac13&\frac13\\0&0&1&1&0\\0&0&0&0&0\end{pmatrix}$。<br><b>第 4 步（读结论）</b>：非零行 $3$ 行，秩为 $3$；主元在第 $1,2,3$ 列，故 $\alpha_1,\alpha_2,\alpha_3$ 为极大无关组；第 $4$ 列 $(2/3,1/3,1,0)^{\mathrm T}$ 给出 $\alpha_4=\frac23\alpha_1+\frac13\alpha_2+\alpha_3$，第 $5$ 列 $(-1/3,1/3,0,0)^{\mathrm T}$ 给出 $\alpha_5=-\frac13\alpha_1+\frac13\alpha_2$。<br><b>验算</b>：$\frac23(1,3,2,0)^{\mathrm T}+\frac13(7,0,14,3)^{\mathrm T}+(2,-1,0,1)^{\mathrm T}=(5,1,6,2)^{\mathrm T}=\alpha_4$ ✓；$-\frac13(1,3,2,0)^{\mathrm T}+\frac13(7,0,14,3)^{\mathrm T}=(2,-1,4,1)^{\mathrm T}=\alpha_5$ ✓。<br><b>要点</b>：向量按<b>列</b>摆，只许行变换；行最简形中“非主元列为各主元列的系数”，直接读出表示式。",
   "kp": ["vector-max", "vector-represent", "rank-basic"]},

  {"y": "2016-17-1", "paper": "甲A", "t": "big", "n": 18,
   "stem": r"（12 分）将矩阵 $A=\begin{pmatrix}4&6&0\\-3&-5&0\\-3&-6&1\end{pmatrix}$ 对角化，并以此计算 $A^{100}$。",
   "opts": [], "ans": r"$\lambda_1=\lambda_2=1$（特征向量 $k_1(-2,1,0)^{\mathrm T}+k_2(0,0,1)^{\mathrm T}$），$\lambda_3=-2$（特征向量 $k(-1,1,1)^{\mathrm T}$，$k\ne0$）；取 $P=\begin{pmatrix}-2&0&-1\\1&0&1\\0&1&1\end{pmatrix}$，$P^{-1}AP=\mathrm{diag}(1,1,-2)$，$A^{100}=\begin{pmatrix}-2^{100}+2&-2^{101}+2&0\\2^{100}-1&2^{101}-1&0\\2^{100}-1&2^{101}-2&1\end{pmatrix}$。",
   "steps": r"<b>第 1 步（特征值）</b>：$\lvert A-\lambda E\rvert=\begin{vmatrix}4-\lambda&6&0\\-3&-5-\lambda&0\\-3&-6&1-\lambda\end{vmatrix}=(1-\lambda)\big[(4-\lambda)(-5-\lambda)+18\big]=(1-\lambda)(\lambda^{2}+\lambda-2)=-(\lambda-1)^{2}(\lambda+2)$，故 $\lambda_1=\lambda_2=1,\ \lambda_3=-2$。<br><b>第 2 步（$\lambda=1$ 的特征向量）</b>：$A-E=\begin{pmatrix}3&6&0\\-3&-6&0\\-3&-6&0\end{pmatrix}\to\begin{pmatrix}1&2&0\\0&0&0\\0&0&0\end{pmatrix}$，得 $x_1=-2x_2$，$x_3$ 任意，基础解系 $\xi_1=(-2,1,0)^{\mathrm T},\ \xi_2=(0,0,1)^{\mathrm T}$（两个，几何重数 $=$ 代数重数 $2$）。<br><b>第 3 步（$\lambda=-2$ 的特征向量）</b>：$A+2E=\begin{pmatrix}6&6&0\\-3&-3&0\\-3&-6&3\end{pmatrix}\to\begin{pmatrix}1&1&0\\0&-3&3\\0&0&0\end{pmatrix}$，得 $x_1=-x_2,\ x_3=x_2$，基础解系 $\xi_3=(-1,1,1)^{\mathrm T}$。<br><b>第 4 步（可对角化）</b>：$P=(\xi_1,\xi_2,\xi_3)=\begin{pmatrix}-2&0&-1\\1&0&1\\0&1&1\end{pmatrix}$，$\lvert P\rvert=1\ne0$，故 $A$ 可对角化，$P^{-1}AP=\Lambda=\mathrm{diag}(1,1,-2)$。<br><b>第 5 步（求 $P^{-1}$）</b>：$P^{-1}=\begin{pmatrix}-1&-1&0\\-1&-2&1\\1&2&0\end{pmatrix}$。<br><b>第 6 步（算 $A^{100}$）</b>：记 $t=2^{100}$（因 $(-2)^{100}=2^{100}$），则 $A^{100}=P\mathrm{diag}(1,1,t)P^{-1}=\begin{pmatrix}2-t&2-2t&0\\t-1&2t-1&0\\t-1&2t-2&1\end{pmatrix}$，即<br>$A^{100}=\begin{pmatrix}-2^{100}+2&-2^{101}+2&0\\2^{100}-1&2^{101}-1&0\\2^{100}-1&2^{101}-2&1\end{pmatrix}$。<br><b>验算</b>：把指数换成 $1$（$t=-2$）时上式给出 $A$ 本身 $\begin{pmatrix}4&6&0\\-3&-5&0\\-3&-6&1\end{pmatrix}$ ✓。<br><b>要点</b>：$A^{n}=P\Lambda^{n}P^{-1}$，$P$ 的列序与 $\Lambda$ 对角元必须对应；重特征值要单独检查几何重数，凑够 $n$ 个无关特征向量才能对角化。",
   "kp": ["eigenvalue", "diagonalize", "matrix-power"]},
]
