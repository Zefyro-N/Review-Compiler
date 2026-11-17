# -*- coding: utf-8 -*-
# 线性代数期末试卷题库（重做稿 b3b）
# 来源图片（E:/Note/线性代数/_work/img/）：
#   2022-2023 第一学期 乙B：试卷 P17-1.png（无答案文件，答案由独立求解得出）
#   2022-2023 第二学期 甲B：答案卷 P16-1.png / P16-2.png
#
# 重要说明（只记录卷面真实内容，不编造）：
#   1) 乙B 卷只有试卷、没有答案，全部 23 题的答案与步骤均为独立求解，steps 开头已注明。
#   2) 22-23(2) 甲B 只有“参考答案”，一、二、三大题只印答案、不印题干与选项，
#      故该卷 1~17 题的 stem 记为 [不清]（题干缺失），opts 为空，kp 留空；
#      卷面真正给出的客观题答案已原样抄入 ans（判断 F F T F T；选择 C C A B B B；
#      填空 12=-92、13=1、14=3^{n-1}·[[1,1/2,1/3],[2,1,2/3],[3,3/2,1]]、15=3、16=无关、17=18）。
#      18~23 题的题干据答案卷的解题过程反推，stem 中已注明。
#   3) 甲B 第 18 题：答案卷最终写 x^2(x^2+2x+4)，但按卷面所列矩阵独立复算为 x^2(x^2+2x+2)，
#      ans 保留卷面答案，steps 说明差异（存疑）。
QS = [

  # ============ 2022-2023 学年第二学期 甲卷(A) 计算与证明题（据试卷 + 答案卷） ============
  {"y":"2022-23-2","paper":"甲A","t":"big","n":18,
   "stem":r"（8 分，题干据答案卷解题过程反推）计算 4 阶行列式 $D=\begin{vmatrix}1&-1&1&1+x\\1&-1&1+x&-1\\1&-1+x&1&-1\\1+x&-1&1&-1\end{vmatrix}$。",
   "opts":[],"ans":r"$x^2(x^2+2x+4)$（卷面答案）",
   "steps":r"答案卷做法：第 2、3 行分别减去第 1 行，得 $\begin{vmatrix}1&-1&1&1+x\\0&0&x&-2-x\\0&x&0&-2-x\\1+x&-1&1&-1\end{vmatrix}$。按第 1 列展开：$D=1\cdot\begin{vmatrix}0&x&-2-x\\x&0&-2-x\\-1&1&-1\end{vmatrix}-(1+x)\begin{vmatrix}-1&1&1+x\\0&x&-2-x\\x&0&-2-x\end{vmatrix}$。前一个三阶行列式等于 $x^2$，后一个等于 $-x^2(1+x)$，整理得 $D=x^2+x^2(1+x)^2=x^2(x^2+2x+2)$。<b>存疑</b>：卷面最终写的是 $x^2(x^2+2x+4)$，与按卷面所列矩阵独立复算的结果相差 $2x^2$，ans 保留卷面写法，疑原题矩阵有一处未看清或答案笔误。",
   "kp":["determinant-calc"]},

  {"y":"2022-23-2","paper":"甲A","t":"big","n":19,
   "stem":r"（8 分，题干据答案卷反推）设 $A$ 为 $n$ 阶反对称矩阵（$A^{\mathrm T}=-A$）且 $A$ 可逆，证明 $n$ 为偶数。",
   "opts":[],"ans":r"$n$ 为偶数",
   "steps":r"由 $A^{\mathrm T}=-A$ 两边取行列式：$|A|=|A^{\mathrm T}|=|-A|=(-1)^n|A|$。因 $A$ 可逆，$|A|\ne0$，两边约去 $|A|$ 得 $(-1)^n=1$，故 $n$ 必为偶数。",
   "kp":["proof-symmetric"]},

  {"y":"2022-23-2","paper":"甲A","t":"big","n":20,
   "stem":r"（8 分，题干据答案卷反推）设 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，证明向量组 $\alpha_1-\alpha_3,\ 2\alpha_1-\alpha_2,\ 2\alpha_3-\alpha_2$ 线性相关，而 $\alpha_1-\alpha_2,\ 2\alpha_2-\alpha_3,\ \alpha_3-\alpha_1$ 线性无关。",
   "opts":[],"ans":r"前一组线性相关（过渡矩阵行列式为 0），后一组线性无关（过渡矩阵行列式为 1）",
   "steps":r"把两组向量用 $\alpha_1,\alpha_2,\alpha_3$ 表出：$(\alpha_1-\alpha_3,2\alpha_1-\alpha_2,2\alpha_3-\alpha_2)=(\alpha_1,\alpha_2,\alpha_3)\begin{pmatrix}1&2&0\\0&-1&-1\\-1&0&2\end{pmatrix}$，该系数矩阵行列式为 0，故这一组线性相关。同理 $(\alpha_1-\alpha_2,2\alpha_2-\alpha_3,\alpha_3-\alpha_1)=(\alpha_1,\alpha_2,\alpha_3)\begin{pmatrix}1&0&-1\\-1&2&0\\0&-1&1\end{pmatrix}$，其行列式为 1，故这一组线性无关。依据：$\alpha_1,\alpha_2,\alpha_3$ 线性无关时，新向量组的线性相关性完全由过渡矩阵的行列式决定——非零则无关，为零则相关。",
   "kp":["vector-dep"]},

  {"y":"2022-23-2","paper":"甲A","t":"big","n":21,
   "stem":r"（12 分）设 $\alpha_1=(\lambda,1,1)^{\mathrm T},\ \alpha_2=(1,\lambda,1)^{\mathrm T},\ \alpha_3=(1,1,\lambda)^{\mathrm T},\ \beta=(-2,-2,-2)^{\mathrm T}$，问 $\lambda$ 取何值时：(1) $\beta$ 不能由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示；(2) $\beta$ 可由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示且表示法唯一；(3) $\beta$ 可由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示且表示法不唯一，写出表示式。（$\beta$ 的分量卷面为图形，按答案卷中 $\lambda=1$ 情形的增广列 $(-2,-2,-2)^{\mathrm T}$ 还原）",
   "opts":[],"ans":r"(1) $\lambda=-2$ 时不能表示；(2) $\lambda\neq-2$ 且 $\lambda\neq1$ 时唯一表示；(3) $\lambda=1$ 时不唯一，$\beta=(-k_1-k_2-2)\alpha_1+k_1\alpha_2+k_2\alpha_3\ (k_1,k_2\in\mathbb R)$",
   "steps":r"以 $\alpha_1,\alpha_2,\alpha_3$ 为列、$\beta$ 为常数列写成 $Ax=\beta$。系数行列式 $\begin{vmatrix}\lambda&1&1\\1&\lambda&1\\1&1&\lambda\end{vmatrix}=(\lambda+2)(\lambda-1)^{2}$。<br>(2) $\lambda\ne-2$ 且 $\lambda\ne1$ 时 $|A|\ne0$，$A$ 可逆，方程组有唯一解，表示法唯一。<br>(1) $\lambda=-2$：$A$ 的每行元素之和为 0，故 $r(A)=2$；而 $\beta=(-2,-2,-2)^{\mathrm T}$ 的三分量之和为 $-6\ne0$，不可能落在 $A$ 的列空间（列空间 = 与 $(1,1,1)^{\mathrm T}$ 正交的平面）中，故 $r(A,\beta)=3>r(A)$，方程组无解。<br>(3) $\lambda=1$：三个 $\alpha$ 都等于 $(1,1,1)^{\mathrm T}$，$A$ 的秩为 1，$Ax=\beta$ 化为 $x_1+x_2+x_3=-2$，令 $x_2=k_1,x_3=k_2$ 得 $x_1=-k_1-k_2-2$，即 $\beta=(-k_1-k_2-2)\alpha_1+k_1\alpha_2+k_2\alpha_3$。",
   "kp":["system-param"]},

  
{"y":"2022-23-2","paper":"甲A","t":"big","n":22,
   "stem":r"（10 分，题干据答案卷反推）设 $A=\begin{pmatrix}1&-1&1\\2&-2&2\\-1&1&-1\end{pmatrix}$，求 $A$ 的特征值，判断 $A$ 是否可对角化；若可对角化，求可逆矩阵 $P$ 使 $P^{-1}AP$ 为对角阵。",
   "opts":[],"ans":r"$\lambda_1=\lambda_2=0,\ \lambda_3=-2$；$P=\begin{pmatrix}1&-1&-1\\1&0&-2\\0&1&1\end{pmatrix}$，$P^{-1}AP=\mathrm{diag}(0,0,-2)$",
   "steps":r"$|\lambda E-A|=\begin{vmatrix}\lambda-1&1&-1\\-2&\lambda+2&-2\\1&-1&\lambda+1\end{vmatrix}=\lambda^2(\lambda+2)$，特征值为 $0,0,-2$。对 $\lambda=0$，解 $(-A)x=0$ 即 $x_1-x_2+x_3=0$，得 $p_1=(1,1,0)^{\mathrm T},\ p_2=(-1,0,1)^{\mathrm T}$。对 $\lambda=-2$，解 $(-2E-A)x=0$ 得 $p_3=(-1,-2,1)^{\mathrm T}$。三个特征向量线性无关（$|P|=2\ne0$），故 $A$ 可对角化，取 $P=(p_1,p_2,p_3)$，则 $P^{-1}AP=\mathrm{diag}(0,0,-2)$。",
   "kp":["eigenvalue","diagonalize"]},

  {"y":"2022-23-2","paper":"甲A","t":"big","n":23,
   "stem":r"（8 分，题干据答案卷反推）设 $A$ 为 2 阶方阵，且 $A^2=E$，证明 $A-3E$ 可逆。",
   "opts":[],"ans":r"$A-3E$ 可逆",
   "steps":r"由 $A^2=E$ 知 $A$ 的特征值满足 $\lambda^2=1$，即 $\lambda=\pm1$，于是 $A-3E$ 的特征值为 $-2$ 或 $-4$，均不为零。按 2 阶的三种可能 $(\lambda_1,\lambda_2)=(1,1),(-1,-1),(1,-1)$，分别得 $|A-3E|=(-2)^2=4$、$(-4)^2=16$、$(-2)(-4)=8$，均非零，故 $A-3E$ 可逆。也可用因式分解：$(A-3E)(A+3E)=A^2-9E=-8E$，两边取行列式得 $|A-3E|\cdot|A+3E|=64\ne0$。",
   "kp":["proof-invertible"]},
]
