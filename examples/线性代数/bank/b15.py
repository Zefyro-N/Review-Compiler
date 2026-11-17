# -*- coding: utf-8 -*-
r"""安徽工业大学 2012-2013 学年第二学期 线性代数 期末考试题（甲 A 卷，2013-05-21）。
题面据 q_2012-13A.txt 录入（双栏扫描件，公式被拆散、竖线/不等号丢失处已按答案卷还原），
答案与步骤依 ans_2012-13A.txt 整理，数值均用 python3(Fraction) 独立复算过。
题序按卷面：一、填空题 5 题；二、单项选择题 6 题；三、计算与证明题 6 题（共 56 分）。"""

QS = [
  # ---------------- 一、填空题（5×4=20 分） ----------------
  {"y": r"2012-13", "paper": r"甲A", "t": r"fill", "n": 1,
   "stem": r"已知三阶分块矩阵 $A=(\alpha,\ \beta,\ \gamma)$ 的行列式 $\lvert A\rvert=a$，分块矩阵 $B=(\alpha+\beta,\ \beta+\gamma,\ \gamma+\alpha)$ 的行列式 $\lvert B\rvert=$ ______。",
   "opts": [], "ans": r"$2a$",
   "steps": r"<b>第 1 步（写成矩阵乘积）</b>：按列分块的矩阵做“列的组合”等于右乘一个数字矩阵。$B$ 的第 1 列是 $\alpha+\beta$，在基 $\alpha,\beta,\gamma$ 下的坐标是 $(1,1,0)^{\mathrm T}$；第 2 列 $\beta+\gamma$ 的坐标是 $(0,1,1)^{\mathrm T}$；第 3 列 $\gamma+\alpha$ 的坐标是 $(1,0,1)^{\mathrm T}$。故 $B=AP$，其中 $P=\begin{pmatrix}1&0&1\\1&1&0\\0&1&1\end{pmatrix}$。<br><b>第 2 步（算 $\lvert P\rvert$）</b>：按第 1 行展开，$\lvert P\rvert=1\cdot(1\cdot1-0\cdot1)-0\cdot(1\cdot1-0\cdot0)+1\cdot(1\cdot1-1\cdot0)=1+1=2$。<br><b>第 3 步（用乘积法则）</b>：$\lvert B\rvert=\lvert AP\rvert=\lvert A\rvert\lvert P\rvert=2a$。<br>数值复核：取 $\alpha=(1,2,0)^{\mathrm T},\ \beta=(0,1,3)^{\mathrm T},\ \gamma=(2,1,5)^{\mathrm T}$，算得 $\lvert A\rvert=14,\ \lvert B\rvert=28=2\lvert A\rvert$ ✓。<br><b>要点</b>：分块（列）矩阵的线性组合 $\Rightarrow$ 右乘坐标矩阵，$\lvert AP\rvert=\lvert A\rvert\lvert P\rvert$；系数阵 $P$ 的行列式为 $2$，所以答案带因子 2。",
   "kp": [r"block-matrix", r"determinant-prop"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"fill", "n": 2,
   "stem": r"全排列 $n\,(n-1)\,(n-2)\cdots3\,2\,1$ 的逆序数为 ______。",
   "opts": [], "ans": r"$\dfrac{n(n-1)}{2}$",
   "steps": r"<b>第 1 步（认清排列结构）</b>：这是完全反序的排列 $n,n-1,\cdots,2,1$，前面的数总比后面的数大。<br><b>第 2 步（数逆序对）</b>：任取两个位置 $i\lt j$，位置 $i$ 上的数是 $n-i+1$，位置 $j$ 上的数是 $n-j+1$，由 $i\lt j$ 得 $n-i+1\gt n-j+1$，故这一对数必然构成一个逆序。反之不同的位置对给出不同的逆序对。所以逆序对数 $=$ 从 $n$ 个位置中任取 2 个的组合数 $\tau=\binom{n}{2}=\dfrac{n(n-1)}{2}$。<br><b>第 3 步（复核）</b>：$n=1,2,3,4,5$ 时逐个枚举得 $0,1,3,6,10$，与 $\frac{n(n-1)}{2}$ 一致 ✓（本题若取 $n=4$，则为 $6$，是偶排列，符号 $(-1)^{6}=1$）。<br><b>要点</b>：逆序数即“逆序对”的个数，反序排列的逆序数最大，为 $\frac{n(n-1)}{2}$；它决定行列式定义中该项的符号。",
   "kp": [r"determinant-calc"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"fill", "n": 3,
   "stem": r"已知矩阵 $A=\begin{pmatrix}1&2&5\\2&a&7\\1&3&2\end{pmatrix}$，$B=\begin{pmatrix}1&0&4\\0&2&3\\6&0&5\end{pmatrix}$，且 $r(AB)=2$，则 $a=$ ______。",
   "opts": [], "ans": r"$5$",
   "steps": r"<b>第 1 步（判断 $B$ 是否可逆）</b>：按第 2 行展开 $\lvert B\rvert=0\cdot(\cdots)+2\cdot(1\cdot5-4\cdot6)-3\cdot(1\cdot0-0\cdot6)=2\cdot(-19)-0=-38\ne0$。<br><b>第 2 步（用秩的乘法不等式）</b>：$B$ 可逆时右乘可逆矩阵相当于做一串初等变换，不改变秩，故 $r(AB)=r(A)$，于是 $r(A)=2$，即 $\lvert A\rvert=0$。<br><b>第 3 步（算 $\lvert A\rvert$ 解方程）</b>：$\lvert A\rvert=\begin{vmatrix}1&2&5\\2&a&7\\1&3&2\end{vmatrix}=1\cdot(2a-21)-2\cdot(4-7)+5\cdot(6-a)=2a-21+6+30-5a=-3a+15$。令 $-3a+15=0$ 得 $a=5$。<br><b>第 4 步（复核）</b>：$a=5$ 时 $A$ 的第 2、3 行线性无关、$\lvert A\rvert=0$，故 $r(A)=2$，从而 $r(AB)=2$ ✓；$a\ne5$ 时 $\lvert A\rvert\ne0$、$B$ 可逆，$r(AB)=3$ ✗。<br><b>要点</b>：先验证“右边那个矩阵”可逆（$\lvert B\rvert\ne0$），才能把 $r(AB)$ 化成 $r(A)$；否则只能用 $r(AB)\le\min\{r(A),r(B)\}$。",
   "kp": [r"rank-basic", r"matrix-op"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"fill", "n": 4,
   "stem": r"设 $A$ 是四阶矩阵，$A^{*}$ 为 $A$ 的伴随矩阵，且 $\lvert A\rvert=\frac12$，则 $\left\lvert\left(\frac13A\right)^{-1}-2A^{*}\right\rvert=$ ______。",
   "opts": [], "ans": r"$32$（即 $2^{5}$）",
   "steps": r"<b>第 1 步（数乘求逆）</b>：$\lvert A\rvert=\frac12\ne0$ 故 $A$ 可逆。由 $(kA)^{-1}=\frac1kA^{-1}$ 得 $\left(\frac13A\right)^{-1}=3A^{-1}$。<br><b>第 2 步（伴随公式）</b>：$A^{*}=\lvert A\rvert A^{-1}=\frac12A^{-1}$，故 $2A^{*}=A^{-1}$。<br><b>第 3 步（合并）</b>：$\left(\frac13A\right)^{-1}-2A^{*}=3A^{-1}-A^{-1}=2A^{-1}$。<br><b>第 4 步（取行列式）</b>：$A$ 为 4 阶，$\lvert 2A^{-1}\rvert=2^{4}\lvert A^{-1}\rvert=16\cdot\frac{1}{\lvert A\rvert}=16\cdot2=32=2^{5}$。<br><b>第 5 步（复核）</b>：取 $A=\mathrm{diag}(1,1,1,\frac12)$，$\lvert A\rvert=\frac12$，$A^{-1}=\mathrm{diag}(1,1,1,2)$，$2A^{-1}=\mathrm{diag}(2,2,2,4)$，行列式 $=2\cdot2\cdot2\cdot4=32$ ✓。<br><b>要点</b>：两个高频公式 $A^{*}=\lvert A\rvert A^{-1}$、$\lvert kA\rvert=k^{n}\lvert A\rvert$；阶数 $n=4$ 不能漏，否则会误得 $8$。",
   "kp": [r"adjugate", r"determinant-prop"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"fill", "n": 5,
   "stem": r"设矩阵 $A=(\alpha_1,\alpha_2,\alpha_3,\alpha_4)$，其中 $\alpha_2,\alpha_3,\alpha_4$ 线性无关，$\alpha_1=2\alpha_2-\alpha_3$，向量 $\beta=\alpha_1+\alpha_2+\alpha_3+\alpha_4$，则方程组 $AX=\beta$ 的通解为 ______。",
   "opts": [], "ans": r"$X=k\begin{pmatrix}1\\-2\\1\\0\end{pmatrix}+\begin{pmatrix}1\\1\\1\\1\end{pmatrix}$（$k$ 为任意常数）",
   "steps": r"<b>第 1 步（按列展开方程）</b>：设 $X=(x_1,x_2,x_3,x_4)^{\mathrm T}$，则 $AX=x_1\alpha_1+x_2\alpha_2+x_3\alpha_3+x_4\alpha_4$，右端 $\beta=\alpha_1+\alpha_2+\alpha_3+\alpha_4$。<br><b>第 2 步（用 $\alpha_1=2\alpha_2-\alpha_3$ 统一基）</b>：右端 $=(2\alpha_2-\alpha_3)+\alpha_2+\alpha_3+\alpha_4=3\alpha_2+\alpha_4$；左端 $=x_1(2\alpha_2-\alpha_3)+x_2\alpha_2+x_3\alpha_3+x_4\alpha_4=(2x_1+x_2)\alpha_2+(x_3-x_1)\alpha_3+x_4\alpha_4$。<br><b>第 3 步（比较系数）</b>：$\alpha_2,\alpha_3,\alpha_4$ 线性无关，故 $2x_1+x_2=3,\ x_3-x_1=0,\ x_4=1$。<br><b>第 4 步（写通解）</b>：$r(A)=3$（三个列向量无关，第四个可由它们表示），未知量 4 个，故有 1 个自由未知量。令 $x_1=k$，得 $X=(k,\ 3-2k,\ k,\ 1)^{\mathrm T}=k(1,-2,1,0)^{\mathrm T}+(0,3,0,1)^{\mathrm T}$；特解也可取 $(1,1,1,1)^{\mathrm T}$（$2\cdot1+1=3$ ✓，$-1+1=0$ ✓，$x_4=1$ ✓），故 $X=k(1,-2,1,0)^{\mathrm T}+(1,1,1,1)^{\mathrm T}$，与答案卷一致。<br><b>第 5 步（复核）</b>：随机取一组线性无关的 $\alpha_2,\alpha_3,\alpha_4$ 造出 $A$，代 $k=0,1,-\frac32$ 及特解形式均满足 $AX=\beta$ ✓。<br><b>要点</b>：$A$ 的列向量就是未知量的“系数”，把 $\beta$ 用列向量组表示即得方程；通解 $=$ 一个特解 $+$ 齐次通解。",
   "kp": [r"system-structure", r"vector-represent"]},

  # ---------------- 二、单项选择题（6×4=24 分） ----------------
  {"y": r"2012-13", "paper": r"甲A", "t": r"choice", "n": 1,
   "stem": r"设 $A,B,C,E$ 为同阶方阵，$E$ 为单位矩阵，若 $ABC=E$，则下列各式中正确的是（　）。",
   "opts": [r"$BAC=E$", r"$ACB=E$", r"$CAB=E$", r"$CBA=E$"],
   "ans": r"C",
   "steps": r"<b>第 1 步</b>：$ABC=E$ 说明 $AB$ 可逆，且 $(AB)^{-1}=C$。<br><b>第 2 步</b>：同阶方阵满足 $XY=E\Rightarrow YX=E$（由 $\lvert X\rvert\lvert Y\rvert=1$ 知 $X,Y$ 均可逆，左乘 $X^{-1}$ 得 $Y=X^{-1}$，故 $YX=E$）。取 $X=AB,\ Y=C$，得 $C(AB)=E$，即 $CAB=E$，故 C 正确。<br><b>第 3 步（反例排除其余）</b>：取 $A=\begin{pmatrix}1&0\\1&1\end{pmatrix},\ B=\begin{pmatrix}1&1\\0&1\end{pmatrix}$，则 $AB=\begin{pmatrix}1&1\\1&2\end{pmatrix}$，$C=(AB)^{-1}=\begin{pmatrix}2&-1\\-1&1\end{pmatrix}$，验算得 $ABC=CAB=E$，而 $BAC=\begin{pmatrix}3&-1\\1&0\end{pmatrix}$、$ACB=\begin{pmatrix}2&1\\1&1\end{pmatrix}$、$CBA=\begin{pmatrix}3&1\\-1&0\end{pmatrix}$ 均不等于 $E$ ✓（python3 复算）。<br><b>要点</b>：$ABC=E$ 只能保证“循环置换”后的乘积仍为 $E$：$ABC,\ BCA,\ CAB$；非循环的 $BAC,\ ACB,\ CBA$ 一般不成立。",
   "kp": [r"matrix-op", r"inverse-matrix"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"choice", "n": 2,
   "stem": r"设 $A,B$ 为 $n$ 阶方阵，满足 $AB=O$，且 $B\ne O$，则必有（　）。",
   "opts": [r"$\lvert A\rvert=0$", r"$B\ne O$", r"$B^{*}=O$", r"$(A+B)^{2}=A^{2}+B^{2}$"],
   "ans": r"A",
   "steps": r"<b>关键</b>：$B\ne O$ 说明 $B$ 至少有一列 $\beta\ne0$，由 $AB=O$ 得 $A\beta=0$，即 $Ax=0$ 有非零解，所以 $A$ 不可逆，$\lvert A\rvert=0$，A 正确。<br><b>逐项排除</b>：B 就是题设条件（扫描件上写成 $B$ 与 $0$ 之间带符号，原意即 $B\ne O$），属送分项，不是“必有”的推理结论；C 不一定成立，例如 $A=O,\ B=E$ 时 $AB=O$、$B\ne O$，但 $B^{*}=E\ne O$；D 不一定成立，因为 $(A+B)^{2}=A^{2}+AB+BA+B^{2}=A^{2}+BA+B^{2}$，只有 $BA=O$ 时才等于 $A^{2}+B^{2}$，反例：$A=\begin{pmatrix}0&1\\0&0\end{pmatrix},\ B=\begin{pmatrix}1&0\\0&0\end{pmatrix}$，$AB=O$、$B\ne O$，而 $BA=\begin{pmatrix}0&1\\0&0\end{pmatrix}\ne O$（python3 复算）。<br><b>要点</b>：$AB=O$ 的几何含义是“$B$ 的每一列都是 $Ax=0$ 的解”；$B\ne O$ 只保证有非零解，从而推出 $\lvert A\rvert=0$，但推不出 $A=O$，也推不出 $B^{*}=O$。",
   "kp": [r"matrix-op", r"determinant-prop"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"choice", "n": 3,
   "stem": r"设 $A$ 为 $n$ 阶方阵，则 $\lvert A\rvert=0$ 的必要条件是（　）。",
   "opts": [r"$A$ 中必有一行（或一列）元素全为零",
            r"$A$ 中必有两行元素成比例",
            r"$A$ 中必有一行是其余各行的线性组合",
            r"$A$ 中任何一行是其余各行的线性组合"],
   "ans": r"C",
   "steps": r"<b>正解分析</b>：$\lvert A\rvert=0\iff r(A)\lt n\iff A$ 的行向量组线性相关，即存在不全为零的数 $k_1,\cdots,k_n$ 使 $k_1r_1+\cdots+k_nr_n=0$。设 $k_i\ne0$，则 $r_i=-\frac{1}{k_i}\sum_{j\ne i}k_jr_j$，即至少有一行是其余各行的线性组合，C 是必要条件 ✓。<br><b>排除 A、B（只是充分条件）</b>：反例 $\begin{vmatrix}1&1&1\\1&2&3\\2&3&4\end{vmatrix}$，第 3 行 $=$ 第 1 行 $+$ 第 2 行，故行列式为 0，但没有全零行，也没有两行成比例，所以 A、B 都不是必要条件。<br><b>排除 D（条件过强）</b>：仍取上例，第 1 行不能由第 2、3 行线性表示，故“任何一行都能被其余行表示”并不必然成立；它等价于 $r(A)\le n-2$。<br><b>要点</b>：$\lvert A\rvert=0\iff$ 行（列）组线性相关 $\iff$ 存在某一行是其余各行的线性组合；“某行全零”“两行成比例”都只是它的特例，只能作充分条件。",
   "kp": [r"determinant-prop", r"vector-dep"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"choice", "n": 4,
   "stem": r"设矩阵 $A$ 的秩为 $r$，下列说法正确的是（　）。",
   "opts": [r"矩阵 $A$ 的所有 $r$ 阶子式都为零",
            r"矩阵 $A$ 的所有 $r+1$ 阶子式都为零",
            r"矩阵 $A$ 至少有一个 $r$ 阶子式为零",
            r"矩阵 $A$ 至少有一个 $r+1$ 阶子式不为零"],
   "ans": r"B",
   "steps": r"<b>回到定义</b>：$r(A)=r$ 指“$A$ 中存在一个 $r$ 阶子式不为零，而所有 $r+1$ 阶（及更高阶）子式全为零”。这是“最高阶非零子式的阶数为 $r$”的等价说法。<br><b>逐项判断</b>：A 与定义相反（应当是存在非零的 $r$ 阶子式），错；B 正是定义的“高阶子式全为零”部分，必要且正确 ✓；C 太弱，“至少有一个 $r$ 阶子式为零”在任何秩小于 $r$ 方向的矩阵上都可能成立，而秩为 $r$ 时应是“至少有一个 $r$ 阶子式<b>不为</b>零”，错；D 若有一个 $r+1$ 阶子式非零，则 $r(A)\ge r+1$，与 $r(A)=r$ 矛盾，错。<br><b>验证</b>：取 $A=\begin{pmatrix}1&0\\0&0\end{pmatrix}$，$r=1$：存在 1 阶非零子式（如元素 1），2 阶子式全为 0（只有一个，值为 0），与 B 一致 ✓。<br><b>要点</b>：牢记“秩 $=$ 最高阶非零子式的阶数”，做题时注意“存在”与“所有”的搭配方向，A、C、D 都是把量词或阶数写反。",
   "kp": [r"rank-basic"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"choice", "n": 5,
   "stem": r"已知 $\xi_1,\xi_2,\xi_3$ 是线性方程组 $Ax=0$ 的基础解系，则下列向量组中也是 $Ax=0$ 的基础解系的是（　）。",
   "opts": [r"$\xi_1-\xi_2,\ \xi_2-\xi_3,\ \xi_3-\xi_1$",
            r"$\xi_1+\xi_2,\ \xi_2+\xi_3,\ \xi_3+\xi_1$",
            r"$\xi_1+\xi_2-\xi_3,\ \xi_1+2\xi_2+\xi_3,\ 3\xi_2+2\xi_1$",
            r"$\xi_1+\xi_2,\ \xi_2-\xi_3,\ \xi_3+\xi_1$"],
   "ans": r"B",
   "steps": r"<b>判据</b>：$\xi_1,\xi_2,\xi_3$ 是基础解系，说明解空间维数 $n-r(A)=3$。新向量组仍为基础解系 $\iff$ 它与原组等价 $\iff$ 个数仍为 3 且线性无关 $\iff$ 系数矩阵可逆。<br><b>A</b>：$(\xi_1-\xi_2)+(\xi_2-\xi_3)+(\xi_3-\xi_1)=0$，相关；系数阵行列式 $\begin{vmatrix}1&0&-1\\-1&1&0\\0&-1&1\end{vmatrix}=0$ ✗。<br><b>B</b>：系数阵 $\begin{pmatrix}1&0&1\\1&1&0\\0&1&1\end{pmatrix}$，$\lvert K\rvert=1\cdot(1\cdot1-0\cdot1)+0+1\cdot(1\cdot1-1\cdot0)=2\ne0$，故三向量线性无关，且都是 $Ax=0$ 的解，个数等于 $n-r(A)=3$，是基础解系 ✓。<br><b>C</b>：系数阵 $\begin{pmatrix}1&1&2\\1&2&3\\-1&1&0\end{pmatrix}$，$\lvert K\rvert=0$，相关 ✗。<br><b>D</b>：系数阵 $\begin{pmatrix}1&0&1\\1&1&0\\0&-1&1\end{pmatrix}$，$\lvert K\rvert=0$，相关 ✗。<br>四个行列式均经 python3 复算（依次为 $0,2,0,0$）。<br><b>要点</b>：判断“是否仍是基础解系”只需两步——个数是否恰为 $n-r(A)$、新向量组是否线性无关（用系数阵的行列式或秩判断）。",
   "kp": [r"system-structure"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"choice", "n": 6,
   "stem": r"如果（　），则矩阵 $A$ 与矩阵 $B$ 相似。",
   "opts": [r"$A=B$", r"$r(A)=r(B)$", r"$A$ 与 $B$ 有相同的特征多项式", r"$n$ 阶矩阵 $A$ 与 $B$ 有相同的特征值且 $n$ 个特征值各不相同"],
   "ans": r"D",
   "steps": r"<b>判据</b>：$A\sim B\iff$ 存在可逆矩阵 $P$ 使 $P^{-1}AP=B\iff A,B$ 是同一个线性变换在不同基下的矩阵。<br><b>D 正确</b>：若 $A$ 的 $n$ 个特征值互不相同，则 $A$ 可对角化，$A\sim\mathrm{diag}(\lambda_1,\cdots,\lambda_n)$；$B$ 的特征值与之相同也互不相同，同样 $B\sim\mathrm{diag}(\lambda_1,\cdots,\lambda_n)$，由相似的传递性得 $A\sim B$ ✓。<br><b>B 错</b>：$r(A)=r(B)$ 只说明相抵（等价），如 $E_2$ 与 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ 秩都是 2，却不相似（后者不可对角化）。<br><b>C 错</b>：特征多项式相同也不够，同样取 $E_2$ 与 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$，特征多项式都是 $(\lambda-1)^{2}$，但 $E_2$ 只与自身相似。<br><b>A 需注意</b>：扫描件上此选项只余 $A=B$，属退化情形（$P=E$），命题本意是问“一般条件下”相似，故按答案卷取 D；此处题面文字建议复核。<br><b>要点</b>：相似的必要条件有“同特征多项式、同行列式、同秩、同迹”，但都不充分；“$n$ 个特征值互异”是最常用的充分条件。",
   "kp": [r"similar", r"eigen-prop"]},

  # ---------------- 三、计算与证明题（共 56 分） ----------------
  {"y": r"2012-13", "paper": r"甲A", "t": r"big", "n": 1,
   "stem": r"（6 分）设 $f(x)=\begin{vmatrix}x&1&2&3\\3&x&1&2\\2&3&x&1\\1&2&3&x\end{vmatrix}$，求 $f(4)$。",
   "opts": [], "ans": r"$f(4)=160$",
   "steps": r"<b>第 1 步（造公因子）</b>：这个行列式每一行元素之和都等于 $x+6$（如第 1 行 $x+1+2+3$）。把第 2、3、4 列都加到第 1 列，则第 1 列全为 $x+6$，提出公因子：$f(x)=(x+6)\begin{vmatrix}1&1&2&3\\1&x&1&2\\1&3&x&1\\1&2&3&x\end{vmatrix}$。<br><b>第 2 步（造零降阶）</b>：作 $r_2-r_1,\ r_3-r_1,\ r_4-r_1$，第 1 列只剩 $(1,0,0,0)^{\mathrm T}$，按第 1 列展开：$f(x)=(x+6)\begin{vmatrix}x-1&-1&-1\\2&x-2&-2\\1&1&x-3\end{vmatrix}$。<br><b>第 3 步（算 3 阶行列式）</b>：按第 1 行展开，得 $(x-1)\left[(x-2)(x-3)+2\right]+\left[2(x-3)+2\right]-\left[2-(x-2)\right]=(x-1)(x^{2}-5x+8)+(2x-4)-(4-x)=x^{3}-6x^{2}+13x-8+3x-8=x^{3}-6x^{2}+16x-16$。故 $f(x)=(x+6)(x^{3}-6x^{2}+16x-16)$。<br><b>第 4 步（代入）</b>：$f(4)=10\cdot(64-96+64-16)=10\cdot16=160$。<br><b>复核</b>：用 python3(Fraction) 按定义直接展开，得 $f(-6)=0,\ f(0)=-96,\ f(2)=0,\ f(3)=45,\ f(4)=160$，与因式分解式逐点吻合 ✓。<br><b>要点</b>：“行和相等”的循环型行列式，先把各列加到第 1 列提公因子再降阶；本题只求 $f(4)$，不必把三次式因式分解到底。",
   "kp": [r"determinant-calc", r"determinant-prop"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"big", "n": 2,
   "stem": r"（10 分）设 $n$ 阶矩阵 $A$ 满足 $A^{2}+2A-3E=O$。(1) 证明 $A+2E,\ A+4E$ 可逆，并求它们的逆；(2) 当 $A\ne E$ 时，判断 $A+3E$ 是否可逆，并说明理由。",
   "opts": [], "ans": r"(1) $A+2E$ 可逆，$(A+2E)^{-1}=\frac{1}{3}A$；$A+4E$ 可逆，$(A+4E)^{-1}=-\frac{1}{5}(A-2E)$；(2) $A+3E$ 不可逆",
   "steps": r"<b>(1) 关于 $A+2E$</b>：由已知式得 $A^{2}+2A=3E$，即 $A(A+2E)=3E$，两边除以 3：$\left(\frac13A\right)(A+2E)=E$。由“$XY=E\Rightarrow X$ 可逆且 $X^{-1}=Y$”，$A+2E$ 可逆，且 $(A+2E)^{-1}=\frac13A$。<br><b>(1) 关于 $A+4E$</b>：把已知式改写成含 $A+4E$、$A-2E$ 的形式：$(A+4E)(A-2E)=A^{2}+2A-8E=3E-8E=-5E$。两边除以 $-5$：$\left[-\frac15(A-2E)\right](A+4E)=E$，故 $A+4E$ 可逆，$(A+4E)^{-1}=-\frac15(A-2E)=\frac15(2E-A)$。<br><b>(2) 判断 $A+3E$</b>：因式分解 $A^{2}+2A-3E=(A+3E)(A-E)=O$。当 $A\ne E$ 时 $A-E\ne O$，取 $A-E$ 的某个非零列 $X$，则 $X\ne0$ 且 $(A+3E)X=(A+3E)(A-E)$ 的第 $j$ 列 $=0$，即 $(A+3E)X=0$ 有非零解，故 $\lvert A+3E\rvert=0$，$A+3E$ 不可逆。<br>（另法：$A$ 满足的方程有互异根 $1,-3$，故 $A$ 可对角化，特征值只取 $1$ 或 $-3$；$A\ne E$ 说明有特征值 $-3$，于是 $A+3E$ 有零特征值，不可逆。）<br><b>复核</b>：取 $A=\mathrm{diag}(1,-3,1)$，验证 $A(A+2E)=3E$、$(A+4E)(A-2E)=-5E$、$(A+3E)(A-E)=O$、$\lvert A+3E\rvert=0$ 均成立 ✓。<br><b>要点</b>：证“某矩阵可逆”一律凑成 $(\cdot)(\cdot)=kE$（$k\ne0$）再把系数并提出；$XY=O$ 且 $X\ne O$（或 $Y\ne O$）意味着 $Y$（或 $X$）不可逆，这是“零因子”的典型用法。",
   "kp": [r"proof-invertible"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"big", "n": 3,
   "stem": r"（8 分）已知向量组 $\alpha_1=(1,2,1,2)^{\mathrm T},\ \alpha_2=(1,0,3,1)^{\mathrm T},\ \alpha_3=(2,-1,0,1)^{\mathrm T},\ \alpha_4=(2,1,-2,2)^{\mathrm T},\ \alpha_5=(2,2,4,3)^{\mathrm T}$，求此向量组的一个极大线性无关组，并把其余向量分别用该极大无关组线性表示。",
   "opts": [], "ans": r"$r=3$，$\alpha_1,\alpha_2,\alpha_3$ 是一个极大无关组；$\alpha_4=\alpha_1-\alpha_2+\alpha_3$，$\alpha_5=\alpha_1+\alpha_2$",
   "steps": r"<b>第 1 步（按列摆矩阵）</b>：$A=(\alpha_1,\alpha_2,\alpha_3,\alpha_4,\alpha_5)=\begin{pmatrix}1&1&2&2&2\\2&0&-1&1&2\\1&3&0&-2&4\\2&1&1&2&3\end{pmatrix}$。<br><b>第 2 步（只做行变换，消第 1 列）</b>：$r_2-2r_1,\ r_3-r_1,\ r_4-2r_1$，并把第 4 行换到第 2 行：$\begin{pmatrix}1&1&2&2&2\\0&-1&-3&-2&-1\\0&-2&-5&-3&-2\\0&2&-2&-4&2\end{pmatrix}$。<br><b>第 3 步（消第 2、3 列）</b>：$r_3-2r_2,\ r_4+2r_2$ 得 $\begin{pmatrix}1&1&2&2&2\\0&-1&-3&-2&-1\\0&0&1&1&0\\0&0&-8&-8&0\end{pmatrix}$，再 $r_4+8r_3$ 得全零行；$r_2-3r_3$ 后乘 $-1$，$r_1-2r_3$ 再减 $r_2$，化为最简形 $\begin{pmatrix}1&0&0&1&1\\0&1&0&-1&1\\0&0&1&1&0\\0&0&0&0&0\end{pmatrix}$。<br><b>第 4 步（读结论）</b>：非零行 3 行，故 $r=3$；主元位于第 1、2、3 列，故 $\alpha_1,\alpha_2,\alpha_3$ 是一个极大线性无关组。最简形第 4 列为 $(1,-1,1,0)^{\mathrm T}$，故 $\alpha_4=\alpha_1-\alpha_2+\alpha_3$；第 5 列为 $(1,1,0,0)^{\mathrm T}$，故 $\alpha_5=\alpha_1+\alpha_2$。<br><b>复核</b>：python3 复算 $r=3$，且 $\alpha_1-\alpha_2+\alpha_3=(2,1,-2,2)^{\mathrm T}=\alpha_4$、$\alpha_1+\alpha_2=(2,2,4,3)^{\mathrm T}=\alpha_5$ ✓。题面 $\alpha_4$ 的数字在扫描件上残缺，此处按答案卷的矩阵与上述关系反推为 $(2,1,-2,2)^{\mathrm T}$。<br><b>要点</b>：向量必须<b>按列</b>摆放，且只能作行变换（列变换会改变列之间的线性关系）；最简形中非主元列的坐标就是该向量用极大无关组表示的系数。",
   "kp": [r"vector-max", r"vector-represent", r"rank-basic"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"big", "n": 4,
   "stem": r"（10 分）已知矩阵 $A=\begin{pmatrix}1&0&0\\0&k&1\\1&-1&1\end{pmatrix}$。(1) $k$ 取何值时矩阵 $A$ 可逆；(2) 若矩阵 $A$ 可逆，求其逆。",
   "opts": [], "ans": r"(1) $k\ne-1$ 时 $A$ 可逆；(2) $A^{-1}=\dfrac{1}{1+k}\begin{pmatrix}1+k&0&0\\1&1&-1\\-k&1&k\end{pmatrix}$",
   "steps": r"<b>(1)</b> 按第 1 行展开：$\lvert A\rvert=1\cdot\begin{vmatrix}k&1\\-1&1\end{vmatrix}-0+0=k+1$。故当 $k+1\ne0$ 即 $k\ne-1$ 时 $\lvert A\rvert\ne0$，$A$ 可逆；$k=-1$ 时 $A$ 不可逆。<br><b>(2) 用 $(A\mid E)$ 行变换</b>：$\left(\begin{array}{ccc|ccc}1&0&0&1&0&0\\0&k&1&0&1&0\\1&-1&1&0&0&1\end{array}\right)\xrightarrow{r_3-r_1}\left(\begin{array}{ccc|ccc}1&0&0&1&0&0\\0&k&1&0&1&0\\0&-1&1&-1&0&1\end{array}\right)$。<br>交换第 2、3 行，再 $r_3+k r_2$：$\left(\begin{array}{ccc|ccc}1&0&0&1&0&0\\0&-1&1&-1&0&1\\0&0&1+k&-k&1&k\end{array}\right)$。<br>第 3 行除以 $1+k$ 得 $(0,0,1\mid-\frac{k}{1+k},\frac{1}{1+k},\frac{k}{1+k})$；$r_2-r_3$ 后乘 $-1$ 得 $(0,1,0\mid\frac{1}{1+k},\frac{1}{1+k},-\frac{1}{1+k})$。<br>于是 $A^{-1}=\begin{pmatrix}1&0&0\\ \frac{1}{1+k}&\frac{1}{1+k}&-\frac{1}{1+k}\\ -\frac{k}{1+k}&\frac{1}{1+k}&\frac{k}{1+k}\end{pmatrix}=\dfrac{1}{1+k}\begin{pmatrix}1+k&0&0\\1&1&-1\\-k&1&k\end{pmatrix}$。<br><b>验算</b>：取 $k=2$，$A^{-1}=\frac13\begin{pmatrix}3&0&0\\1&1&-1\\-2&1&2\end{pmatrix}$，逐元素乘得 $AA^{-1}=E$ ✓；$k=0,-3$ 同样成立（python3(Fraction) 复算）。<br><b>要点</b>：含参数求逆用 $(A\mid E)$ 行变换最顺，因为分母 $1+k$ 自然暴露可逆条件；做完必须验算 $AA^{-1}=E$。",
   "kp": [r"inverse-matrix", r"elementary"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"big", "n": 5,
   "stem": r"（10 分）线性方程组 $Ax=\beta_1+k\beta_2$，其中 $A=\begin{pmatrix}1&1&-1\\-1&-2&1\\1&-1&-1\end{pmatrix}$，$\beta_1=\begin{pmatrix}2\\1\\3\end{pmatrix}$，$\beta_2=\begin{pmatrix}1\\3\\-1\end{pmatrix}$。讨论 $k$ 为何值时，方程组无解、有解，若有解，求其通解。",
   "opts": [], "ans": r"$k\ne-\frac12$ 时方程组无解；$k=-\frac12$ 时方程组有无穷多解，$x=\begin{pmatrix}\frac52\\-1\\0\end{pmatrix}+c\begin{pmatrix}1\\0\\1\end{pmatrix}$（$c$ 为任意常数）",
   "steps": r"<b>第 1 步（写增广矩阵）</b>：右端 $\beta_1+k\beta_2=(2+k,\ 1+3k,\ 3-k)^{\mathrm T}$，故 $(A\mid\beta)=\left(\begin{array}{ccc|c}1&1&-1&2+k\\-1&-2&1&1+3k\\1&-1&-1&3-k\end{array}\right)$。<br><b>第 2 步（行变换）</b>：$r_2+r_1,\ r_3-r_1$ 得 $\left(\begin{array}{ccc|c}1&1&-1&2+k\\0&-1&0&3+4k\\0&-2&0&1-2k\end{array}\right)$；$r_2\times(-1)$，再 $r_3+2r_2$、$r_1-r_2$，得 $\left(\begin{array}{ccc|c}1&0&-1&5+5k\\0&1&0&-3-4k\\0&0&0&-5-10k\end{array}\right)$。<br><b>第 3 步（判解）</b>：$\lvert A\rvert=0$ 且 $r(A)=2$（前两行无关）。① 若 $-5-10k\ne0$，即 $k\ne-\frac12$，则 $r(A\mid\beta)=3\gt2=r(A)$，方程组<b>无解</b>；② 若 $-5-10k=0$，即 $k=-\frac12$，则 $r(A)=r(A\mid\beta)=2\lt3$，方程组<b>有无穷多解</b>。<br><b>第 4 步（求通解）</b>：$k=-\frac12$ 时同解方程组为 $x_1=x_3+5+5k=x_3+\frac52$，$x_2=-3-4k=-1$，$x_3$ 自由。令 $x_3=c$，得 $x=\begin{pmatrix}\frac52\\-1\\0\end{pmatrix}+c\begin{pmatrix}1\\0\\1\end{pmatrix}$。<br><b>复核</b>：$k=-\frac12$ 时右端为 $(\frac32,-\frac12,\frac72)^{\mathrm T}$，代入 $x=(\frac52,-1,0)^{\mathrm T}$ 及 $c=5$ 的特解均满足方程 ✓（python3 复算）；$k=0,1,-1,2$ 时增广矩阵不相容 ✓；$r(A)=2$ 与 $k$ 无关。<br><b>要点</b>：含参数方程组先化行阶梯，再比较 $r(A)$ 与 $r(A\mid\beta)$：不相等则无解，相等且等于未知量个数则唯一解，相等且小于未知量个数则无穷多解。",
   "kp": [r"system-param", r"system-solve"]},

  {"y": r"2012-13", "paper": r"甲A", "t": r"big", "n": 6,
   "stem": r"（12 分）已知矩阵 $A=\begin{pmatrix}2&0&1\\3&1&x\\4&0&5\end{pmatrix}$。(1) 求 $A$ 的特征值；(2) 若 $A$ 可对角化，求 $x$；(3) 若 $A$ 可对角化，求一个可逆矩阵 $P$ 使得 $P^{-1}AP=\Lambda$。",
   "opts": [], "ans": r"(1) $\lambda_1=\lambda_2=1,\ \lambda_3=6$；(2) $x=3$；(3) $P=\begin{pmatrix}1&0&1\\0&1&3\\-1&0&4\end{pmatrix}$，$P^{-1}AP=\mathrm{diag}(1,1,6)$",
   "steps": r"<b>(1) 特征值</b>：$\lvert\lambda E-A\rvert=\begin{vmatrix}\lambda-2&0&-1\\-3&\lambda-1&-x\\-4&0&\lambda-5\end{vmatrix}$。第 2 列只有 $(\lambda-1)$ 一个非零元，按第 2 列展开：$=(\lambda-1)\begin{vmatrix}\lambda-2&-1\\-4&\lambda-5\end{vmatrix}=(\lambda-1)\left[(\lambda-2)(\lambda-5)-4\right]=(\lambda-1)(\lambda^{2}-7\lambda+6)=(\lambda-1)^{2}(\lambda-6)$。故 $\lambda_1=\lambda_2=1,\ \lambda_3=6$，与 $x$ 无关。<br><b>(2) 可对角化的条件</b>：$\lambda=1$ 是二重根，$A$ 可对角化要求其几何重数也为 2，即 $3-r(E-A)=2$，即 $r(E-A)=1$。而 $E-A=\begin{pmatrix}-1&0&-1\\-3&0&-x\\-4&0&-4\end{pmatrix}$，第 1、3 行成比例，秩至多 2；$r(E-A)=1$ 要求 $(-3,0,-x)$ 与 $(-1,0,-1)$ 成比例，故 $x=3$（此时 $r_2-3r_1=(0,0,0)$，$r_3-4r_1=(0,0,0)$）。<br><b>(3) 求 $P$</b>：$x=3$ 时 $E-A\to\begin{pmatrix}1&0&1\\0&0&0\\0&0&0\end{pmatrix}$，方程为 $x_1+x_3=0$、$x_2$ 自由，基础解系 $p_1=(1,0,-1)^{\mathrm T},\ p_2=(0,1,0)^{\mathrm T}$。<br>$\lambda=6$ 时 $6E-A=\begin{pmatrix}4&0&-1\\-3&5&-3\\-4&0&1\end{pmatrix}\to\begin{pmatrix}1&0&-\frac14\\0&1&-\frac34\\0&0&0\end{pmatrix}$，即 $x_1=\frac14x_3,\ x_2=\frac34x_3$，取 $x_3=4$ 得 $p_3=(1,3,4)^{\mathrm T}$。<br>取 $P=(p_1,p_2,p_3)=\begin{pmatrix}1&0&1\\0&1&3\\-1&0&4\end{pmatrix}$，$\lvert P\rvert=5\ne0$，则 $P^{-1}AP=\mathrm{diag}(1,1,6)$。<br><b>复核</b>：python3(Fraction) 算得 $P^{-1}AP=\mathrm{diag}(1,1,6)$ ✓；特征多项式在 $x=0,3,7$ 时均等于 $(\lambda-1)^{2}(\lambda-6)$ ✓。（答案卷把 $p_3$ 所在行标成 $\lambda=1$，系笔误，应为 $\lambda=6$。）<br><b>要点</b>：重特征值可对角化的条件是“代数重数 $=$ 几何重数”，几何重数 $=n-r(\lambda E-A)$；$P$ 的列按特征值排列，顺序要与 $\Lambda$ 的对角元一一对应。",
   "kp": [r"eigenvalue", r"diagonalize"]},
]
