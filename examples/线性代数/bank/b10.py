# -*- coding: utf-8 -*-
"""2023-2024 学年第一学期 甲卷(A) —— 据题面 q_2023-24-1A.txt 与 ans_2023-24-1A.txt 录入。
答案以答案卷为准，行列式、矩阵幂、特征值、向量组秩与方程组通解均经脚本复核。"""

QS = [
  # ---------------- 一、判断题 ----------------
  {"y": "2023-24-1", "paper": "甲A", "t": "judge", "n": 1,
   "stem": r"任意 $n$ 阶方阵都可以表示成对称矩阵和反对称矩阵的和。",
   "opts": [], "ans": r"正确",
   "steps": r"对任意 $n$ 阶方阵 $A$，令 $A_1=\frac12(A+A^{\mathrm T})$，$A_2=\frac12(A-A^{\mathrm T})$。<br>则 $A_1^{\mathrm T}=\frac12(A^{\mathrm T}+A)=A_1$（对称），$A_2^{\mathrm T}=\frac12(A^{\mathrm T}-A)=-A_2$（反对称），且 $A_1+A_2=A$，故命题成立。<br>例：$A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$，$A_1=\begin{pmatrix}1&\frac52\\\frac52&4\end{pmatrix}$，$A_2=\begin{pmatrix}0&-\frac12\\\frac12&0\end{pmatrix}$，相加回到 $A$。<br>而且这种分解是<b>唯一</b>的（$A$ 对称部分只能取平均）。<br><b>要点</b>：对称部分取“$A$ 与 $A^{\mathrm T}$ 的平均”，反对称部分取“差的一半”，这就是任意方阵的对称-反对称分解。",
   "kp": ["matrix-op"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "judge", "n": 2,
   "stem": r"若 $n$ 阶非齐次线性方程组 $Ax=b$ 的系数矩阵的秩为 $n$，则该方程组不一定有解。",
   "opts": [], "ans": r"错误",
   "steps": r"$A$ 是 $n$ 阶方阵且 $r(A)=n$，即 $A$ 满秩、$\lvert A\rvert\neq0$、$A$ 可逆，于是对任意 $b$ 都有 $x=A^{-1}b$，且解唯一。所以原说法“不一定有解”是错的，应为“必有唯一解”。<br>注意区分：只有 $A$ 不是方阵时才可能“秩满而无解”。例如 $A=\begin{pmatrix}1\\1\end{pmatrix}$（$2\times1$）满足 $r(A)=1=n$，取 $b=(1,2)^{\mathrm T}$ 就无解，此时 $r(A\mid b)=2\neq r(A)=1$。<br><b>要点</b>：方阵满秩 $\iff$ 可逆 $\Rightarrow$ 对任意右端项都有唯一解；判断有解一律看 $r(A)$ 与 $r(A\mid b)$ 是否相等。",
   "kp": ["system-structure", "rank-basic"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "judge", "n": 3,
   "stem": r"设 $n$ 阶方阵 $A$ 含有 $n$ 个不同的特征值，则矩阵一定可以相似对角化。",
   "opts": [], "ans": r"正确",
   "steps": r"关键事实：属于<b>不同</b>特征值的特征向量线性无关。证明（归纳）：设 $\lambda_1,\cdots,\lambda_k$ 互异，$A\xi_i=\lambda_i\xi_i$，若 $c_1\xi_1+\cdots+c_k\xi_k=0$，两边左乘 $(A-\lambda_kE)$，前 $k-1$ 项变成 $c_i(\lambda_i-\lambda_k)\xi_i$、第 $k$ 项为零，得 $\sum_{i\lt k}c_i(\lambda_i-\lambda_k)\xi_i=0$，由归纳假设 $c_i(\lambda_i-\lambda_k)=0$，故 $c_i=0$，再得 $c_k=0$。<br>于是 $A$ 有 $n$ 个线性无关的特征向量 $\xi_1,\cdots,\xi_n$，令 $P=(\xi_1,\cdots,\xi_n)$ 可逆，则 $P^{-1}AP=\mathrm{diag}(\lambda_1,\cdots,\lambda_n)$，可对角化。<br><b>要点</b>：特征值互异只是<b>充分</b>条件，不是必要条件（如 $A=E$ 特征值全同仍可对角化）。",
   "kp": ["diagonalize", "eigen-prop"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "judge", "n": 4,
   "stem": r"设 $\lambda_1$ 是矩阵 $A$ 的特征值，若 $v_1$ 和 $v_2$ 是特征值 $\lambda_1$ 所对应的特征向量，则 $v_1+v_2$ 也是特征值 $\lambda_1$ 所对应的特征向量。",
   "opts": [], "ans": r"正确",
   "steps": r"直接验证：$A(v_1+v_2)=Av_1+Av_2=\lambda_1v_1+\lambda_1v_2=\lambda_1(v_1+v_2)$，即 $v_1+v_2$ 仍满足“$Ax=\lambda_1x$”。<br>本质原因：同一特征值 $\lambda_1$ 的全部特征向量（再添上零向量）构成特征子空间 $V_{\lambda_1}=\{x\mid Ax=\lambda_1x\}$，它是齐次方程组 $(\lambda_1E-A)x=0$ 的解空间，对加法与数乘封闭，所以两个特征向量之和仍是特征向量。<br>补充：严格说若 $v_2=-v_1$，则 $v_1+v_2=0$ 是零向量，而零向量不算特征向量；本题按答案卷判为“正确”，考的是特征子空间对加法封闭。<br><b>要点</b>：$V_\lambda$ 是子空间，可直接用“解空间封闭性”代替逐项验算。",
   "kp": ["eigen-prop"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "judge", "n": 5,
   "stem": r"设 $A,B$ 是 $n$ 阶对称矩阵，则 $AB$ 也是对称矩阵。",
   "opts": [], "ans": r"错误",
   "steps": r"算转置：$(AB)^{\mathrm T}=B^{\mathrm T}A^{\mathrm T}=BA$（用了 $A,B$ 对称），一般 $BA\neq AB$，所以 $AB$ 一般不对称。<br>反例：$A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，$B=\begin{pmatrix}0&1\\1&0\end{pmatrix}$，两者都对称，但 $AB=\begin{pmatrix}0&1\\2&0\end{pmatrix}$，其转置为 $\begin{pmatrix}0&2\\1&0\end{pmatrix}\neq AB$。<br>正确结论：$A,B$ 对称时 $AB$ 对称 $\iff AB=BA$（即 $A,B$ 可交换）。<br><b>要点</b>：转置把乘积的次序颠倒，所以“对称”不能直接传给乘积。",
   "kp": ["matrix-op"]},

  # ---------------- 二、单项选择题 ----------------
  {"y": "2023-24-1", "paper": "甲A", "t": "choice", "n": 6,
   "stem": r"排列 $7543126$ 的逆序数为（　）。",
   "opts": [r"$13$", r"$14$", r"$15$", r"$16$"],
   "ans": r"C",
   "steps": r"从左到右统计每个数<b>右边比它小</b>的个数：<br>$7$：后面 $5,4,3,1,2,6$ 全比它小，计 $6$；<br>$5$：后面 $4,3,1,2$ 比它小（$6$ 不比它小），计 $4$；<br>$4$：后面 $3,1,2$，计 $3$；<br>$3$：后面 $1,2$，计 $2$；<br>$1,2,6$：后面都没有更小的，计 $0$。<br>合计 $\tau=6+4+3+2=15$，选 C。<br><b>要点</b>：逆序数按“每个元素与其右边较小者配对”计数最不易漏；$\tau=15$ 为奇数，故该排列是奇排列。",
   "kp": ["permutation"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "choice", "n": 7,
   "stem": r"设矩阵 $A,B$ 为 $n$ 阶可逆矩阵，下列说法正确的是（　）。",
   "opts": [r"$\lvert A+B\rvert=\lvert A\rvert+\lvert B\rvert$",
            r"$AB=BA$",
            r"$\lvert AB\rvert=\lvert BA\rvert$",
            r"$(A+B)^{-1}=A^{-1}+B^{-1}$"],
   "ans": r"C",
   "steps": r"逐项判断：<br>A 错：行列式对加法没有线性性，反例 $A=E,B=-E$（$n=2$）时 $\lvert A+B\rvert=0$，而 $\lvert A\rvert+\lvert B\rvert=2$。<br>B 错：矩阵乘法一般不可交换，反例 $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$，$B=\begin{pmatrix}0&1\\1&0\end{pmatrix}$，$AB\neq BA$。<br>C 对：$\lvert AB\rvert=\lvert A\rvert\lvert B\rvert=\lvert B\rvert\lvert A\rvert=\lvert BA\rvert$，只用到 $A,B$ 同阶且都方。<br>D 错：逆没有分配律，$A=B=E$ 时左边 $(2E)^{-1}=\frac12E$，右边 $2E$。<br><b>要点</b>：$\lvert AB\rvert=\lvert BA\rvert$ 恒成立，但 $AB=BA$ 一般不成立——“数值相等”与“矩阵相等”要分清。",
   "kp": ["determinant-prop", "matrix-op"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "choice", "n": 8,
   "stem": r"若矩阵 $A,B$ 相似，下列说法不正确的是（　）。",
   "opts": [r"$R(A)=R(B)$",
            r"$A,B$ 具有相同的特征值",
            r"$\lvert A\rvert=\lvert B\rvert$",
            r"$A,B$ 中相同特征值所对应的特征向量相同"],
   "ans": r"D",
   "steps": r"相似即存在可逆 $P$ 使 $B=P^{-1}AP$。<br>特征多项式：$\lvert\lambda E-B\rvert=\lvert P^{-1}(\lambda E-A)P\rvert=\lvert\lambda E-A\rvert$，故特征值相同，B 对；由特征值之积等于行列式得 $\lvert A\rvert=\lvert B\rvert$，C 对；左乘、右乘可逆矩阵不改变秩，$R(B)=R(A)$，A 对。<br>D 错：若 $Ax=\lambda x$，则 $B(P^{-1}x)=P^{-1}Ax=\lambda(P^{-1}x)$，可见 $B$ 的特征向量是 $P^{-1}x$，一般不是 $x$。反例：$A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，$P=\begin{pmatrix}1&1\\1&2\end{pmatrix}$，$B=P^{-1}AP=\begin{pmatrix}0&-2\\1&3\end{pmatrix}$；$\lambda=1$ 时 $A$ 的特征向量为 $(1,0)^{\mathrm T}$，$B$ 的为 $(2,-1)^{\mathrm T}$。<br><b>要点</b>：相似只保“特征值”，特征向量要经过 $P^{-1}$ 变换。",
   "kp": ["similar", "eigen-prop"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "choice", "n": 9,
   "stem": r"设 $\xi_1,\xi_2,\xi_3,\xi_4$ 是一组线性无关的向量，则下面的向量组是线性相关的是（　）。",
   "opts": [r"$\xi_1,\ \xi_2+\xi_1,\ \xi_3+\xi_1,\ \xi_4+\xi_1$",
            r"$\xi_1+\xi_4,\ \xi_2+\xi_1,\ \xi_3+\xi_2,\ \xi_4+\xi_3$",
            r"$\xi_1+2\xi_2,\ \xi_2+2\xi_3,\ \xi_3+2\xi_4,\ \xi_4+2\xi_1$",
            r"$\xi_1,\ \xi_2,\ \xi_3+\xi_1,\ \xi_4+\xi_2$"],
   "ans": r"B",
   "steps": r"$\xi$ 组无关，故以 $\xi$ 为基，把每组向量写成坐标列、按列摆成 $4\times4$ 矩阵 $C$，向量组相关 $\iff\lvert C\rvert=0$。<br>A：列为 $e_1,\ e_1+e_2,\ e_1+e_3,\ e_1+e_4$，是上三角阵（对角全 $1$），$\lvert C\rvert=1\neq0$，无关。<br>B：列为 $e_1+e_4,\ e_1+e_2,\ e_2+e_3,\ e_3+e_4$，直接凑：$(e_1+e_4)-(e_1+e_2)+(e_2+e_3)-(e_3+e_4)=0$，即 $v_1-v_2+v_3-v_4=0$，相关，选 B（$\lvert C\rvert=0$）。<br>C：列为 $e_1+2e_2,\ e_2+2e_3,\ e_3+2e_4,\ e_4+2e_1$，$\lvert C\rvert=-15\neq0$，无关。<br>D：列为 $e_1,e_2,e_3+e_1,e_4+e_2$，$\lvert C\rvert=1\neq0$，无关。<br><b>要点</b>：在已知基下用“系数列的行列式（秩）”判断相关性；“凑一个等于零的非平凡组合”往往更快。",
   "kp": ["vector-dep"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "choice", "n": 10,
   "stem": r"若由 $AB=AC$ 必能推出 $B=C$（$A,B,C$ 均为 $n$ 阶方阵），则矩阵 $A$ 满足（　）。",
   "opts": [r"$\lvert A\rvert\neq0$", r"$\lvert A\rvert=0$", r"$A=O$", r"$A\neq O$"],
   "ans": r"A",
   "steps": r"$AB=AC\iff A(B-C)=O$，问题变成“$AX=O$ 能否推出 $X=O$”。<br>若 $\lvert A\rvert\neq0$，$A$ 可逆，左乘 $A^{-1}$ 得 $B-C=O$，即 $B=C$，故 A 充分。<br>反之若 $\lvert A\rvert=0$，$A$ 不可逆，齐次方程组 $Ax=0$ 有非零解 $x_0$，取 $B=x_0x_0^{\mathrm T}\neq O$、$C=O$，则 $AB=Ax_0x_0^{\mathrm T}=O=AC$ 而 $B\neq C$，故 $\lvert A\rvert=0$ 不行。<br>C 错：$A=O$ 时对任何 $B,C$ 都有 $AB=AC$；D 错：$A=\mathrm{diag}(1,0)\neq O$ 但 $\lvert A\rvert=0$，也不能消去。<br><b>要点</b>：乘法消去律成立 $\iff A$ 可逆（满秩），因为是 $A$ 的零空间为 $\{0\}$。",
   "kp": ["inverse-matrix", "system-structure"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "choice", "n": 11,
   "stem": r"设 $A$ 为 $m\times n$ 矩阵，$B$ 为 $n\times m$ 矩阵，则线性方程组 $ABx=0$（　）。",
   "opts": [r"当 $n\gt m$ 时仅有零解", r"当 $n\gt m$ 时必有非零解",
            r"当 $m\gt n$ 时仅有零解", r"当 $m\gt n$ 时必有非零解"],
   "ans": r"D",
   "steps": r"$AB$ 是 $m$ 阶方阵，方程组 $ABx=0$ 有 $m$ 个未知量，有非零解 $\iff r(AB)\lt m$。<br>关键不等式：$r(AB)\leq\min\{r(A),r(B)\}\leq\min\{m,n\}$。<br>当 $m\gt n$ 时 $r(AB)\leq n\lt m$，故必有非零解，D 对（C 错）。<br>当 $n\gt m$ 时只能得 $r(AB)\leq m$，可能取等号。反例 $m=1,n=2$：$A=(1,0)$，$B=(1,0)^{\mathrm T}$，$AB=(1)$ 可逆，$ABx=0$ 只有零解，可见“$n\gt m$ 必有非零解”不成立（A、B 都错）。<br><b>要点</b>：未知量个数看 $AB$ 的阶数 $m$；乘积的秩不超过两个因子的秩，这是“必有非零解”的唯一来源。",
   "kp": ["rank-ineq", "system-structure"]},

  # ---------------- 三、填空题 ----------------
  {"y": "2023-24-1", "paper": "甲A", "t": "fill", "n": 12,
   "stem": r"设 $3$ 是矩阵 $A$ 的一个特征值，且 $A$ 可逆，则 $E+2A^{-1}$ 的一个特征值是 ______。",
   "opts": [], "ans": r"$\dfrac53$",
   "steps": r"设 $Ax=3x$（$x\neq0$）。因 $A$ 可逆，$3\neq0$；两边左乘 $A^{-1}$ 得 $x=3A^{-1}x$，即 $A^{-1}x=\frac13x$。<br>于是 $(E+2A^{-1})x=x+2\cdot\frac13x=\frac53x$，所以 $\frac53$ 是 $E+2A^{-1}$ 的特征值（特征向量仍是 $x$）。<br>一般结论：若 $\lambda$ 是 $A$ 的特征值、$f$ 为多项式/有理式（分母不为零），则 $f(\lambda)$ 是 $f(A)$ 的特征值；此处 $f(t)=1+\frac2t$，$f(3)=1+\frac23=\frac53$。<br><b>要点</b>：$A^{-1}$ 的特征值是 $\frac1\lambda$，一步代公式即可，注意题干“一个特征值”说明只要求写出一个。",
   "kp": ["eigen-prop"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "fill", "n": 13,
   "stem": r"设 $A$ 为三阶方阵，且有 $\lvert A-3E\rvert=\lvert A+2E\rvert=\lvert A-2E\rvert=0$，则 $\lvert A\rvert=$ ______。",
   "opts": [], "ans": r"$-12$",
   "steps": r"$\lvert\lambda E-A\rvert=0$ 的根就是特征值；而 $\lvert A-\lambda E\rvert=(-1)^n\lvert\lambda E-A\rvert$，零点完全相同。<br>由 $\lvert A-3E\rvert=0$ 得 $\lambda=3$ 是特征值；由 $\lvert A+2E\rvert=\lvert A-(-2)E\rvert=0$ 得 $\lambda=-2$；由 $\lvert A-2E\rvert=0$ 得 $\lambda=2$。<br>三阶方阵恰有 $3$ 个特征值（计重数），故特征值就是 $3,-2,2$，于是 $\lvert A\rvert=3\times(-2)\times2=-12$。<br><b>要点</b>：$\lvert A\rvert$ 等于全部特征值之积，$\mathrm{tr}(A)$ 等于全部特征值之和；见到 $\lvert A-kE\rvert=0$ 就立刻翻译成“$k$ 是特征值”。",
   "kp": ["eigen-prop", "determinant-calc"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "fill", "n": 14,
   "stem": r"已知 $A=\begin{pmatrix}1&6&6\\0&3&4\\1&3&1\end{pmatrix}$，则 $\lvert A^{*}\rvert=$ ______。",
   "opts": [], "ans": r"$9$",
   "steps": r"先算 $\lvert A\rvert$（按第 1 行展开）：$\lvert A\rvert=1\cdot(3\cdot1-4\cdot3)-6\cdot(0\cdot1-4\cdot1)+6\cdot(0\cdot3-3\cdot1)=(3-12)-6\cdot(-4)+6\cdot(-3)=-9+24-18=-3$。<br>由 $AA^{*}=\lvert A\rvert E$ 两边取行列式：$\lvert A\rvert\lvert A^{*}\rvert=\lvert A\rvert^{3}$，$\lvert A\rvert=-3\neq0$，故 $\lvert A^{*}\rvert=\lvert A\rvert^{2}=9$。<br>一般公式：$n$ 阶时 $\lvert A^{*}\rvert=\lvert A\rvert^{\,n-1}$，本题 $n=3$ 即 $\lvert A\rvert^{2}$。<br><b>要点</b>：负的行列式平方后变正，别答成 $-9$；伴随矩阵的行列式不要与 $\lvert A\rvert$ 混。",
   "kp": ["adjugate", "determinant-calc"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "fill", "n": 15,
   "stem": r"已知向量组 $a_1=(1,2,4)^{\mathrm T},\ a_2=(4,7,11)^{\mathrm T},\ a_3=(3,8,a)^{\mathrm T}$ 线性相关，则 $a=$ ______。",
   "opts": [], "ans": r"$22$",
   "steps": r"三个 $3$ 维向量线性相关 $\iff$ 以它们为列的行列式为零。<br>$D=\begin{vmatrix}1&4&3\\2&7&8\\4&11&a\end{vmatrix}=1\cdot(7a-88)-4\cdot(2a-32)+3\cdot(22-28)$<br>$=(7a-88)+(-8a+128)+(-18)=-a+22$。<br>令 $D=0$ 得 $a=22$。<br>回代验算：$a=22$ 时解 $x_1a_1+x_2a_2=a_3$，由前两个分量 $x_1+4x_2=3,\ 2x_1+7x_2=8$ 得 $x_2=-2,\ x_1=11$，第三个分量 $11\cdot4+(-2)\cdot11=22$ ✓，即 $a_3=11a_1-2a_2$，确实相关。<br><b>要点</b>：$n$ 个 $n$ 维向量相关 $\iff$ 行列式为 $0$；求出参数后一定要回代检验组合系数。",
   "kp": ["vector-dep", "determinant-calc"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "fill", "n": 16,
   "stem": r"设 $A=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix}$，则 $R(A+E)+R(A-E)=$ ______。",
   "opts": [], "ans": r"$3$",
   "steps": r"先看 $A$ 的结构：它是交换第 $1$、$3$ 行的初等矩阵（对称的置换矩阵），交换两次回到单位阵，故 $A^{2}=E$，从而 $(A+E)(A-E)=A^{2}-E=O$。<br>用秩不等式：$R(A+E)+R(A-E)\leq n+R\big((A+E)(A-E)\big)=3+0=3$；又 $(A+E)-(A-E)=2E$ 给出 $R(A+E)+R(A-E)\geq R(2E)=3$。两边夹得和为 $3$。<br>直接验算：$A+E=\begin{pmatrix}1&0&1\\0&2&0\\1&0&1\end{pmatrix}$，第 $1$、$3$ 行相同，$R=2$；$A-E=\begin{pmatrix}-1&0&1\\0&0&0\\1&0&-1\end{pmatrix}$，只有一个非零行，$R=1$；和为 $3$ ✓。<br><b>要点</b>：$R(X)+R(Y)\geq R(X\pm Y)$ 与 $R(X)+R(Y)\leq n+R(XY)$ 是这类“秩之和”题的标准夹逼工具。<br>（卷面此处为公式图形，已按答案卷还原）",
   "kp": ["rank-ineq", "matrix-op"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "fill", "n": 17,
   "stem": r"设矩阵 $P=\begin{pmatrix}1&-1\\2&0\end{pmatrix}$，多项式 $f(x)=x^{2}+2x$，则 $f(P)=$ ______。",
   "opts": [], "ans": r"$\begin{pmatrix}1&-3\\6&-2\end{pmatrix}$",
   "steps": r"$f(P)=P^{2}+2P$（常数项为 $0$，无需补 $E$）。<br>$P^{2}=\begin{pmatrix}1&-1\\2&0\end{pmatrix}\begin{pmatrix}1&-1\\2&0\end{pmatrix}=\begin{pmatrix}1\cdot1+(-1)\cdot2&1\cdot(-1)+(-1)\cdot0\\2\cdot1+0\cdot2&2\cdot(-1)+0\cdot0\end{pmatrix}=\begin{pmatrix}-1&-1\\2&-2\end{pmatrix}$。<br>$2P=\begin{pmatrix}2&-2\\4&0\end{pmatrix}$，相加得 $f(P)=\begin{pmatrix}1&-3\\6&-2\end{pmatrix}$。<br>检验：$P$ 的特征值满足 $\lambda^{2}-\lambda-2=0$，即 $2,-1$；$f(2)=8,\ f(-1)=-1$。答案矩阵的迹 $=-1=8+(-1)$ ✓，行列式 $=1\cdot(-2)-(-3)\cdot6=16=8\cdot(-1)$ ✓。<br><b>要点</b>：矩阵多项式逐项用矩阵乘法算；若有常数项要乘 $E$ 而不是常数 $1$。",
   "kp": ["matrix-power", "matrix-op"]},

  # ---------------- 四、计算与证明题 ----------------
  {"y": "2023-24-1", "paper": "甲A", "t": "big", "n": 18,
   "stem": r"（8 分）计算行列式 $D=\begin{vmatrix}1+a&2&3&4\\1&2+b&3&4\\1&2&3+b&4\\1&2&3&4+a\end{vmatrix}$。",
   "opts": [], "ans": r"$D=a^{2}b^{2}+5a^{2}b+5ab^{2}=ab(ab+5a+5b)$",
   "steps": r"<b>第 1 步（先处理退化情形）</b>：若 $a=0$，第 $1$、$4$ 行都是 $(1,2,3,4)$，$D=0$；若 $b=0$，第 $2$、$3$ 行都是 $(1,2,3,4)$，$D=0$。下面设 $ab\neq0$。<br><b>第 2 步（行减第一行造零）</b>：$r_2-r_1,\ r_3-r_1,\ r_4-r_1$：<br>$D=\begin{vmatrix}1+a&2&3&4\\-a&b&0&0\\-a&0&b&0\\-a&0&0&a\end{vmatrix}$。<br><b>第 3 步（按 $1+3$ 分块，用 Schur 公式）</b>：记 $C=\mathrm{diag}(b,b,a)$，$v=(2,3,4)$，$u=(-a,-a,-a)^{\mathrm T}$，则 $D=\det\begin{pmatrix}1+a&v\\u&C\end{pmatrix}=\lvert C\rvert\big(1+a-v^{\mathrm T}C^{-1}u\big)$。<br>$\lvert C\rvert=ab^{2}$；$-v^{\mathrm T}C^{-1}u=2\cdot\frac{a}{b}+3\cdot\frac{a}{b}+4\cdot\frac{a}{a}=\frac{5a}{b}+4$。<br>故 $D=ab^{2}\big(1+a+\frac{5a}{b}+4\big)=ab^{2}\big(a+5+\frac{5a}{b}\big)=a^{2}b^{2}+5ab^{2}+5a^{2}b$。<br><b>第 4 步（答案与检验）</b>：$D=ab(ab+5a+5b)$。取 $a=b=1$ 验算：直接算四阶行列式得 $11$，公式给 $1+5+5=11$ ✓；$ab=0$ 时公式也给 $0$，与第 1 步一致。<br><b>要点</b>：各行只差对角线元素时，“行减第一行”能造出大片零，再用分块（Schur）公式一步到位；也可记 $\det\big(\mathrm{diag}+uv^{\mathrm T}\big)=\det(\mathrm{diag})\big(1+v^{\mathrm T}\mathrm{diag}^{-1}u\big)$。",
   "kp": ["determinant-calc", "block-matrix"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "big", "n": 19,
   "stem": r"（8 分）设方阵 $A$ 满足等式 $A^{2}+2A-2E=O$，试证明：$A$ 和 $A-E$ 都可逆，并求它们的逆矩阵。",
   "opts": [], "ans": r"$A^{-1}=\frac12(A+2E)=\frac12A+E$，$(A-E)^{-1}=-(A+3E)=-A-3E$",
   "steps": r"<b>(1) 证 $A$ 可逆并求 $A^{-1}$</b>：把已知式移项成 $A^{2}+2A=2E$，左边提公因子：$A(A+2E)=2E$，即 $A\cdot\frac12(A+2E)=E$。<br>由“同阶方阵 $XY=E\Rightarrow X$ 可逆且 $X^{-1}=Y$”，得 $A$ 可逆，且 $A^{-1}=\frac12(A+2E)=\frac12A+E$。<br>验算：$A\big(\frac12A+E\big)=\frac12A^{2}+A=\frac12(A^{2}+2A)=\frac12\cdot2E=E$ ✓。<br><b>(2) 证 $A-E$ 可逆并求逆</b>：要凑出因子 $A-E$，把常数项从 $-2E$ 改成 $-3E$：$A^{2}+2A-3E=-E$，而 $A^{2}+2A-3E=(A-E)(A+3E)$（展开验证：$A^{2}+3A-A-3E$ ✓）。<br>故 $(A-E)(A+3E)=-E$，即 $(A-E)\cdot\big(-(A+3E)\big)=E$，所以 $A-E$ 可逆，$(A-E)^{-1}=-(A+3E)=-A-3E$。<br><b>(3) 检验</b>：把两个答案代回乘积：$A\cdot\frac12(A+2E)=\frac12(A^{2}+2A)=\frac12\cdot2E=E$ ✓；$(A-E)\cdot\big(-(A+3E)\big)=-(A^{2}+2A-3E)=-\big[(A^{2}+2A-2E)-E\big]=-(-E)=E$ ✓。<br><b>要点</b>：证“$X$ 可逆并求 $X^{-1}$”的固定套路是把已知等式配成 $X\cdot Y=kE$（$k\neq0$），则 $X^{-1}=\frac1kY$；展开时只能用 $A$ 的多项式彼此可交换。",
   "kp": ["proof-invertible", "inverse-matrix"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "big", "n": 20,
   "stem": r"（8 分）设 $P^{-1}AP=B$，其中 $P=\begin{pmatrix}-1&-1\\1&2\end{pmatrix}$，$B=\begin{pmatrix}-1&0\\0&2\end{pmatrix}$，求 $A^{10}$。",
   "opts": [], "ans": r"$A^{10}=\begin{pmatrix}-2^{10}+2&-2^{10}+1\\2^{11}-2&2^{11}-1\end{pmatrix}=\begin{pmatrix}-1022&-1023\\2046&2047\end{pmatrix}$",
   "steps": r"<b>第 1 步（求 $P^{-1}$）</b>：$\lvert P\rvert=(-1)\cdot2-(-1)\cdot1=-1$，故 $P^{-1}=\frac{1}{-1}\begin{pmatrix}2&1\\-1&-1\end{pmatrix}=\begin{pmatrix}-2&-1\\1&1\end{pmatrix}$，验算 $PP^{-1}=E$ ✓。<br><b>第 2 步（把幂搬到对角阵上）</b>：由 $P^{-1}AP=B$ 得 $A=PBP^{-1}$，于是<br>$A^{10}=(PBP^{-1})(PBP^{-1})\cdots(PBP^{-1})=PB^{10}P^{-1}$（中间的 $P^{-1}P=E$ 全部消掉）。<br>$B$ 是对角阵，$B^{10}=\mathrm{diag}\big((-1)^{10},2^{10}\big)=\mathrm{diag}(1,1024)$。<br><b>第 3 步（先算 $PB^{10}$）</b>：$\begin{pmatrix}-1&-1\\1&2\end{pmatrix}\begin{pmatrix}1&0\\0&1024\end{pmatrix}=\begin{pmatrix}-1&-1024\\1&2048\end{pmatrix}=\begin{pmatrix}-1&-2^{10}\\1&2^{11}\end{pmatrix}$。<br><b>第 4 步（再右乘 $P^{-1}$）</b>：第 $1$ 行：$(-1)(-2)+(-2^{10})\cdot1=2-1024=-1022$，$(-1)(-1)+(-2^{10})\cdot1=1-1024=-1023$；第 $2$ 行：$1\cdot(-2)+2^{11}=2046$，$1\cdot(-1)+2^{11}=2047$。<br>故 $A^{10}=\begin{pmatrix}-1022&-1023\\2046&2047\end{pmatrix}$。<br><b>验算</b>：$A=PBP^{-1}=\begin{pmatrix}-4&-3\\6&5\end{pmatrix}$，$\mathrm{tr}A=1=-1+2$ ✓，$\lvert A\rvert=-20+18=-2=(-1)\cdot2$ ✓；结果矩阵 $\mathrm{tr}=1025=1+2^{10}$ ✓，$\lvert\cdot\rvert=1024=1\cdot2^{10}$ ✓。<br><b>要点</b>：相似矩阵的幂用 $A^{k}=PB^{k}P^{-1}$；对角阵求幂只把对角元取幂，$(-1)^{10}=1$ 别漏正负。",
   "kp": ["matrix-power", "similar"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "big", "n": 21,
   "stem": r"（10 分）已知矩阵 $A=\begin{pmatrix}-2&-2&1\\2&x&-2\\0&0&-2\end{pmatrix}$ 与矩阵 $B=\begin{pmatrix}2&0&0\\0&-1&0\\0&0&y\end{pmatrix}$ 相似，(1) 求 $x,y$ 的值；(2) 求矩阵 $P$，使得 $A=P^{-1}BP$。",
   "opts": [], "ans": r"(1) $x=3,\ y=-2$；(2) $P=\begin{pmatrix}-\frac13&-\frac23&\frac14\\ \frac23&\frac13&0\\ 0&0&\frac14\end{pmatrix}$（$P$ 不唯一）",
   "steps": r"<b>(1) 用相似不变量定 $x,y$</b>：相似则迹、行列式都相同。<br>迹：$x-4=1+y$，即 $x-y=5$ ①<br>行列式：按第 $3$ 行展开，$\lvert A\rvert=(-2)(-2x+4)=4x-8$，$\lvert B\rvert=-2y$，即 $2x+y=4$ ②<br>联立得 $x=3,\ y=-2$。<br>回代检验：$A=\begin{pmatrix}-2&-2&1\\2&3&-2\\0&0&-2\end{pmatrix}$，$\lvert\lambda E-A\rvert=(\lambda+2)(\lambda^{2}-\lambda-2)=(\lambda+2)(\lambda-2)(\lambda+1)$，特征值 $-2,-1,2$，与 $B=\mathrm{diag}(2,-1,-2)$ 一致 ✓。<br><b>(2) 求 $A$ 的特征向量</b>：<br>$\lambda=2$：$A-2E=\begin{pmatrix}-4&-2&1\\2&1&-2\\0&0&-4\end{pmatrix}$，得 $x_3=0,\ 2x_1+x_2=0$，取 $v_1=(1,-2,0)^{\mathrm T}$；<br>$\lambda=-1$：$A+E=\begin{pmatrix}-1&-2&1\\2&4&-2\\0&0&-1\end{pmatrix}$，得 $x_3=0,\ x_1+2x_2=0$，取 $v_2=(2,-1,0)^{\mathrm T}$；<br>$\lambda=-2$：$A+2E=\begin{pmatrix}0&-2&1\\2&5&-2\\0&0&0\end{pmatrix}$，得 $x_3=2x_2,\ 2x_1+5x_2-2x_3=0$ 即 $2x_1+x_2=0$，取 $v_3=(-1,2,4)^{\mathrm T}$。<br>令 $Q=(v_1,v_2,v_3)$（$\lvert Q\rvert=12$），则 $AQ=Q\,\mathrm{diag}(2,-1,-2)=QB$，即 $Q^{-1}AQ=B$。题目要的是 $A=P^{-1}BP$，方向相反：由 $AQ=QB$ 得 $A=Q^{-1}BQ$，故 $P=Q^{-1}$。<br>对 $(Q\mid E)$ 作行变换得 $P=Q^{-1}=\begin{pmatrix}-\frac13&-\frac23&\frac14\\\frac23&\frac13&0\\0&0&\frac14\end{pmatrix}$。<br><b>验算</b>：算得 $PA=BP=\begin{pmatrix}-\frac23&-\frac43&\frac12\\-\frac23&-\frac13&0\\0&0&-\frac12\end{pmatrix}$ ✓。<br><b>要点</b>：$P^{-1}$ 的<b>列</b>是 $A$ 的特征向量，列序须与 $B$ 对角元 $(2,-1,-2)$ 对应；特征向量与 $P$ 都不唯一。",
   "kp": ["similar-param", "eigenvalue", "diagonalize"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "big", "n": 22,
   "stem": r"（10 分）求向量组 $\alpha_1=(1,-1,2,4)^{\mathrm T},\ \alpha_2=(0,3,1,2)^{\mathrm T},\ \alpha_3=(3,0,7,2)^{\mathrm T},\ \alpha_4=(1,-1,2,0)^{\mathrm T},\ \alpha_5=(2,1,5,6)^{\mathrm T}$ 的秩与一个极大线性无关组，并用极大线性无关组表示其余向量。",
   "opts": [], "ans": r"秩 $R=3$；极大无关组 $\alpha_1,\alpha_2,\alpha_3$，且 $\alpha_4=-\frac13\alpha_2+\frac13\alpha_3$，$\alpha_5=\alpha_1+\frac23\alpha_2+\frac13\alpha_3$",
   "steps": r"<b>第 1 步（把向量按列摆成矩阵）</b>：$M=(\alpha_1,\alpha_2,\alpha_3,\alpha_4,\alpha_5)=\begin{pmatrix}1&0&3&1&2\\-1&3&0&-1&1\\2&1&7&2&5\\4&2&2&0&6\end{pmatrix}$。<br><b>第 2 步（消第 1 列）</b>：$r_2+r_1,\ r_3-2r_1,\ r_4-4r_1$：<br>$\to\begin{pmatrix}1&0&3&1&2\\0&3&3&0&3\\0&1&1&0&1\\0&2&-10&-4&-2\end{pmatrix}$。<br><b>第 3 步（消第 2 列）</b>：$r_2-3r_3,\ r_4-2r_3$：<br>$\to\begin{pmatrix}1&0&3&1&2\\0&0&0&0&0\\0&1&1&0&1\\0&0&-12&-4&-4\end{pmatrix}\xrightarrow{r_2\leftrightarrow r_3}\begin{pmatrix}1&0&3&1&2\\0&1&1&0&1\\0&0&-12&-4&-4\\0&0&0&0&0\end{pmatrix}$。<br><b>第 4 步（化行最简形）</b>：$r_3\div(-12)$，再 $r_1-3r_3,\ r_2-r_3$：<br>$\to\begin{pmatrix}1&0&0&0&1\\0&1&0&-\frac13&\frac23\\0&0&1&\frac13&\frac13\\0&0&0&0&0\end{pmatrix}$。<br><b>第 5 步（读结论）</b>：非零行 $3$ 行，故秩为 $3$；主元在第 $1,2,3$ 列，故 $\alpha_1,\alpha_2,\alpha_3$ 是一组极大线性无关组。<br>第 $4$ 列给出 $\alpha_4=-\frac13\alpha_2+\frac13\alpha_3$；第 $5$ 列给出 $\alpha_5=\alpha_1+\frac23\alpha_2+\frac13\alpha_3$。<br><b>第 6 步（验算）</b>：$-\frac13(0,3,1,2)+\frac13(3,0,7,2)=(1,-1,2,0)=\alpha_4$ ✓；$(1,-1,2,4)+\frac23(0,3,1,2)+\frac13(3,0,7,2)=(2,1,5,6)=\alpha_5$ ✓。<br><b>要点</b>：必须按列摆矩阵、只作行变换（列变换会破坏列间的线性关系）；行最简形中非零行数即秩，主元列对应极大无关组，其余列的分量就是表示系数。",
   "kp": ["vector-max", "vector-represent", "rank-basic"]},

  {"y": "2023-24-1", "paper": "甲A", "t": "big", "n": 23,
   "stem": r"（10 分）试讨论：当 $\lambda$ 为何值时，线性方程组 $\begin{cases}\lambda x_1+x_2+x_3=\lambda-3\\ x_1+\lambda x_2+x_3=-2\\ x_1+x_2+\lambda x_3=-2\end{cases}$ 有唯一解、有无穷多解、无解？并在有无穷多解时求出通解。",
   "opts": [], "ans": r"$\lambda\neq1$ 且 $\lambda\neq-2$ 时唯一解 $x=\Big(\frac{\lambda-1}{\lambda+2},\ -\frac{3}{\lambda+2},\ -\frac{3}{\lambda+2}\Big)^{\mathrm T}$；$\lambda=1$ 时无穷多解 $x=(-3,1,0)^{\mathrm T}+c_1(1,-1,0)^{\mathrm T}+c_2(1,0,-1)^{\mathrm T}$；$\lambda=-2$ 时无解",
   "steps": r"<b>第 1 步（系数行列式）</b>：$\lvert A\rvert=\begin{vmatrix}\lambda&1&1\\1&\lambda&1\\1&1&\lambda\end{vmatrix}$，三行加到第 $1$ 行提 $(\lambda+2)$，再 $r_2-r_1,\ r_3-r_1$ 得 $\lvert A\rvert=(\lambda+2)(\lambda-1)^{2}$。<br><b>第 2 步（唯一解）</b>：$\lambda\neq1$ 且 $\lambda\neq-2$ 时 $\lvert A\rvert\neq0$，由 Cramer 法则有唯一解。三式相加得 $(\lambda+2)(x_1+x_2+x_3)=\lambda-7$，即 $S=\frac{\lambda-7}{\lambda+2}$；第 $i$ 个方程可写成 $(\lambda-1)x_i+S=b_i$，故 $x_i=\frac{b_i-S}{\lambda-1}$：<br>$x_1=\frac{(\lambda-3)(\lambda+2)-(\lambda-7)}{(\lambda+2)(\lambda-1)}=\frac{(\lambda-1)^{2}}{(\lambda+2)(\lambda-1)}=\frac{\lambda-1}{\lambda+2}$，$x_2=x_3=\frac{-2(\lambda+2)-(\lambda-7)}{(\lambda+2)(\lambda-1)}=\frac{-3(\lambda-1)}{(\lambda+2)(\lambda-1)}=-\frac{3}{\lambda+2}$。<br><b>第 3 步（$\lambda=1$，无穷多解）</b>：三个方程都退化为 $x_1+x_2+x_3=-2$，$r(A)=r(A\mid b)=1\lt3$，自由未知量 $3-1=2$ 个。<br>特解取 $\eta=(-3,1,0)^{\mathrm T}$（$-3+1+0=-2$ ✓）；齐次方程组 $x_1+x_2+x_3=0$ 的基础解系 $\xi_1=(1,-1,0)^{\mathrm T},\ \xi_2=(1,0,-1)^{\mathrm T}$。<br>通解 $x=\eta+c_1\xi_1+c_2\xi_2$，$c_1,c_2$ 为任意常数。<br><b>第 4 步（$\lambda=-2$，无解）</b>：此时 $(A\mid b)=\begin{pmatrix}-2&1&1&-5\\1&-2&1&-2\\1&1&-2&-2\end{pmatrix}$，$r_1+r_2+r_3$ 得 $(0,0,0\mid-9)$，即 $0=-9$，矛盾（等价地 $r(A)=2\lt r(A\mid b)=3$），故无解。<br><b>第 5 步（验算）</b>：$\lambda=3$ 时公式给 $x=(\frac25,-\frac35,-\frac35)^{\mathrm T}$，代回第二式 $\frac25-\frac95-\frac35=-2$ ✓。<br><b>要点</b>：方阵情形先算 $\lvert A\rvert$：非零即唯一解（可用 Cramer 写出），为零再代具体 $\lambda$ 比较 $r(A)$ 与 $r(A\mid b)$；$\lambda=1$ 三方程重合（无穷多解），$\lambda=-2$ 出现 $0=-9$（无解）。",
   "kp": ["system-param", "system-solve", "system-structure"]},
]
