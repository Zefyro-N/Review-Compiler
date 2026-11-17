# -*- coding: utf-8 -*-
r"""安徽工业大学 2018-2019 学年第一学期《线性代数 B》期终考试 甲卷（A）。
题面据 q_2018-19-1A.txt 录入（版面被拆散处已还原），答案与步骤依 ans_2018-19-1A.txt 整理，
数值均用 python3(Fraction) 独立复算过。

卷面结构说明：本卷无判断题，共 20 题 —— 一、选择题 7 题（卷面题号 1-7，每题 3 分，共 21 分）；
二、填空题 7 题（题号 8-14，每题 3 分，共 21 分）；三、计算/证明题 6 题（题号 15-20，共 58 分）。
其中第 3 题答案卷标注“C 或 D 或 CD 都对”（评分放宽），本库按数学上唯一正确的 C 录入，并在 steps 中说明。"""

QS = [
  # ---------------- 一、选择题（卷面 1-7） ----------------
  {"y": r"2018-19-1", "paper": r"甲A", "t": r"choice", "n": 1,
   "stem": r"下列命题正确的是（　）。",
   "opts": [r"若 $n$ 阶行列式 $D=0$，则有两行元素相同",
            r"若 $2$ 阶行列式 $D=0$，则 $D$ 的两行对应成比例",
            r"若 $n$ 阶矩阵 $A,B$ 的乘积 $AB=O$，则 $A=O$ 或 $B=O$",
            r"若 $n$ 阶矩阵 $A,B$ 的乘积 $AB=O$，则 $A=O$"],
   "ans": r"B",
   "steps": r"逐项检验。<br>(A) 反例：$D=\begin{vmatrix}1&1&1\\1&2&3\\2&3&4\end{vmatrix}$，第三行等于前两行之和，故 $D=0$，但三行两两不同，推不出“有两行相同”。<br>(B) 对 $2$ 阶行列式 $D=\begin{vmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{vmatrix}=a_{11}a_{22}-a_{12}a_{21}=0$，即 $a_{11}a_{22}=a_{12}a_{21}$；若 $a_{11}\ne0$，则第二行 $=\frac{a_{21}}{a_{11}}$（第一行），成比例；若 $a_{11}=0$，则 $a_{12}a_{21}=0$，第一行为零行或第二行首元为零而两行成比例，总之两行必成比例。故 B 正确。<br>(C) 反例：$A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\ B=\begin{pmatrix}0&0\\1&0\end{pmatrix}$，$AB=O$ 但 $A\ne O$、$B\ne O$。<br>(D) 比 (C) 更弱，同一个反例即可否定。<br><b>要点</b>：$AB=O$ 只能推出 $r(A)+r(B)\le n$，推不出零因子“至少一个为零”——矩阵有零因子。",
   "kp": [r"determinant-prop", r"matrix-op"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"choice", "n": 2,
   "stem": r"向量组 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性无关的充要条件是（　）。",
   "opts": [r"$\alpha_1,\alpha_2,\cdots,\alpha_n$ 均不为零向量",
            r"$\alpha_1,\alpha_2,\cdots,\alpha_n$ 中任意两个向量的对应分量不成比例",
            r"$\alpha_1,\alpha_2,\cdots,\alpha_n$ 中有一个部分向量组线性无关",
            r"$\alpha_1,\alpha_2,\cdots,\alpha_n$ 中任意一个向量都不能由其余 $n-1$ 个向量线性表示"],
   "ans": r"D",
   "steps": r"线性无关的定义：$k_1\alpha_1+\cdots+k_n\alpha_n=0$ 只有零解；等价说法就是“每个向量都不能被其余向量线性表示”，这正是 (D)，故 (D) 是充要条件。<br>(A) 只是必要条件：$\alpha_1=(1,0),\ \alpha_2=(2,0)$ 都不为零向量，却线性相关。<br>(B) 只能排除“两两成倍数”，排除不了“三个以上成组合”：$\alpha_1=(1,0),\ \alpha_2=(0,1),\ \alpha_3=(1,1)$，任意两个不成比例，但三者相关。<br>(C) 太弱：任取一个非零向量它自己就线性无关，条件几乎恒成立，如 $(1,0),(2,0)$ 也有无关的部分组 $(1,0)$。<br><b>要点</b>：判无关抓“不能互相表示”或“$r=n$”；(A)(B)(C) 都是必要不充分。",
   "kp": [r"vector-dep"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"choice", "n": 3,
   "stem": r"设 $A,B$ 均为 $n$ 阶方阵，下列各式成立的有（　）。",
   "opts": [r"$(AB)^{k}=A^{k}B^{k}$", r"$\lvert -AB\rvert=-\lvert AB\rvert$",
            r"$E-(AB)^{2}=(E-AB)(E+AB)$", r"$AB=BA$"],
   "ans": r"C",
   "steps": r"答案卷原注“C 或 D 或 CD 都对”（评分时放宽给分），但数学上只有 C 恒成立，故本库录 C。<br>(C) 右边展开：$(E-AB)(E+AB)=E+AB-AB-(AB)(AB)=E-(AB)^{2}$，成立（这里只用到 $AB\cdot AB=(AB)^2$，不需要 $A,B$ 可交换）。<br>(A) 错：$(AB)^{k}=\underbrace{ABAB\cdots AB}_{k}$，一般 $\ne A^{k}B^{k}$（要求 $A,B$ 可交换），$n=2$ 时取 $A=\begin{pmatrix}0&1\\0&0\end{pmatrix},B=\begin{pmatrix}0&0\\1&0\end{pmatrix}$，$(AB)^2=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ 而 $A^2B^2=O$。<br>(B) 错：$\lvert -AB\rvert=(-1)^{n}\lvert AB\rvert$，只有 $n$ 为奇数时才等于 $-\lvert AB\rvert$。<br>(D) 错：矩阵乘法一般不可交换，同上的 $A,B$ 有 $AB=\begin{pmatrix}1&0\\0&0\end{pmatrix}$，$BA=\begin{pmatrix}0&0\\0&1\end{pmatrix}$。<br><b>要点</b>：$(E-X)(E+X)=E-X^{2}$ 对任意方阵 $X$ 成立；提负号看阶数；乘法不可交换。",
   "kp": [r"matrix-op", r"determinant-prop"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"choice", "n": 4,
   "stem": r"设 $A=\begin{pmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{pmatrix}$，$B=\begin{pmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}+a_{11}&a_{32}+a_{12}&a_{33}+a_{13}\end{pmatrix}$，$P_1=\begin{pmatrix}1&0&0\\0&1&0\\1&0&1\end{pmatrix},\ P_2=\begin{pmatrix}1&0&1\\0&1&0\\0&0&1\end{pmatrix}$，则（　）。",
   "opts": [r"$P_1A=B$", r"$P_2A=B$", r"$AP_1=B$", r"$AP_2=B$"],
   "ans": r"A",
   "steps": r"$B$ 与 $A$ 的差别只在<b>第三行</b>：$B$ 的第三行 $=$ $A$ 的第三行 $+$ $A$ 的第一行，即“把第一行加到第三行”这一初等行变换。<br>左乘一个矩阵等于对行作变换：$(P A)$ 的第 $i$ 行 $=\sum_j p_{ij}\cdot(A\text{ 的第 }j\text{ 行})$。<br>$P_1=E+E_{31}$（第三行第一列为 1），故 $P_1A$ 的第三行 $=1\cdot r_1+0\cdot r_2+1\cdot r_3=r_3+r_1$，前两行不变，正好是 $B$，故 (A) 成立。<br>$P_2$ 的非零位置在 $(1,3)$，$P_2A$ 是把第一行换成 $r_1+r_3$，与 $B$ 不符，(B) 错。<br>右乘是<b>列</b>变换：$AP_1$ 把第 3 列换成 $c_1+c_3$；$AP_2$ 把第 1 列换成 $c_1+c_3$，都不是 $B$，(C)(D) 错。<br><b>要点</b>：左乘 = 行变换，右乘 = 列变换；“$r_3\leftarrow r_3+r_1$” 对应左乘 $E+E_{31}$。",
   "kp": [r"elementary", r"matrix-op"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"choice", "n": 5,
   "stem": r"设线性方程组 $Ax=b$ 有 $m$ 个方程、$n$ 个未知量，且 $R(A)=r$，则（　）。",
   "opts": [r"$r=m$ 时，方程组有解", r"$r=n$ 时，方程组有唯一解",
            r"$m=n$ 时，方程组有唯一解", r"$r\lt n$ 时，方程组有无穷多解"],
   "ans": r"A",
   "steps": r"基本不等式链：$r(A)\le r(A,b)\le\min\{m,\,n+1\}$。<br>(A) 若 $r=m$，则 $m=r(A)\le r(A,b)\le m$，故 $r(A,b)=m=r(A)$，由相容性判别定理知方程组有解 ✓。<br>(B) 错：$r=n$ 只保证“若有解则唯一”，不保证有解。反例：$\begin{cases}x_1=0\\x_1=1\end{cases}$，$r(A)=1=n$ 但无解。<br>(C) 错：$m=n$ 时可能 $\lvert A\rvert=0$，如 $\begin{cases}x_1+x_2=0\\2x_1+2x_2=0\end{cases}$ 有无穷多解，$\begin{cases}x_1+x_2=0\\x_1+x_2=1\end{cases}$ 无解。<br>(D) 错：有解且 $r\lt n$ 才是无穷多解；若 $r(A)\lt r(A,b)$ 则无解。<br><b>要点</b>：有解的充要条件是 $r(A)=r(A,b)$；唯一解的充要条件是 $r(A)=r(A,b)=n$。",
   "kp": [r"system-structure", r"rank-ineq"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"choice", "n": 6,
   "stem": r"若矩阵 $A,B$ 相似，则下列结论不正确的是（　）。",
   "opts": [r"$\lvert A\rvert=\lvert B\rvert$", r"$A,B$ 有相同的特征多项式", r"$\mathrm{tr}(A)=\mathrm{tr}(B)$", r"$A,B$ 有相同的伴随矩阵"],
   "ans": r"D",
   "steps": r"$A\sim B$ 即存在可逆 $P$ 使 $P^{-1}AP=B$。<br>(A) 成立：$\lvert B\rvert=\lvert P^{-1}\rvert\lvert A\rvert\lvert P\rvert=\lvert A\rvert$。<br>(B) 成立：$\lvert\lambda E-B\rvert=\lvert\lambda E-P^{-1}AP\rvert=\lvert P^{-1}(\lambda E-A)P\rvert=\lvert\lambda E-A\rvert$。<br>(C) 成立：特征多项式相同，其 $\lambda^{n-1}$ 的系数（即 $-$迹）相同。<br>(D) 不成立：由 $A^{*}=\lvert A\rvert A^{-1}$，相似只保证“$A^{*}$ 与 $B^{*}$ 相似”，一般<b>不相等</b>。反例：$A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，$B=\begin{pmatrix}2&0\\0&1\end{pmatrix}$，取 $P=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ 有 $P^{-1}AP=B$；此时 $A^{*}=\begin{pmatrix}2&0\\0&1\end{pmatrix}$，$B^{*}=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，二者不等。<br><b>要点</b>：相似不变量（行列式、迹、特征多项式、特征值、秩）相同；“伴随矩阵、特征向量、$A$ 本身”都不是相似不变量。",
   "kp": [r"similar", r"adjugate"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"choice", "n": 7,
   "stem": r"设 $A,B$ 为 $n$ 阶非零方阵，且满足 $AB=O$，则必有（　）。",
   "opts": [r"$r(A)\lt n$ 且 $r(B)\lt n$", r"$A=O$ 或 $B=O$",
            r"$r(A)\lt n$ 或 $r(B)\lt n$", r"$A+B=O$"],
   "ans": r"A",
   "steps": r"由 $AB=O$ 得 $r(A)+r(B)\le n$；又 $B\ne O\Rightarrow r(B)\ge1$，$A\ne O\Rightarrow r(A)\ge1$。<br>于是 $r(A)\le n-r(B)\le n-1\lt n$，同理 $r(B)\le n-1\lt n$，两个不等式<b>同时</b>成立，故 (A) 正确且是最完整的结论。<br>(C) 只用“或”连接，作为必要条件也成立，但比 (A) 弱（由 (A) 可直接推出 (C)，反之不然），故本题选最强的 (A)。<br>(B) 错：($AB=O$ 恰恰排除了 $A=O$ 或 $B=O$ 之外的推理，实际反例 $A=B=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ 均非零，$AB=O$)。<br>(D) 错：$A+B=O$ 只是特殊情形，一般不必成立；如 $A=\begin{pmatrix}1&0\\0&0\end{pmatrix},B=\begin{pmatrix}0&0\\0&1\end{pmatrix}$ 满足 $AB=O$ 但 $A+B=E\ne O$。<br><b>要点</b>：$AB=O$ 的核心是秩不等式 $r(A)+r(B)\le n$（当 $B$ 的列都落在 $A$ 的零空间里）。",
   "kp": [r"rank-ineq", r"matrix-op"]},

  # ---------------- 二、填空题（卷面 8-14） ----------------
  {"y": r"2018-19-1", "paper": r"甲A", "t": r"fill", "n": 8,
   "stem": r"设 $4$ 阶行列式 $\lvert\alpha_1\ \alpha_2\ \alpha_3\ \beta_1\rvert=2$，$\lvert\alpha_1\ \alpha_2\ \beta_2\ \alpha_3\rvert=3$，其中 $\alpha_1,\alpha_2,\alpha_3,\beta_1,\beta_2$ 均为 $4$ 维列向量，则 $\lvert\alpha_3\ \alpha_2\ \alpha_1\ (\beta_1+\beta_2)\rvert=$ ______。",
   "opts": [], "ans": r"$1$",
   "steps": r"记所求为 $D$。<br><b>第 1 步（对换列）</b>：把第 1 列与第 3 列对换一次，行列式变号：$D=-\lvert\alpha_1\ \alpha_2\ \alpha_3\ (\beta_1+\beta_2)\rvert$。<br><b>第 2 步（列的可加性）</b>：行列式对单列线性，$D=-\big(\lvert\alpha_1\,\alpha_2\,\alpha_3\,\beta_1\rvert+\lvert\alpha_1\,\alpha_2\,\alpha_3\,\beta_2\rvert\big)=-(2+\lvert\alpha_1\,\alpha_2\,\alpha_3\,\beta_2\rvert)$。<br><b>第 3 步（再用已知条件）</b>：由 $\lvert\alpha_1\,\alpha_2\,\beta_2\,\alpha_3\rvert=3$，把第 3、4 列对换得 $\lvert\alpha_1\,\alpha_2\,\alpha_3\,\beta_2\rvert=-3$。<br><b>第 4 步</b>：$D=-(2-3)=1$。<br>验算（取 $\alpha_1=e_1,\alpha_2=e_2,\alpha_3=e_3$，则 $\beta_1$ 的第四分量为 $2$、$\beta_2$ 的为 $-3$）：$D=-(2+(-3))=1$ ✓。<br><b>要点</b>：交换一次列变一次号；某列是两向量之和时可“拆成两个行列式相加”；其余列不动。",
   "kp": [r"determinant-prop"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"fill", "n": 9,
   "stem": r"已知 $A=\begin{pmatrix}1&5&4\\0&2&4\\1&3&1\end{pmatrix}$，则 $(A^{*})^{-1}=$ ______。（其中 $A^{*}$ 表示 $A$ 的伴随矩阵）",
   "opts": [], "ans": r"$(A^{*})^{-1}=\begin{pmatrix}\frac12&\frac52&2\\[2pt]0&1&2\\[2pt]\frac12&\frac32&\frac12\end{pmatrix}$",
   "steps": r"<b>第 1 步（求 $\lvert A\rvert$）</b>：按第一行展开，$\lvert A\rvert=1\cdot(2\cdot1-4\cdot3)-5\cdot(0\cdot1-4\cdot1)+4\cdot(0\cdot3-2\cdot1)=-10+20-8=2$。<br><b>第 2 步（用伴随矩阵与逆的关系）</b>：$A^{*}A=\lvert A\rvert E\Rightarrow A^{*}=\lvert A\rvert A^{-1}$，两边取逆：$(A^{*})^{-1}=\dfrac{1}{\lvert A\rvert}A=\dfrac12 A$。<br><b>第 3 步（数乘）</b>：$(A^{*})^{-1}=\dfrac12\begin{pmatrix}1&5&4\\0&2&4\\1&3&1\end{pmatrix}=\begin{pmatrix}\frac12&\frac52&2\\0&1&2\\\frac12&\frac32&\frac12\end{pmatrix}$。<br><b>验算</b>：$A^{-1}=\begin{pmatrix}-5&\frac72&6\\2&-\frac32&-2\\-1&1&1\end{pmatrix}$，$A^{*}=2A^{-1}=\begin{pmatrix}-10&7&12\\4&-3&-4\\-2&2&2\end{pmatrix}$，再求逆得 $\begin{pmatrix}\frac12&\frac52&2\\0&1&2\\\frac12&\frac32&\frac12\end{pmatrix}$ ✓。<br><b>要点</b>：$A^{*}=\lvert A\rvert A^{-1}$，故 $A$ 可逆时 $A^{*}$ 必可逆且 $(A^{*})^{-1}=A/\lvert A\rvert$；注意题问的是 $(A^{*})^{-1}$ 而不是 $A^{*}$。",
   "kp": [r"adjugate", r"inverse-matrix"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"fill", "n": 10,
   "stem": r"已知线性方程组 $\begin{pmatrix}1&2&1\\2&3&a+2\\1&a&-2\end{pmatrix}\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}=\begin{pmatrix}1\\3\\0\end{pmatrix}$ 无解，则 $a=$ ______。",
   "opts": [], "ans": r"$a=-1$",
   "steps": r"<b>第 1 步（无解的必要条件）</b>：“无解”意味着 $r(A)\lt r(A,b)$，特别地 $r(A)\lt3$，故必须有 $\lvert A\rvert=0$。<br>按第一行展开：<br>$\lvert A\rvert=1\cdot\big(3\cdot(-2)-(a+2)a\big)-2\cdot\big(2\cdot(-2)-(a+2)\cdot1\big)+1\cdot\big(2a-3\cdot1\big)$<br>$=(-6-a^{2}-2a)-2(-6-a)+(2a-3)=-a^{2}+2a+3=-(a+1)(a-3)$。<br>故 $a=-1$ 或 $a=3$，需逐个检验。<br><b>第 2 步（验 $a=-1$）</b>：增广矩阵 $(A,b)=\begin{pmatrix}1&2&1&1\\2&3&1&3\\1&-1&-2&0\end{pmatrix}\xrightarrow{r_2-2r_1,\ r_3-r_1}\begin{pmatrix}1&2&1&1\\0&-1&-1&1\\0&-3&-3&-1\end{pmatrix}\xrightarrow{r_3-3r_2}\begin{pmatrix}1&2&1&1\\0&-1&-1&1\\0&0&0&-4\end{pmatrix}$，出现矛盾行 $0= -4$，故无解 ✓（$r(A)=2\lt3=r(A,b)$）。<br><b>第 3 步（验 $a=3$）</b>：此时 $r(A)=r(A,b)=2\lt3$，方程组<b>有无穷多解</b>，不合题意。<br>所以 $a=-1$。<br><b>要点</b>：含参方程组判“无解”必须先由 $\lvert A\rvert=0$ 缩小范围，再代回增广矩阵比较 $r(A)$ 与 $r(A,b)$。",
   "kp": [r"system-param", r"system-structure"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"fill", "n": 11,
   "stem": r"若向量组 $\alpha=(0,1,-1)$，$\beta=(2,2,-1)$，$\gamma=(x,0,1)$ 线性无关，则 $x$ ______。",
   "opts": [], "ans": r"$x\ne2$",
   "steps": r"<b>第 1 步</b>：三个 $3$ 维向量线性无关 $\iff$ 以它们为行（或列）构成的三阶行列式不为零。<br><b>第 2 步（算行列式）</b>：以行为向量，<br>$\begin{vmatrix}0&2&x\\1&2&0\\-1&-1&1\end{vmatrix}=0\cdot\begin{vmatrix}2&0\\-1&1\end{vmatrix}-2\cdot\begin{vmatrix}1&0\\-1&1\end{vmatrix}+x\cdot\begin{vmatrix}1&2\\-1&-1\end{vmatrix}$<br>$=0-2(1-0)+x\big(-1-(-2)\big)=-2+x$。<br><b>第 3 步</b>：线性无关 $\iff -2+x\ne0\iff x\ne2$。<br><b>验算</b>：$x=2$ 时设 $k_1\alpha+k_2\beta+k_3\gamma=0$，逐分量为 $(2k_2+2k_3,\ k_1+2k_2,\ -k_1-k_2+k_3)=(0,0,0)$，取 $k_3=1$ 解出 $k_1=2,\ k_2=-1$，即 $2\alpha-\beta+\gamma=(0-2+2,\ 2-2+0,\ -2+1+1)=(0,0,0)$，确有非零解，线性相关，与“$x=2$ 时行列式为 $0$”一致 ✓；$x\ne2$ 时行列式非零即无关 ✓。<br><b>要点</b>：$n$ 个 $n$ 维向量线性无关 $\iff$ 行列式 $\ne0$；本题是“求 $x$ 的取值”，答案是不等式 $x\ne2$ 而不是某一个数。",
   "kp": [r"vector-dep", r"determinant-calc"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"fill", "n": 12,
   "stem": r"$A$ 为 $3$ 阶实矩阵，其特征值为 $\lambda_1=\lambda_2=2,\ \lambda_3=3$，$B=2A^{2}-4A+2E$，则 $\lvert B\rvert=$ ______。",
   "opts": [], "ans": r"$32$",
   "steps": r"<b>第 1 步（多项式的特征值）</b>：若 $\lambda$ 是 $A$ 的特征值（对应特征向量 $\xi\ne0$），则 $f(\lambda)$ 是 $f(A)$ 的特征值。这里 $f(\lambda)=2\lambda^{2}-4\lambda+2$，而且 $f(A)=2(A^{2}-2A+E)=2(A-E)^{2}$。<br><b>第 2 步（逐个求值）</b>：$f(2)=8-8+2=2$（二重），$f(3)=18-12+2=8$。<br><b>第 3 步（行列式 = 特征值之积）</b>：$\lvert B\rvert=2\times2\times8=32$。<br><b>另法（更快）</b>：$B=2(A-E)^{2}$，故 $\lvert B\rvert=2^{3}\lvert A-E\rvert^{2}$；$A-E$ 的特征值为 $1,1,2$，$\lvert A-E\rvert=1\cdot1\cdot2=2$，于是 $\lvert B\rvert=8\times4=32$ ✓。<br><b>要点</b>：$\lvert f(A)\rvert=\prod_i f(\lambda_i)$；数乘矩阵提行列式要带阶数 $\lvert kB\rvert=k^{n}\lvert B\rvert$，本题 $k=2,\ n=3$ 得因子 $8$。",
   "kp": [r"eigen-prop", r"eigenvalue"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"fill", "n": 13,
   "stem": r"设 $A$ 为 $4\times3$ 阶矩阵，且 $R(A)=2$，$B=\begin{pmatrix}1&0&2\\0&2&0\\-1&0&3\end{pmatrix}$，则 $R(AB)=$ ______。",
   "opts": [], "ans": r"$2$",
   "steps": r"<b>第 1 步（判 $B$ 是否可逆）</b>：按第二行展开，<br>$\lvert B\rvert=2\cdot(-1)^{2+2}\begin{vmatrix}1&2\\-1&3\end{vmatrix}=2\cdot(3-(-2))=2\times5=10\ne0$，故 $B$ 是 $3$ 阶可逆矩阵。<br><b>第 2 步（用秩的乘法性质）</b>：$A$ 为 $4\times3$、$B$ 为 $3\times3$，$AB$ 为 $4\times3$；对任意矩阵有 $r(AB)\le r(A)$，而 $B$ 可逆给出 $r(AB)=r(A\,B)\ge r\big((AB)B^{-1}\big)=r(A)$，故 $r(AB)=r(A)$。<br><b>第 3 步</b>：$R(AB)=R(A)=2$。<br><b>要点</b>：右乘可逆矩阵不改变秩（相当于作列初等变换）；若 $B$ 不可逆，则只能得 $r(AB)\le\min\{r(A),r(B)\}$，本题不能想当然地把 $r(B)=3$ 直接相乘。",
   "kp": [r"rank-basic", r"rank-ineq"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"fill", "n": 14,
   "stem": r"设 $A=\begin{pmatrix}1&3&0&0\\2&4&0&0\\0&0&2&3\\0&0&3&4\end{pmatrix}$，则 $A^{-1}=$ ______。",
   "opts": [], "ans": r"$A^{-1}=\begin{pmatrix}-2&\frac32&0&0\\[2pt]1&-\frac12&0&0\\[2pt]0&0&-4&3\\[2pt]0&0&3&-2\end{pmatrix}$",
   "steps": r"<b>第 1 步（识别分块对角）</b>：$A=\begin{pmatrix}A_1&O\\O&A_2\end{pmatrix}$，其中 $A_1=\begin{pmatrix}1&3\\2&4\end{pmatrix}$，$A_2=\begin{pmatrix}2&3\\3&4\end{pmatrix}$。<br>分块对角阵求逆可逐块进行：$A^{-1}=\begin{pmatrix}A_1^{-1}&O\\O&A_2^{-1}\end{pmatrix}$。<br><b>第 2 步（二阶求逆公式）</b>：$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$。<br>$\lvert A_1\rvert=1\cdot4-3\cdot2=-2$，故 $A_1^{-1}=-\dfrac12\begin{pmatrix}4&-3\\-2&1\end{pmatrix}=\begin{pmatrix}-2&\frac32\\1&-\frac12\end{pmatrix}$。<br>$\lvert A_2\rvert=2\cdot4-3\cdot3=-1$，故 $A_2^{-1}=-\begin{pmatrix}4&-3\\-3&2\end{pmatrix}=\begin{pmatrix}-4&3\\3&-2\end{pmatrix}$。<br><b>第 3 步（拼回）</b>：$A^{-1}=\begin{pmatrix}-2&\frac32&0&0\\1&-\frac12&0&0\\0&0&-4&3\\0&0&3&-2\end{pmatrix}$。<br><b>验算</b>：第一行乘第一列 $-2\cdot1+\frac32\cdot2+0+0=1$，第一行乘第二列 $-6+6=0$ ✓。<br><b>要点</b>：分块对角阵求逆可逐块求逆；二阶矩阵求逆“主对换、副变号、除行列式”。",
   "kp": [r"block-matrix", r"inverse-matrix"]},

  # ---------------- 三、计算与证明题（卷面 15-20） ----------------
  {"y": r"2018-19-1", "paper": r"甲A", "t": r"big", "n": 15,
   "stem": r"（8 分）计算 $n+1$ 阶行列式 $D_{n+1}=\begin{vmatrix}-a_1&a_1&0&\cdots&0&0\\0&-a_2&a_2&\cdots&0&0\\\vdots&\vdots&\vdots&&\vdots&\vdots\\0&0&0&\cdots&-a_n&a_n\\1&1&1&\cdots&1&1\end{vmatrix}$。",
   "opts": [], "ans": r"$D_{n+1}=(-1)^{n}(n+1)a_1a_2\cdots a_n$",
   "steps": r"<b>第 1 步（构造零列）</b>：把第 $1,2,\cdots,n$ 列都加到第 $n+1$ 列上。第 $i$ 行（$1\le i\le n$）只有第 $i$ 列是 $-a_i$、第 $i+1$ 列是 $a_i$，其和为 $0$；最后一行是 $n$ 个 $1$ 加原来的 $1$，得 $n+1$。<br>所以第 $n+1$ 列变成 $(0,0,\cdots,0,n+1)^{\mathrm T}$，其余元素不变（加列不改变行列式的值）。<br><b>第 2 步（按最后一列展开）</b>：该列只有一个非零元 $n+1$，位于 $(n+1,n+1)$，符号 $(-1)^{(n+1)+(n+1)}=+1$，故<br>$D_{n+1}=(n+1)\cdot\begin{vmatrix}-a_1&a_1&&\\&-a_2&a_2&\\&&\ddots&\\&&&-a_n\end{vmatrix}$，右端是 $n$ 阶<b>上三角</b>行列式。<br><b>第 3 步（上三角 = 对角元之积）</b>：其对角元为 $-a_1,-a_2,\cdots,-a_n$，故值为 $(-1)^{n}a_1a_2\cdots a_n$。<br>于是 $D_{n+1}=(-1)^{n}(n+1)a_1a_2\cdots a_n$。<br><b>验算</b>：取 $n=2$，$a_1=2,a_2=3$，直接算得 $\begin{vmatrix}-2&2&0\\0&-3&3\\1&1&1\end{vmatrix}=18$，公式给 $(-1)^{2}\cdot3\cdot6=18$ ✓（脚本对 $n=1\sim5$ 均验证通过）。<br><b>要点</b>：这类“斜带型”行列式的通用手法是“把前面的列全加到空缺的那一列”，再按该列展开；展开后要数清三角块的阶数与符号。",
   "kp": [r"determinant-calc"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"big", "n": 16,
   "stem": r"（10 分）设 $A=\begin{pmatrix}1&1&-1\\0&1&1\\0&0&-1\end{pmatrix}$，$B=\begin{pmatrix}2&0&1\\0&2&0\\0&0&2\end{pmatrix}$，且 $AXB-AX-A^{2}B+A^{2}-B=O$，求矩阵 $X$。",
   "opts": [], "ans": r"$X=\begin{pmatrix}3&-1&-6\\0&3&3\\0&0&-3\end{pmatrix}$",
   "steps": r"<b>第 1 步（提取公因子）</b>：$AXB-AX=AX(B-E)$，$A^{2}B-A^{2}=A^{2}(B-E)$，原方程化为<br>$AX(B-E)-A^{2}(B-E)=B\ \Longrightarrow\ A(X-A)(B-E)=B$。<br><b>第 2 步（判可逆）</b>：$A$ 为上三角阵，$\lvert A\rvert=-1\ne0$；$B-E=\begin{pmatrix}1&0&1\\0&1&0\\0&0&1\end{pmatrix}$ 也是上三角阵，$\lvert B-E\rvert=1\ne0$，故 $A$、$B-E$ 均可逆。<br><b>第 3 步（解出 $X$）</b>：两边左乘 $A^{-1}$、右乘 $(B-E)^{-1}$：$X-A=A^{-1}B(B-E)^{-1}$，即 $X=A+A^{-1}B(B-E)^{-1}$。<br><b>第 4 步（求两个逆）</b>：$A^{-1}=\begin{pmatrix}1&-1&-2\\0&1&1\\0&0&-1\end{pmatrix}$；$(B-E)^{-1}=\begin{pmatrix}1&0&-1\\0&1&0\\0&0&1\end{pmatrix}$。<br><b>第 5 步（相乘）</b>：$A^{-1}B=\begin{pmatrix}2&-2&-3\\0&2&2\\0&0&-2\end{pmatrix}$，再右乘 $(B-E)^{-1}$ 得 $A^{-1}B(B-E)^{-1}=\begin{pmatrix}2&-2&-5\\0&2&2\\0&0&-2\end{pmatrix}$。<br><b>第 6 步（相加）</b>：$X=A+$ 上式 $=\begin{pmatrix}3&-1&-6\\0&3&3\\0&0&-3\end{pmatrix}$。<br><b>验算</b>：$X$ 代回原式残差为零矩阵 ✓。<br><b>要点</b>：矩阵方程先因式分解再“左乘左逆、右乘右逆”，左右顺序绝对不能交换；含 $X$ 的项要提在同一侧。",
   "kp": [r"inverse-matrix", r"matrix-op"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"big", "n": 17,
   "stem": r"（9 分）设 $A,B$ 为 $n$ 阶方阵，若 $AB=A+B$，证明：(1) $A-E$ 可逆；(2) $AB=BA$；(3) $A$ 的特征值不可能为 $1$。",
   "opts": [], "ans": r"(1) $(A-E)(B-E)=E$，故 $A-E$ 可逆且 $(A-E)^{-1}=B-E$；(2) 由 $(A-E)(B-E)=(B-E)(A-E)=E$ 展开得 $AB=BA$；(3) $\lvert A-E\rvert\ne0$，故 $1$ 不是 $A$ 的特征值",
   "steps": r"<b>(1)</b> 对已知等式“配凑”出 $A-E$ 与 $B-E$：<br>$AB=A+B\Longrightarrow AB-A-B=O\Longrightarrow AB-A-B+E=E\Longrightarrow A(B-E)-(B-E)=E$，<br>即 $(A-E)(B-E)=E$。由“$XY=E\Rightarrow X$ 可逆且 $X^{-1}=Y$”（同阶方阵），得 $A-E$ 可逆，且 $(A-E)^{-1}=B-E$。<br><b>(2)</b> 由 (1) 知 $A-E$ 与 $B-E$ 互为逆矩阵，而互逆是相互的：$(B-E)(A-E)=E$。<br>展开得 $BA-B-A+E=E$，即 $BA=A+B$；与已知 $AB=A+B$ 比较，得 $AB=BA$。<br>（也可这样写：$(A-E)(B-E)=E=(B-E)(A-E)$，两边展开后消去相同的 $-A-B+E$，得 $AB=BA$。）<br><b>(3)</b> 由 (1) 取行列式：$\lvert A-E\rvert\cdot\lvert B-E\rvert=\lvert E\rvert=1$，故 $\lvert A-E\rvert\ne0$，即 $\lvert 1\cdot E-A\rvert\ne0$。<br>而 $\lambda_0$ 是 $A$ 的特征值 $\iff\lvert\lambda_0E-A\rvert=0$，所以 $\lambda=1$ 不是 $A$ 的特征值。<br><b>要点</b>：证“$M$ 可逆”一律凑成 $M N=E$；$XY=E$ 与 $YX=E$ 对同阶方阵等价，这是第 (2) 问的桥梁；$1$ 不是特征值等价于 $A-E$ 非奇异。",
   "kp": [r"proof-invertible"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"big", "n": 18,
   "stem": r"（8 分）设有向量组 $\alpha_1=(1,1,3,1)$，$\alpha_2=(-1,1,-1,3)$，$\alpha_3=(5,-2,8,-9)$，$\alpha_4=(-1,3,1,7)$，求它的一个极大无关组，并将其余向量用此极大无关组表示出来。",
   "opts": [], "ans": r"$\alpha_1,\alpha_2$ 为一个极大线性无关组，且 $\alpha_3=\frac32\alpha_1-\frac72\alpha_2$，$\alpha_4=\alpha_1+2\alpha_2$",
   "steps": r"<b>第 1 步（按列摆矩阵）</b>：$(\alpha_1,\alpha_2,\alpha_3,\alpha_4)=\begin{pmatrix}1&-1&5&-1\\1&1&-2&3\\3&-1&8&1\\1&3&-9&7\end{pmatrix}$。<br><b>第 2 步（只作行变换）</b>：$r_2-r_1,\ r_3-3r_1,\ r_4-r_1$：<br>$\to\begin{pmatrix}1&-1&5&-1\\0&2&-7&4\\0&2&-7&4\\0&4&-14&8\end{pmatrix}\xrightarrow{r_3-r_2,\ r_4-2r_2}\begin{pmatrix}1&-1&5&-1\\0&2&-7&4\\0&0&0&0\\0&0&0&0\end{pmatrix}$。<br><b>第 3 步（化最简形）</b>：$r_2\div2$ 得 $(0,1,-\frac72,2)$，再 $r_1+r_2$：<br>$\to\begin{pmatrix}1&0&\frac32&1\\0&1&-\frac72&2\\0&0&0&0\\0&0&0&0\end{pmatrix}$。<br><b>第 4 步（读结论）</b>：非零行 $2$ 行，故 $R=2$；主元在第 $1,2$ 列，故 $\alpha_1,\alpha_2$ 是极大线性无关组。<br>最简形第 $3$ 列为 $(\frac32,-\frac72,0,0)^{\mathrm T}\Rightarrow\alpha_3=\frac32\alpha_1-\frac72\alpha_2$；第 $4$ 列为 $(1,2,0,0)^{\mathrm T}\Rightarrow\alpha_4=\alpha_1+2\alpha_2$。<br><b>验算</b>：两式按分量代入均成立 ✓。<br><b>要点</b>：向量必须<b>按列</b>摆放；只能作行变换（列变换会破坏列向量之间的线性关系）；极大无关组不唯一，答案卷注明“正确都可以给分”。",
   "kp": [r"vector-max", r"vector-represent"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"big", "n": 19,
   "stem": r"（11 分）求下列方程组的通解（用基础解系表示）：$\begin{cases}x_1-5x_2+2x_3-3x_4=11\\-3x_1+x_2-4x_3+2x_4=-5\\-x_1-9x_2-4x_4=17\end{cases}$",
   "opts": [], "ans": r"$x=\begin{pmatrix}1\\-2\\0\\0\end{pmatrix}+k_1\begin{pmatrix}-\frac97\\[2pt]\frac17\\[2pt]1\\[2pt]0\end{pmatrix}+k_2\begin{pmatrix}\frac12\\[2pt]-\frac12\\[2pt]0\\[2pt]1\end{pmatrix},\ k_1,k_2$ 为任意常数",
   "steps": r"<b>第 1 步（写增广矩阵）</b>：$(A,b)=\begin{pmatrix}1&-5&2&-3&11\\-3&1&-4&2&-5\\-1&-9&0&-4&17\end{pmatrix}$（第三个方程缺 $x_3$ 项）。<br><b>第 2 步（消元）</b>：$r_2+3r_1,\ r_3+r_1$ 后第二、三行完全相同，再 $r_3-r_2$：<br>$\to\begin{pmatrix}1&-5&2&-3&11\\0&-14&2&-7&28\\0&0&0&0&0\end{pmatrix}$。<br><b>第 3 步（化最简形）</b>：$r_2\div(-14)$，再 $r_1+5r_2$：<br>$\to\begin{pmatrix}1&0&\frac97&-\frac12&1\\0&1&-\frac17&\frac12&-2\\0&0&0&0&0\end{pmatrix}$。<br><b>第 4 步（判解）</b>：$r(A)=r(A,b)=2\lt4$，有无穷多解，自由未知量 $2$ 个。<br><b>第 5 步（特解）</b>：令 $x_3=x_4=0$，得 $x_1=1,\ x_2=-2$，$\eta=(1,-2,0,0)^{\mathrm T}$。<br><b>第 6 步（基础解系）</b>：导出组为 $x_1=-\frac97x_3+\frac12x_4$，$x_2=\frac17x_3-\frac12x_4$；取 $(x_3,x_4)=(1,0)$ 得 $\xi_1=(-\frac97,\frac17,1,0)^{\mathrm T}$，取 $(0,1)$ 得 $\xi_2=(\frac12,-\frac12,0,1)^{\mathrm T}$。<br><b>第 7 步</b>：通解 $x=\eta+k_1\xi_1+k_2\xi_2$。<br><b>验算</b>：$A\eta=b$，$A\xi_1=A\xi_2=0$（Fraction 复算）✓。<br><b>要点</b>：通解 $=$ 特解 $+$ 基础解系的组合；自由未知量个数 $=n-r$。",
   "kp": [r"system-solve", r"system-structure"]},

  {"y": r"2018-19-1", "paper": r"甲A", "t": r"big", "n": 20,
   "stem": r"（12 分）设 $A=\begin{pmatrix}1&2&2\\2&1&2\\2&2&1\end{pmatrix}$，$A$ 能否对角化？若能，求可逆矩阵 $P$ 使得 $A$ 相似于对角形。",
   "opts": [], "ans": r"能；取 $P=\begin{pmatrix}-1&-1&1\\1&0&1\\0&1&1\end{pmatrix}$，则 $P^{-1}AP=\begin{pmatrix}-1&0&0\\0&-1&0\\0&0&5\end{pmatrix}$",
   "steps": r"<b>第 1 步（求特征值）</b>：把第 $2,3$ 列加到第 $1$ 列并提取公因子 $\lambda-5$，也可用“对角元 $a$、其余 $b$”型结论（$a=1,b=2$：特征值 $a+2b$ 与 $a-b$）：$\lvert\lambda E-A\rvert=(\lambda-5)(\lambda+1)^{2}$，故 $\lambda_1=\lambda_2=-1$，$\lambda_3=5$。<br><b>第 2 步（$\lambda=-1$）</b>：$A+E=\begin{pmatrix}2&2&2\\2&2&2\\2&2&2\end{pmatrix}\to\begin{pmatrix}1&1&1\\0&0&0\\0&0&0\end{pmatrix}$，即 $x_1+x_2+x_3=0$，$r(A+E)=1$，解空间维数 $2$ 恰等于重数，取 $p_1=(-1,1,0)^{\mathrm T},\ p_2=(-1,0,1)^{\mathrm T}$。<br><b>第 3 步（$\lambda=5$）</b>：$A-5E=\begin{pmatrix}-4&2&2\\2&-4&2\\2&2&-4\end{pmatrix}\to\begin{pmatrix}1&0&-1\\0&1&-1\\0&0&0\end{pmatrix}$，得 $x_1=x_2=x_3$，取 $p_3=(1,1,1)^{\mathrm T}$。<br><b>第 4 步（结论）</b>：共得 $3$ 个线性无关的特征向量，$\lvert P\rvert=3\ne0$，故可对角化；令 $P=(p_1,p_2,p_3)=\begin{pmatrix}-1&-1&1\\1&0&1\\0&1&1\end{pmatrix}$，则 $P^{-1}AP=\mathrm{diag}(-1,-1,5)$。<br><b>验算</b>：$Ap_1=-p_1,\ Ap_2=-p_2,\ Ap_3=5p_3$ ✓。<br><b>要点</b>：可对角化 $\iff$ 各特征值的几何重数 $n-r(\lambda_iE-A)$ 等于代数重数；本题 $A$ 实对称，必可对角化。",   "kp": [r"diagonalize", r"eigenvalue"]},
]
