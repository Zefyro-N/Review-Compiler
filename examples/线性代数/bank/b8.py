# -*- coding: utf-8 -*-
"""往届试卷补充：2023-2024(2) 甲卷A 客观题 + 2022-2023(2) 甲卷A 客观题
来源：E:\\Note\\线性代数\\往届试卷补充 下的试卷 PDF 与参考答案 PDF。
PDF 中公式为图片/矢量，公式部分按答案卷与实算复核后录入。"""

QS = [
  # ===================== 2023-2024 学年第二学期 甲卷(A) =====================
  # 一、判断题
  {"y": "2023-24-2", "paper": "甲A", "t": "judge", "n": 1,
   "stem": r"设 $A,B$ 都为 $n$ 阶方阵，则 $|A+B|=|A|+|B|$。",
   "opts": [], "ans": r"错误",
   "steps": r"行列式对加法<b>不</b>满足线性。反例：$A=E,\ B=-E$，则 $|A+B|=|O|=0$，而 $|A|+|B|=1+(-1)^n$，$n$ 为偶数时等于 2，两者不等。只有当 $A,B$ 之一为零矩阵等特殊情形才可能成立。",
   "kp": ["determinant-prop"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "judge", "n": 2,
   "stem": r"设 $A,B$ 都为 $n$ 阶方阵，$A^2=AB$，$|A|\neq0$，则 $A=B$。",
   "opts": [], "ans": r"正确",
   "steps": r"$A^2=AB\Rightarrow A(A-B)=O$。因为 $|A|\neq0$，$A$ 可逆，两边左乘 $A^{-1}$ 得 $A-B=O$，即 $A=B$。注意：没有 $|A|\neq0$ 时结论不成立（$A=O$ 时 $B$ 任意）。",
   "kp": ["matrix-op", "inverse-matrix"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "judge", "n": 3,
   "stem": r"若向量组 $\alpha_1,\alpha_2,\cdots,\alpha_s$ 线性无关，则其任一部分组必线性无关。",
   "opts": [], "ans": r"正确",
   "steps": r"这是线性无关的基本性质：整体无关必部分无关（反之不成立——部分无关推不出整体无关）。理由：若某部分组线性相关，给它补上其余向量后整组也线性相关，矛盾。",
   "kp": ["vector-dep"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "judge", "n": 4,
   "stem": r"若 $r(A_{m\times n})=n$，则非齐次线性方程组 $Ax=b$ 有唯一解。",
   "opts": [], "ans": r"错误",
   "steps": r"$r(A)=n$ 只说明 $A$ 列满秩，能保证<b>若有解则唯一</b>，但不能保证有解；有解还需 $r(A)=r(A,b)$。反例：$A=\begin{pmatrix}1\\1\end{pmatrix}$，$b=\begin{pmatrix}1\\0\end{pmatrix}$，$r(A)=1=n$，但方程组无解。",
   "kp": ["system-structure"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "judge", "n": 5,
   "stem": r"如果 $n$ 阶方阵 $A$ 的 $n$ 个特征值全为零，则 $A$ 是零矩阵。",
   "opts": [], "ans": r"错误",
   "steps": r"特征值全为 0 只能推出 $A$ 不可逆、$|A|=0$，推不出 $A=O$。反例：$A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$，特征值全为 0，但 $A\neq O$。（这类方阵的特征值全为 0 ⇔ 幂零。）",
   "kp": ["eigenvalue"]},

  # 二、单项选择题
  {"y": "2023-24-2", "paper": "甲A", "t": "choice", "n": 6,
   "stem": r"如果 $\begin{vmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{vmatrix}=1$，则 $\begin{vmatrix}a_{11}&2a_{13}-5a_{11}&3a_{12}\\a_{21}&2a_{23}-5a_{21}&3a_{22}\\a_{31}&2a_{33}-5a_{31}&3a_{32}\end{vmatrix}=(\quad)$。",
   "opts": [r"$-15$", r"$9$", r"$-9$", r"$-6$"], "ans": r"D",
   "steps": r"新矩阵的第 2 列 $=2c_3-5c_1$，第 3 列 $=3c_2$（$c_i$ 为原列）。<br>$|c_1,\ 2c_3-5c_1,\ 3c_2|=3\,|c_1,\ 2c_3-5c_1,\ c_2|=3\big(2|c_1,c_3,c_2|-5|c_1,c_1,c_2|\big)$。<br>$|c_1,c_1,c_2|=0$；$|c_1,c_3,c_2|=-|c_1,c_2,c_3|=-1$。故原式 $=3\times2\times(-1)=-6$。",
   "kp": ["determinant-prop"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "choice", "n": 7,
   "stem": r"设 $A$ 是 3 阶方阵，将 $A$ 的第 1 列与第 2 列交换得 $B$，再把 $B$ 的第 2 列加到第 3 列得 $C$，则满足 $AQ=C$ 的可逆矩阵 $Q$ 为（　）。",
   "opts": [r"$\begin{pmatrix}0&1&0\\1&0&0\\1&0&1\end{pmatrix}$",
            r"$\begin{pmatrix}0&1&1\\1&0&0\\0&0&1\end{pmatrix}$",
            r"$\begin{pmatrix}0&1&0\\1&0&0\\0&1&1\end{pmatrix}$",
            r"$\begin{pmatrix}0&1&0\\1&0&1\\0&0&1\end{pmatrix}$"], "ans": r"B",
   "steps": r"交换第 1、2 列相当于右乘 $S=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix}$，故 $B=AS$；把第 2 列加到第 3 列相当于右乘 $T=\begin{pmatrix}1&0&0\\0&1&1\\0&0&1\end{pmatrix}$，故 $C=BT=AST$。<br>所以 $Q=ST=\begin{pmatrix}0&1&1\\1&0&0\\0&0&1\end{pmatrix}$。<br>口诀：列变换一律<b>右乘</b>初等矩阵，且先做的在左边。",
   "kp": ["elementary"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "choice", "n": 8,
   "stem": r"设 $A$ 为 $n$ 阶方阵，$A^{*}$ 为 $A$ 的伴随矩阵，则（　）。",
   "opts": [r"$|A^{*}|=|A|^{\,n-1}$", r"$|A^{*}|=|A|$", r"$|A^{*}|=|A|^{\,n+1}$", r"$|A^{*}|=|A|^{-1}$"],
   "ans": r"A",
   "steps": r"由 $AA^{*}=|A|E$ 两边取行列式：$|A|\,|A^{*}|=|A|^{n}$。当 $|A|\neq0$ 时 $|A^{*}|=|A|^{n-1}$；当 $|A|=0$ 时 $r(A)\le n-1$，$A^{*}$ 至多秩 1，$|A^{*}|=0$，而 $|A|^{n-1}=0$（$n\ge2$），仍成立。故 $|A^{*}|=|A|^{n-1}$。",
   "kp": ["adjugate"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "choice", "n": 9,
   "stem": r"设 $A$ 为四阶矩阵，$r(A)=2$，则 $r(A^{*})=(\quad)$。",
   "opts": [r"$0$", r"$1$", r"$2$", r"$3$"], "ans": r"A",
   "steps": r"伴随矩阵秩的三分法（$n\ge2$）：$r(A)=n$ 时 $r(A^{*})=n$；$r(A)=n-1$ 时 $r(A^{*})=1$；$r(A)\le n-2$ 时 $r(A^{*})=0$。<br>本题 $n=4$，$r(A)=2=n-2$，落在第三种情形，故 $r(A^{*})=0$。",
   "kp": ["adjugate", "rank-ineq"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "choice", "n": 10,
   "stem": r"设 $\lambda=2$ 是可逆矩阵 $A$ 的一个特征值，则矩阵 $\left(\dfrac{1}{3}A^{2}\right)^{-1}$ 有一个特征值等于（　）。",
   "opts": [r"$\dfrac12$", r"$\dfrac14$", r"$\dfrac34$", r"$\dfrac43$"], "ans": r"C",
   "steps": r"$A$ 的特征值为 $\lambda$ ⇒ $A^{2}$ 的特征值为 $\lambda^{2}=4$ ⇒ $\dfrac13A^{2}$ 的特征值为 $\dfrac43$ ⇒ 其逆的特征值为 $\dfrac{3}{4}$。（可逆矩阵求逆：特征值取倒数；数乘：特征值乘 $k$。）",
   "kp": ["eigen-prop"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "choice", "n": 11,
   "stem": r"设 $A$ 是 $n$ 阶方阵，$r(A)=n-1$，$\xi_1,\xi_2$ 是 $AX=0$ 的两个不同的解，$k$ 是任意常数，则 $AX=0$ 的通解必是（　）。",
   "opts": [r"$k\xi_1$", r"$k\xi_2$", r"$k(\xi_1+\xi_2)$", r"$k(\xi_1-\xi_2)$"], "ans": r"D",
   "steps": r"$r(A)=n-1$ ⇒ 基础解系含 $n-(n-1)=1$ 个向量。$\xi_1\neq\xi_2$ 都是解，则 $\xi_1-\xi_2$ 仍是解且<b>非零</b>（因 $\xi_1\neq\xi_2$），可作为基础解系，故通解为 $k(\xi_1-\xi_2)$。<br>而 $\xi_1$、$\xi_2$ 本身可能是零向量（若其中一个取零解），$k(\xi_1+\xi_2)$ 可能是零向量（当 $\xi_1=-\xi_2$），都不能保证构成基础解系。",
   "kp": ["system-structure"]},

  # 三、填空题
  {"y": "2023-24-2", "paper": "甲A", "t": "fill", "n": 12,
   "stem": r"设 $A=\begin{pmatrix}0&0&2\\1&2&0\\3&5&0\end{pmatrix}$，则 $A^{-1}=$ ______。",
   "opts": [], "ans": r"$\begin{pmatrix}0&-5&2\\0&3&-1\\\frac12&0&0\end{pmatrix}$",
   "steps": r"$|A|=2\cdot(1\cdot5-2\cdot3)=2\times(-1)=-2\neq0$，可逆。<br>按 $|A|\neq0$ 用 $A^{-1}=\dfrac{1}{|A|}A^{*}$ 或初等行变换 $(A\mid E)\to(E\mid A^{-1})$，得 $A^{-1}=\begin{pmatrix}0&-5&2\\0&3&-1\\\frac12&0&0\end{pmatrix}$。<br>验算：第 1 行 $\times$ $A$ 的第 1 列 $=0\cdot0+(-5)\cdot1+2\cdot3=1$ ✓。",
   "kp": ["inverse-matrix"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "fill", "n": 13,
   "stem": r"设 $\alpha_1=(1,1,1)^{\mathrm T},\ \alpha_2=(1,2,3)^{\mathrm T},\ \alpha_3=(1,3,t)^{\mathrm T}$ 线性相关，则 $t=$ ______。",
   "opts": [], "ans": r"$5$",
   "steps": r"3 个 3 维向量线性相关 ⇔ 以它们为列的行列式为零：<br>$\begin{vmatrix}1&1&1\\1&2&3\\1&3&t\end{vmatrix}=\begin{vmatrix}1&1&1\\0&1&2\\0&2&t-1\end{vmatrix}=(t-1)-4=t-5=0$，故 $t=5$。",
   "kp": ["vector-dep"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "fill", "n": 14,
   "stem": r"设矩阵 $A=\begin{pmatrix}1&-2&-4\\-2&x&-2\\-4&-2&1\end{pmatrix}$ 与 $\Lambda=\mathrm{diag}(5,y,-4)$ 相似，则 $x=$ ______，$y=$ ______。",
   "opts": [], "ans": r"$x=4,\ y=5$",
   "steps": r"相似矩阵的迹、行列式相同，且特征值相同（即 $5,y,-4$ 就是 $A$ 的特征值）。<br>把 $\lambda=5$ 代入：$|5E-A|=0$；把 $\lambda=-4$ 代入：$|-4E-A|=0$，解得 $x=4$。<br>再由迹：$1+4+1=5+y-4\Rightarrow y=5$。（此时 $A$ 的特征值为 $5,5,-4$，$|A|=5\cdot5\cdot(-4)=-100$，与直接计算一致。）",
   "kp": ["similar-param"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "fill", "n": 15,
   "stem": r"已知矩阵 $A=\begin{pmatrix}1&1&2&-2\\1&3&-x&-2x\\1&-1&6&0\end{pmatrix}$ 的秩为 2，则 $x=$ ______。",
   "opts": [], "ans": r"$x=2$",
   "steps": r"秩为 2 说明第 3 行是第 1、2 行的线性组合：设 $r_3=ar_1+br_2$。<br>由第 1、2 分量：$a+b=1,\ a+3b=-1\Rightarrow b=-1,\ a=2$。<br>由第 3 分量：$2\cdot2+(-1)\cdot(-x)=6\Rightarrow x=2$。<br>代回第 4 分量检验：$2\times(-2)+(-1)\times(-2x)=-4+2x=0$ ✓。",
   "kp": ["rank-basic"]},

  {"y": "2023-24-2", "paper": "甲A", "t": "fill", "n": 16,
   "stem": r"四阶方阵 $A$ 的伴随矩阵 $A^{*}$ 的特征值为 $-1,1,2,4$，则 $A$ 的特征值为 ______（答案从小到大顺序写）。",
   "opts": [], "ans": r"$-2,\ -1,\ -\dfrac12,\ 2$",
   "steps": r"$A$ 可逆（$|A^{*}|\neq0$），且 $A^{*}=|A|A^{-1}$，故 $A^{*}$ 的特征值 $\mu_i=\dfrac{|A|}{\lambda_i}$。<br>由 $|A^{*}|=|A|^{n-1}=|A|^{3}$ 且 $|A^{*}|=(-1)(1)(2)(4)=-8$，得 $|A|=-2$。<br>于是 $\lambda_i=\dfrac{-2}{\mu_i}$：$\mu=-1,1,2,4$ 对应 $\lambda=2,-2,-1,-\dfrac12$。从小到大：$-2,-1,-\frac12,2$。",
   "kp": ["adjugate", "eigen-prop"]},

  # ===================== 2022-2023 学年第二学期 甲卷(A) =====================
  # 一、判断题
  {"y": "2022-23-2", "paper": "甲A", "t": "judge", "n": 1,
   "stem": r"若 $n$ 阶行列式 $D$ 中零元个数多于 $n^{2}-n$ 个，则 $D$ 的值为 0。",
   "opts": [], "ans": r"正确",
   "steps": r"$n$ 阶行列式共 $n^{2}$ 个元素。零元多于 $n^{2}-n$ 个 ⇒ 非零元少于 $n$ 个。每行若都有非零元，至少需要 $n$ 个非零元，故必有某一行全为零，从而 $D=0$。（也可用展开式理解：$n$ 项中每一项都要取到该行的元，全为 0。）",
   "kp": ["determinant-prop"]},

  {"y": "2022-23-2", "paper": "甲A", "t": "judge", "n": 2,
   "stem": r"设 $A,B,C$ 均为 $n$ 阶方阵，$E$ 为 $n$ 阶单位阵，若 $ABC=E$，则 $CAB=E$。",
   "opts": [], "ans": r"正确",
   "steps": r"$ABC=E$ 说明 $A(BC)=E$，即 $A$ 可逆且 $A^{-1}=BC$，于是 $BCA=E$，两边左乘 $B$、右乘 $C$ 整理得 $CAB=E$。<br>更直接：$ABC=E$ ⇒ $A,B,C$ 均可逆且互为逆（如 $A^{-1}=BC$，$B^{-1}=CA$，$C^{-1}=AB$），于是 $CAB = C(AB) = C\cdot C^{-1}=E$。此即“同阶方阵若乘积为单位阵，则循环置换后仍为单位阵”。",
   "kp": ["matrix-op", "inverse-matrix"]},

  {"y": "2022-23-2", "paper": "甲A", "t": "judge", "n": 3,
   "stem": r"任意一个向量组都存在极大无关组。",
   "opts": [], "ans": r"错误",
   "steps": r"含有零向量的向量组（如只由零向量组成的向量组）没有极大线性无关组：零向量与任何向量都线性相关，任何含零向量的部分组都相关，取不出“极大的”无关组。<br>教材约定：只对<b>非零</b>向量组（或矩阵的列向量组中不全为零时）讨论极大无关组。",
   "kp": ["vector-dep", "vector-max"]},

  {"y": "2022-23-2", "paper": "甲A", "t": "judge", "n": 5,
   "stem": r"方阵 $A$ 与 $A^{\mathrm T}$ 的特征值相同，特征向量也完全相同。",
   "opts": [], "ans": r"错误",
   "steps": r"前半句对：$|\lambda E-A^{\mathrm T}|=|\lambda E-A|$，故特征值（含重数）相同。后半句错：特征向量一般不同。反例 $A=\begin{pmatrix}1&1\\0&2\end{pmatrix}$，$A^{\mathrm T}=\begin{pmatrix}1&0\\1&2\end{pmatrix}$；$\lambda=1$ 时 $A$ 的特征向量为 $(1,0)^{\mathrm T}$，而 $A^{\mathrm T}$ 的为 $(1,-1)^{\mathrm T}$，不相等。",
   "kp": ["eigenvalue", "eigen-prop"]},

  # 二、单项选择题
  {"y": "2022-23-2", "paper": "甲A", "t": "choice", "n": 6,
   "stem": r"若 $\begin{vmatrix}a_1&a_2&a_3\\b_1&b_2&b_3\\c_1&c_2&c_3\end{vmatrix}=m$，则 $\begin{vmatrix}a_1&2c_1-5b_1&3b_1\\a_2&2c_2-5b_2&3b_2\\a_3&2c_3-5b_3&3b_3\end{vmatrix}=(\quad)$。",
   "opts": [r"$30m$", r"$15m$", r"$6m$", r"$-6m$"], "ans": r"D",
   "steps": r"第 2 列 $=2c-5b$，第 3 列 $=3b$（$b,c$ 为原第 2、3 行对应的列向量，注意本题是按<b>列</b>组的行列式）。<br>$|a,\ 2c-5b,\ 3b|=3\,|a,\ 2c-5b,\ b|=3\big(2|a,c,b|-5|a,b,b|\big)=3\times2\times(-m)=-6m$。<br>用到的性质：某列乘 $k$ 提 $k$；列的线性组合可拆；两列相同则行列式为 0；交换两列变号。",
   "kp": ["determinant-prop"]},

  {"y": "2022-23-2", "paper": "甲A", "t": "choice", "n": 7,
   "stem": r"设 $A$ 为三阶方阵，将 $A$ 的第二行加到第一行得到 $B$，再将 $B$ 的第一列的 $-1$ 倍加到第二列得到 $C$，记 $P=\begin{pmatrix}1&1&0\\0&1&0\\0&0&1\end{pmatrix}$，则（　）。",
   "opts": [r"$C=P^{-1}AP$", r"$C=PAP^{-1}$", r"$C=P^{\mathrm T}AP$", r"$C=PAP^{\mathrm T}$"], "ans": r"B",
   "steps": r"行变换左乘、列变换右乘。第二行加到第一行对应的初等矩阵正是 $P$，故 $B=PA$。<br>第一列的 $-1$ 倍加到第二列对应的初等矩阵是 $\begin{pmatrix}1&-1&0\\0&1&0\\0&0&1\end{pmatrix}$，它恰好等于 $P^{-1}$，故 $C=BP^{-1}=PAP^{-1}$。",
   "kp": ["elementary"]},

  {"y": "2022-23-2", "paper": "甲A", "t": "choice", "n": 9,
   "stem": r"设 $n$ 阶方阵 $A$ 与 $B$ 等价，则（　）。",
   "opts": [r"$A$ 与 $B$ 相似", r"$A$ 与 $B$ 合同", r"若 $|A|=0$，则 $|B|=0$", r"$A=B$"], "ans": r"C",
   "steps": r"$A$ 与 $B$ 等价 ⇔ 存在可逆 $P,Q$ 使 $PAQ=B$ ⇔ $r(A)=r(B)$。<br>A、B：等价既不是相似（需 $P^{-1}AP=B$），也不是合同（需 $P^{\mathrm T}AP=B$）。<br>D：等价不必相等。<br>C：$|A|=0\Leftrightarrow r(A)<n\Leftrightarrow r(B)<n\Leftrightarrow |B|=0$ ✓。<br>（注：PDF 中 A、B、D 三个选项的符号是图形，此处按常见考法记为“相似/合同/相等”。）",
   "kp": ["rank-basic", "elementary"]},

  {"y": "2022-23-2", "paper": "甲A", "t": "choice", "n": 10,
   "stem": r"设向量组 $\alpha_1,\alpha_2,\cdots,\alpha_s$ 的秩为 $r_1$，向量组 $\beta_1,\beta_2,\cdots,\beta_t$ 的秩为 $r_2$，且每个 $\beta_i\ (i=1,\cdots,t)$ 均可由 $\alpha_1,\alpha_2,\cdots,\alpha_s$ 线性表示，则向量组 $\alpha_1,\cdots,\alpha_s,\beta_1,\cdots,\beta_t$ 的秩为（　）。",
   "opts": [r"$r_1$", r"$r_2$", r"$r_1+r_2$", r"$r_1-r_2$"], "ans": r"A",
   "steps": r"$\beta$ 组能被 $\alpha$ 组线性表示，说明 $\beta$ 组落在 $\alpha$ 组张成的空间里，添进来不会扩大生成空间。<br>故 $r(\alpha_1,\cdots,\alpha_s,\beta_1,\cdots,\beta_t)=r(\alpha_1,\cdots,\alpha_s)=r_1$。（此即“被表示者不增加秩”。）",
   "kp": ["rank-ineq", "vector-max"]},

  {"y": "2022-23-2", "paper": "甲A", "t": "choice", "n": 11,
   "stem": r"设非齐次线性方程组 $Ax=b$ 中未知量个数为 $n$，方程个数为 $m$，系数矩阵的秩为 $r$，则（　）。",
   "opts": [r"当 $r=m$ 时，方程组 $Ax=b$ 有解", r"当 $r=n$ 时，方程组 $Ax=b$ 有唯一解",
            r"当 $n=m$ 时，方程组 $Ax=b$ 有唯一解", r"当 $r<n$ 时，方程组 $Ax=b$ 有无穷多解"], "ans": r"A",
   "steps": r"$r(A)=r\le m$ 且 $r(A)\le r(A,b)\le m$。当 $r=m$ 时，$r(A,b)=m=r(A)$，由非齐次方程组有解的判据即知有解（不一定唯一）。<br>B 错：$r=n$ 只保证有解时唯一，未必有解。<br>C 错：$n=m$ 时方阵仍可能不可逆，此时或无解或无穷多解。<br>D 错：$r<n$ 只说明有解时必无穷多解，但也可能无解。",
   "kp": ["system-structure"]},

  # 三、填空题
  {"y": "2022-23-2", "paper": "甲A", "t": "fill", "n": 13,
   "stem": r"四阶方阵 $A$ 的秩为 $2$，则其伴随矩阵 $A^{*}$ 的秩为 ______。",
   "opts": [], "ans": r"$0$",
   "steps": r"$n=4$，$r(A)=2=n-2$，属于 $r(A)\le n-2$ 的情形：此时 $A$ 的所有 3 阶子式全为 0，而 $A^{*}$ 的元素正是代数余子式（3 阶子式），故 $A^{*}=O$，$r(A^{*})=0$。<br>记住三分法：$r(A)=n\Rightarrow r(A^{*})=n$；$r(A)=n-1\Rightarrow r(A^{*})=1$；$r(A)\le n-2\Rightarrow r(A^{*})=0$。",
   "kp": ["adjugate", "rank-ineq"]},

  {"y": "2022-23-2", "paper": "甲A", "t": "fill", "n": 16,
   "stem": r"若向量组 $\alpha_1,\alpha_2,\alpha_3$ 线性相关，则 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$ 线性 ______。",
   "opts": [], "ans": r"相关",
   "steps": r"部分组相关 ⇒ 整体必相关。<br>理由：$\alpha_1,\alpha_2,\alpha_3$ 相关 ⇒ 存在不全为零的 $k_1,k_2,k_3$ 使 $k_1\alpha_1+k_2\alpha_2+k_3\alpha_3=0$ ⇒ 再加上 $k_4=0$ 就有 $k_1\alpha_1+k_2\alpha_2+k_3\alpha_3+k_4\alpha_4=0$ 且系数不全为零，故四个向量线性相关。<br>（反之：整体相关推不出部分相关。）",
   "kp": ["vector-dep"]},

  {"y": "2022-23-2", "paper": "甲A", "t": "fill", "n": 17,
   "stem": r"已知 3 阶方阵 $A$ 的特征值为 $1,2,3$，则 $\left|A^{2}-2A+3E\right|=$ ______。",
   "opts": [], "ans": r"$36$",
   "steps": r"若 $\lambda$ 是 $A$ 的特征值，则 $f(A)=A^{2}-2A+3E$ 的特征值为 $f(\lambda)=\lambda^{2}-2\lambda+3$。<br>代入 $\lambda=1,2,3$：得 $2,\ 3,\ 6$。<br>特征值之积等于行列式：$|A^{2}-2A+3E|=2\times3\times6=36$。",
   "kp": ["eigen-prop", "determinant-calc"]},
]
