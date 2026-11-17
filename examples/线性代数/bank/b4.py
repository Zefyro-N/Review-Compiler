# -*- coding: utf-8 -*-
# 线性代数期末试卷题库（第 4 批）
# 来源图片：
#   2023-2024 第一学期 甲B：试卷 P20-1.png，答案 P21-1.png
#   2023-2024 第二学期 甲A：答案卷 P18-1/2/3.png
#   2023-2024 第二学期 甲B：答案卷 P19-1/2/3.png
#
# 重要说明（不编造，仅记录卷面真实内容）：
#   1) 2023-24-2 甲卷(A)：试卷与答案卷均已补全（见 _work/new/ 与往届试卷补充目录），
#      客观题 1~16 见 b8.py，本文件只保留四、计算与证明题 17~22。
#   2) 2023-24-2 甲卷(B)：只有答案卷（无题干），其 17~22 题原先按甲A 同题占位，
#      已删除（与甲A 完全重复，会造成同型题重复计数）。仅保留其答案备查：
#         判断 1F 2F 3T 4T 5F；选择 6D 7A 8B 9C 10A 11D；
#         填空 12 t=5；13 A^{-1}=[[0,-5,2],[0,3,-1],[1/2,0,0]]；14 x=2；
#              15 -2、-1、-1/2、2；16 x=4、y=5
#   3) 2023-24-2 甲A 第 22 题题面印作 A = E + ξξ^T，解答却按 A = E - ξξ^T 展开，
#      两处均如实记录，并在 steps 中说明。

QS = [
    # ============ 2023-2024 第一学期 甲B（试卷 P20-1，答案 P21-1） ============
    

    # ============ 2023-2024 第二学期 甲A（答案卷 P18-1/2/3，17~22 题） ============
    {"y": "2023-24-2", "paper": "甲A", "t": "big", "n": 17,
     "stem": r"计算行列式 $D_4=\begin{vmatrix}1&1&1&0\\1&1&0&1\\1&0&1&1\\0&1&1&1\end{vmatrix}$。",
     "opts": [], "ans": r"$-3$",
     "steps": r"$D_4$ 的每行元素之和都等于 3，把各列都加到第 1 列并提出公因子 3，得 $D_4=3\begin{vmatrix}1&1&1&0\\1&1&0&1\\1&0&1&1\\1&1&1&1\end{vmatrix}$。再把第 4 行的 $(-1)$ 倍加到前 3 行，得 $D_4=3\begin{vmatrix}1&0&0&-1\\1&0&-1&0\\1&-1&0&0\\1&0&0&0\end{vmatrix}$。该行列式每行只有一个或两个非零元，按副对角线方向展开，符号因子为 $(-1)^{4(4-1)/2}\cdot(-1)^{3}$。故 $D_4=3\cdot(-1)^{6}\cdot(-1)^{3}=-3$。",
     "kp": ["determinant-calc", "determinant-prop"]},

    {"y": "2023-24-2", "paper": "甲A", "t": "big", "n": 18,
     "stem": r"设 $A^2=A$，$A\neq E$，证明：$|A|=0$。",
     "opts": [], "ans": r"$|A|=0$",
     "steps": r"用反证法：若 $|A|\neq0$，则 $A$ 可逆，在 $A^2=A$ 两边左乘 $A^{-1}$，得 $A=A^{-1}A^2=A^{-1}A=E$。这与题设 $A\neq E$ 矛盾，故 $|A|=0$。卷面另附三种错证剖析：由 $|A|^2=|A|$ 得 $|A|(|A|-1)=0$ 后误断 $|A|=1$；由 $A(A-E)=O$ 及 $A-E\neq O$ 误推 $|A-E|\neq0$；由 $A-E\neq O$ 误推 $A=O$，三者都不成立。关键点是 $A-E\neq O$ 并不能说明 $A-E$ 可逆，只能由可逆性推出 $A-E=O$ 型矛盾。",
     "kp": ["proof-idempotent", "determinant-prop"]},

    {"y": "2023-24-2", "paper": "甲A", "t": "big", "n": 19,
     "stem": r"设矩阵 $A$ 满足 $A^2+A-4E=0$，其中 $E$ 为单位矩阵，求证：$A-E$ 可逆，并求 $(A-E)^{-1}$。",
     "opts": [], "ans": r"$(A-E)^{-1}=\frac12(A+2E)$",
     "steps": r"由 $A^2+A-4E=O$ 得 $A^2+A-2E=2E$，即 $(A-E)(A+2E)=2E$。两边取行列式，$|A-E|\cdot|A+2E|=|2E|=2^n\neq0$（$A$ 为 $n$ 阶方阵时 $|2E|=2^n$，卷面简写为 $|2E|\neq0$），故 $|A-E|\neq0$。所以 $A-E$ 可逆，且由 $(A-E)\cdot\frac12(A+2E)=E$ 得 $(A-E)^{-1}=\frac12(A+2E)$。卷面注明：省略“$|A-E||A+2E|=|2E|\neq0$，故 $|A-E|\neq0$，所以 $A-E$ 可逆”这一句也可给满分。",
     "kp": ["proof-invertible", "inverse-matrix"]},

    {"y": "2023-24-2", "paper": "甲A", "t": "big", "n": 20,
     "stem": r"设有三维向量组：$\alpha_1=(1+\lambda,1,1)$，$\alpha_2=(1,1+\lambda,1)$，$\alpha_3=(1,1,1+\lambda)$，$\beta=(0,\lambda,\lambda^2)$。问 $\lambda$ 为何值时，(1) $\beta$ 可由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示，且表示法唯一；(2) $\beta$ 可由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示，且表示法不唯一；(3) $\beta$ 不能由 $\alpha_1,\alpha_2,\alpha_3$ 线性表示。",
     "opts": [], "ans": r"(1) $\lambda\neq0$ 且 $\lambda\neq-3$；(2) $\lambda=0$；(3) $\lambda=-3$",
     "steps": r"考察以 $\alpha_1,\alpha_2,\alpha_3$ 为系数列向量、$\beta$ 为常数列向量的非齐次线性方程组 $\begin{cases}(1+\lambda)x_1+x_2+x_3=0,\\x_1+(1+\lambda)x_2+x_3=\lambda,\\x_1+x_2+(1+\lambda)x_3=\lambda^2.\end{cases}$ 其系数行列式 $|A|=\lambda^2(\lambda+3)$。当 $\lambda\neq0$ 且 $\lambda\neq-3$ 时 $|A|\neq0$，方程组有唯一解，$\beta$ 可唯一地表示为 $\alpha_1,\alpha_2,\alpha_3$ 的线性组合。当 $\lambda=0$ 时易看出 $R(A)=R(A,\beta)=1<m=3$，方程组有无穷多解，即 $\beta$ 可表示但表示法不唯一。当 $\lambda=-3$ 时 $R(A)=2\neq R(A,\beta)=3$，方程组无解，从而 $\beta$ 不能表示。",
     "kp": ["vector-represent", "system-param", "cramer"]},

    {"y": "2023-24-2", "paper": "甲A", "t": "big", "n": 21,
     "stem": r"设 $A=\begin{bmatrix}4&6&0\\-3&-5&0\\-3&-6&1\end{bmatrix}$，求可逆矩阵 $P$ 将 $A$ 对角化，写出对角阵形式。",
     "opts": [], "ans": r"$P=\begin{bmatrix}-2&0&-1\\1&0&1\\0&1&1\end{bmatrix}$，$P^{-1}AP=\begin{bmatrix}1&0&0\\0&1&0\\0&0&-2\end{bmatrix}$",
     "steps": r"计算特征多项式：$|A-\lambda E|=\begin{vmatrix}4-\lambda&6&0\\-3&-5-\lambda&0\\-3&-6&1-\lambda\end{vmatrix}=-(\lambda-1)^2(\lambda+2)$，故 $\lambda_1=\lambda_2=1$，$\lambda_3=-2$。当 $\lambda=1$ 时解 $(A-E)X=0$：$A-E=\begin{bmatrix}3&6&0\\-3&-6&0\\-3&-6&0\end{bmatrix}\to\begin{bmatrix}1&2&0\\0&0&0\\0&0&0\end{bmatrix}$，得基础解系 $p_1=(-2,1,0)^{\mathrm T}$，$p_2=(0,0,1)^{\mathrm T}$。当 $\lambda=-2$ 时解 $(A+2E)X=0$：$A+2E=\begin{bmatrix}6&6&0\\-3&-3&0\\-3&-6&3\end{bmatrix}\to\begin{bmatrix}1&0&1\\0&1&-1\\0&0&0\end{bmatrix}$，得基础解系 $p_3=(-1,1,1)^{\mathrm T}$。三个特征向量线性无关，令 $P=(p_1,p_2,p_3)=\begin{bmatrix}-2&0&-1\\1&0&1\\0&1&1\end{bmatrix}$，则 $P$ 可逆，且 $P^{-1}AP=\mathrm{diag}(1,1,-2)$。",
     "kp": ["diagonalize", "similar", "eigenvalue"]},

    {"y": "2023-24-2", "paper": "甲A", "t": "big", "n": 22,
     "stem": r"设 $A=E+\xi\xi^{\mathrm T}$，其中 $E$ 为 $n$ 阶单位矩阵，$\xi$ 是 $n$ 维非零列向量，$\xi^{\mathrm T}$ 是 $\xi$ 的转置。证明：(1) $A^2=A$ 的充要条件是 $\xi^{\mathrm T}\xi=1$；(2) 当 $\xi^{\mathrm T}\xi=1$ 时，$A$ 是不可逆矩阵。",
     "opts": [], "ans": r"(1) $A^2=A\iff\xi^{\mathrm T}\xi=1$；(2) $|A|=0$，故 $A$ 不可逆",
     "steps": r"注意：卷面题面印作 $A=E+\xi\xi^{\mathrm T}$，而解答自始至终按 $A=E-\xi\xi^{\mathrm T}$ 展开，两处均如实记录。按题面的“$+$”号，$A^2=A$ 会化为 $(1+\xi^{\mathrm T}\xi)\xi\xi^{\mathrm T}=O$，因 $\xi\neq0$ 不可能成立，命题不真；故解答实际证明的是 $A=E-\xi\xi^{\mathrm T}$ 的情形。解答：$A^2=(E-\xi\xi^{\mathrm T})(E-\xi\xi^{\mathrm T})=E-2\xi\xi^{\mathrm T}+\xi\xi^{\mathrm T}\xi\xi^{\mathrm T}=E-\xi\xi^{\mathrm T}+\xi(\xi^{\mathrm T}\xi)\xi^{\mathrm T}-\xi\xi^{\mathrm T}=A+(\xi^{\mathrm T}\xi-1)\xi\xi^{\mathrm T}$。于是 $A^2=A\iff(\xi^{\mathrm T}\xi-1)\xi\xi^{\mathrm T}=O$；因为 $\xi$ 是非零列向量，$\xi\xi^{\mathrm T}\neq O$，故 $A^2=A\iff\xi^{\mathrm T}\xi-1=0$，即 $\xi^{\mathrm T}\xi=1$。第 (2) 问用反证法：当 $\xi^{\mathrm T}\xi=1$ 时由 (1) 知 $A^2=A$，若 $A$ 可逆，则 $A=A^{-1}A^2=A^{-1}A=E$，与已知 $A=E-\xi\xi^{\mathrm T}\neq E$ 矛盾，故 $A$ 不可逆（即 $|A|=0$）。",
     "kp": ["proof-idempotent", "proof-invertible", "symmetric-orth"]},
]
