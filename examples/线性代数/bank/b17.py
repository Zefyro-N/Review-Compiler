# -*- coding: utf-8 -*-
"""安徽工业大学 2015-2016 第二学期《线性代数 A》期末考试（乙 A 卷）。
据题面 q_2015-16-2B.txt 与答案卷 ans_2015-16-2B.txt 录入。
卷面结构：一、填空题 1-7（7×4=28 分）；二、判断题 8-13（6×2=12 分）；
三、计算与解答题 14-19（卷面印“5 题 60 分”，实为 6 题：8+10+10+10+10+12=60，编号按卷面）。
录入说明：
1) 扫描件减号、上标、绝对值竖线多有丢失，凡按答案卷反推之处均在 steps 内注明。
2) 填空 2 的指数为 2016，按此复算 A^2016=E，结果应为右端矩阵本身；答案卷给出的矩阵
   等于 A 乘右端矩阵（相当于指数取 2015 或 2017），已在 steps 内标注，提请复核。
3) 填空 13 中的数乘符号被扫描丢失（记作 k），判断 13/填空 7 的结论不受影响。
4) 填空 4 的 |A| 负号丢失，按答案 -12 反推为 |A|=-2。
5) 行列式、矩阵幂、块逆、秩与基础解系、特征值与正交矩阵均经 python 复算。
"""

QS = [
  # ======================= 一、填空题（7×4 分 = 28 分） =======================
  {"y": "2015-16-2", "paper": "乙A", "t": "fill", "n": 1,
   "stem": r"三阶行列式 $D=\lvert a_{ij}\rvert$ 中第三列元素依次为 $-1,\ 2,\ 0$，它们的余子式依次为 $3,\ -7,\ 4$，则 $D=$ ______。",
   "opts": [], "ans": r"$11$",
   "steps": r"<b>第 1 步（选展开式）</b>：已知的是第三列元素及其<b>余子式</b>，故按第 3 列展开：$D=a_{13}A_{13}+a_{23}A_{23}+a_{33}A_{33}$，其中 $A_{ij}=(-1)^{i+j}M_{ij}$。<br><b>第 2 步（定符号）</b>：$i+j$ 依次为 $4,5,6$，符号为 $+,-,+$，于是 $A_{13}=3$，$A_{23}=-(-7)=7$，$A_{33}=4$。<br><b>第 3 步（求和）</b>：$D=(-1)\times 3+2\times 7+0\times 4=-3+14=11$。<br><b>易错</b>：若把余子式直接代入（漏掉 $(-1)^{i+j}$），得 $-3-14=-17$，是典型错误。<br><b>要点</b>：题目给的余子式与代数余子式只差一个 $(-1)^{i+j}$；求和时“元素 $\times$ 自己位置的代数余子式”，不能张冠李戴到别的行。",
   "kp": ["cofactor-sum", "determinant-calc"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "fill", "n": 2,
   "stem": r"矩阵运算 $\begin{pmatrix}-1&0&0\\0&0&1\\0&-1&0\end{pmatrix}^{2016}\begin{pmatrix}2&3&1\\3&4&2\\1&1&0\end{pmatrix}=$ ______。",
   "opts": [],
   "ans": r"$\begin{pmatrix}2&3&1\\3&4&2\\1&1&0\end{pmatrix}$（即右端矩阵本身；答案卷写作 $\begin{pmatrix}-2&-3&-1\\1&1&0\\-3&-4&-2\end{pmatrix}$，见 steps 说明）",
   "steps": r"<b>第 1 步（找幂的周期）</b>：记 $Q=\begin{pmatrix}-1&0&0\\0&0&1\\0&-1&0\end{pmatrix}$，直接相乘得 $Q^{2}=\begin{pmatrix}1&0&0\\0&-1&0\\0&0&-1\end{pmatrix}$，$Q^{4}=Q^{2}\cdot Q^{2}=E$。<br><b>第 2 步（降幂）</b>：$2016=4\times 504$，故 $Q^{2016}=(Q^{4})^{504}=E$，左乘单位阵不改变矩阵。<br><b>第 3 步</b>：结果为 $\begin{pmatrix}2&3&1\\3&4&2\\1&1&0\end{pmatrix}$。<br><b>说明（提请复核）</b>：答案卷给出的矩阵 $\begin{pmatrix}-2&-3&-1\\1&1&0\\-3&-4&-2\end{pmatrix}$ 恰好等于 $Q$ 乘右端矩阵（即 $\lvert Q\rvert$ 型的作用：第 1 行取负、第 2 行取原第 3 行、第 3 行取负的原第 2 行），相当于把指数当成 $2015$ 或 $2017$；按题面所印的 $2016$，$Q^{2016}=E$ 是确定的，故取右端矩阵本身。<br><b>要点</b>：这类“带符号的置换阵”满足 $Q^{4}=E$，看到大指数先用 $Q^{2}$、$Q^{3}$ 试周期，再对指数取模。",
   "kp": ["matrix-power", "matrix-op"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "fill", "n": 3,
   "stem": r"设矩阵 $A=\begin{pmatrix}1&2&2\\2&t&3\\3&4&5\end{pmatrix}$，若齐次线性方程组 $Ax=0$ 有非零解，则数 $t=$ ______。",
   "opts": [], "ans": r"$2$",
   "steps": r"<b>第 1 步（判据）</b>：$A$ 是 3 阶方阵，$Ax=0$ 有非零解 $\iff r(A)\lt 3\iff \lvert A\rvert=0$。<br><b>第 2 步（算行列式）</b>：按第 1 行展开<br>$\lvert A\rvert=1\cdot(5t-12)-2\cdot(10-9)+2\cdot(8-3t)=5t-12-2+16-6t=2-t$。<br><b>第 3 步（解方程）</b>：$2-t=0\Rightarrow t=2$。<br><b>验算</b>：$t=2$ 时第 2 行 $(2,2,3)$ 与第 1 行不成比例，但 $\lvert A\rvert=0$，行变换后出现零行，$r(A)=2\lt 3$，确实有非零解（基础解系含 $3-2=1$ 个向量）。<br><b>要点</b>：方阵情形下“齐次方程有非零解 $\iff$ 系数行列式为零”；若是长方形矩阵则改用 $r(A)\lt n$。",
   "kp": ["system-structure", "determinant-calc"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "fill", "n": 4,
   "stem": r"设 $A$ 为三阶方阵，且 $\lvert A\rvert=-2$（扫描件负号丢失，按答案反推），将 $A$ 按列分块为 $A=(\alpha_1,\alpha_2,\alpha_3)$，则行列式 $\lvert\alpha_1,2\alpha_2,3\alpha_3+\alpha_2\rvert=$ ______。",
   "opts": [], "ans": r"$-12$",
   "steps": r"<b>第 1 步（按列可加性拆开）</b>：只有第 3 列在变，其余两列固定，故<br>$\lvert\alpha_1,2\alpha_2,3\alpha_3+\alpha_2\rvert=\lvert\alpha_1,2\alpha_2,3\alpha_3\rvert+\lvert\alpha_1,2\alpha_2,\alpha_2\rvert$。<br><b>第 2 步（提公因子）</b>：第 2 列的 $2$、第 3 列的 $3$ 各提一次：$\lvert\alpha_1,2\alpha_2,3\alpha_3\rvert=2\times3\lvert\alpha_1,\alpha_2,\alpha_3\rvert=6\lvert A\rvert$。<br><b>第 3 步（两列相同为零）</b>：$\lvert\alpha_1,2\alpha_2,\alpha_2\rvert=0$。<br><b>第 4 步</b>：$6\times(-2)+0=-12$。<br><b>要点</b>：一列变、其余列不动才能用可加性拆；“列提公因子”是每列各自一次（两次共 $6$），不是一次提 $2+3$。",
   "kp": ["determinant-prop"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "fill", "n": 5,
   "stem": r"设 $n$ 阶方阵 $A$ 满足 $A^{2}+A=O$，则 $A$ 的非零特征值为 ______。",
   "opts": [], "ans": r"$-1$",
   "steps": r"<b>第 1 步</b>：设 $\lambda$ 是 $A$ 的任一特征值，$\xi\neq0$ 为对应特征向量，则 $A\xi=\lambda\xi$，$A^{2}\xi=\lambda^{2}\xi$。<br><b>第 2 步</b>：由 $A^{2}+A=O$ 得 $(A^{2}+A)\xi=(\lambda^{2}+\lambda)\xi=0$；因 $\xi\neq0$，故 $\lambda^{2}+\lambda=0$，即 $\lambda=0$ 或 $\lambda=-1$。<br><b>第 3 步</b>：特征值只能是 $0$ 或 $-1$，所以<b>非零</b>特征值只能为 $-1$（若 $A=O$ 则没有非零特征值，与此不矛盾）。<br><b>要点</b>：$f(A)=O$ 时 $A$ 的特征值必是 $f(\lambda)=0$ 的根（反之不一定所有根都是特征值）；把 $A$ 换成 $A^{2}+A=O$ 的“零化多项式”是这类题的通用起点。",
   "kp": ["eigen-prop"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "fill", "n": 6,
   "stem": r"已知 $A^{2}-A-3E=O$，则 $A^{-1}=$ ______。",
   "opts": [], "ans": r"$\dfrac{A-E}{3}$",
   "steps": r"<b>第 1 步（移项）</b>：由 $A^{2}-A-3E=O$ 得 $A^{2}-A=3E$。<br><b>第 2 步（提公因式，凑出 $E$）</b>：$A(A-E)=3E$，两边同除 $3$：$A\cdot\dfrac{A-E}{3}=E$。<br><b>第 3 步（用逆的定义）</b>：若 $XY=E$，则 $X$ 可逆且 $X^{-1}=Y$，故 $A^{-1}=\dfrac{A-E}{3}$（同时说明 $A$ 可逆）。<br><b>验算</b>：$A\cdot\dfrac{A-E}{3}=\dfrac{A^{2}-A}{3}=\dfrac{3E}{3}=E$ ✓。<br><b>要点</b>：抽象的“求逆”一律把已知等式“配”成 $A\cdot(\ )=E$ 的形状，右边必须是 $kE$ 才能提；答案只能是 $A$ 的多项式，不能含 $A^{-1}$。",
   "kp": ["inverse-matrix", "matrix-op"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "fill", "n": 7,
   "stem": r"若 $A$ 为正交矩阵，则 $\lvert A\rvert=$ ______。",
   "opts": [], "ans": r"$1$ 或 $-1$",
   "steps": r"<b>第 1 步（用定义）</b>：$A$ 正交即 $A^{\mathrm T}A=E$。<br><b>第 2 步（取行列式）</b>：$\lvert A^{\mathrm T}\rvert\lvert A\rvert=\lvert E\rvert$，而 $\lvert A^{\mathrm T}\rvert=\lvert A\rvert$，故 $\lvert A\rvert^{2}=1$。<br><b>第 3 步</b>：$\lvert A\rvert=\pm1$，不能确定取哪个（旋转阵如 $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ 为 $1$，反射阵如 $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ 为 $-1$）。<br><b>要点</b>：正交矩阵的两个标志是 $A^{\mathrm T}=A^{-1}$ 与 $\lvert A\rvert=\pm1$；与实对称矩阵的 $A^{\mathrm T}=A$ 不同，别混。",
   "kp": ["symmetric-orth", "determinant-prop"]},

  # ======================= 二、判断题（6×2 分 = 12 分） =======================
  {"y": "2015-16-2", "paper": "乙A", "t": "judge", "n": 8,
   "stem": r"$A$ 为对称阵，则对正整数 $M$，$A^{M}$ 也是对称阵。",
   "opts": [], "ans": r"正确",
   "steps": r"对称阵即 $A^{\mathrm T}=A$。对任意正整数 $M$，$(A^{M})^{\mathrm T}=(A^{\mathrm T})^{M}=A^{M}$，故 $A^{M}$ 对称。<br>（用归纳写更清楚：$M=1$ 显然；设 $A^{k}$ 对称，则 $(A^{k+1})^{\mathrm T}=(A^{k}A)^{\mathrm T}=A^{\mathrm T}(A^{k})^{\mathrm T}=AA^{k}=A^{k+1}$。）<br>例：$A=\begin{pmatrix}1&2\\2&3\end{pmatrix}$，$A^{2}=\begin{pmatrix}5&8\\8&13\end{pmatrix}$ 仍对称。<br><b>要点</b>：<b>同一个</b>矩阵的幂保持对称，但两个不同对称阵的<b>乘积</b>一般不对称（$(AB)^{\mathrm T}=BA$），这是相邻考点。",
   "kp": ["proof-symmetric", "matrix-op"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "judge", "n": 9,
   "stem": r"若 $A^{2}=I$，则 $A=I$ 或 $A=-I$。",
   "opts": [], "ans": r"错误",
   "steps": r"由 $A^{2}=E$ 得 $A^{2}-E=O$，即 $(A-E)(A+E)=O$。但矩阵有<b>零因子</b>：$XY=O$ 推不出 $X=O$ 或 $Y=O$，所以不能得 $A=E$ 或 $A=-E$。<br>反例（最简单）：$A=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$，$A^{2}=E$，但 $A\neq E$ 且 $A\neq-E$。另一个反例 $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ 同样满足 $A^{2}=E$。<br><b>要点</b>：数域上 $x^{2}=1$ 只有两个根，矩阵却有无穷多个“对合矩阵”（只要相似于 $\mathrm{diag}(1,-1)$ 或 $\mathrm{diag}(1,1)$ 等）；判断此类命题优先造二阶反例。",
   "kp": ["matrix-op", "inverse-matrix"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "judge", "n": 10,
   "stem": r"设 $A$ 和 $B$ 为 $n$ 阶方阵，则 $r(AB)=r(BA)$。",
   "opts": [], "ans": r"错误",
   "steps": r"取 $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$，$B=\begin{pmatrix}1&0\\0&0\end{pmatrix}$（均不可逆）：<br>$AB=\begin{pmatrix}0&0\\0&0\end{pmatrix}$，$r(AB)=0$；而 $BA=\begin{pmatrix}0&1\\0&0\end{pmatrix}$，$r(BA)=1$，两者不等。<br>已知的正确结论是：$AB$ 与 $BA$ 有相同的特征多项式（从而非零特征值相同），但“特征多项式相同”推不出“秩相同”（上例 $AB$、$BA$ 均幂零，特征值全为 $0$，秩却不同）。<br>若 $A$ 或 $B$ 可逆，则 $r(AB)=r(BA)=r(A)$ 才成立。<br><b>要点</b>：$\lvert AB\rvert=\lvert BA\rvert$、$AB$ 与 $BA$ 特征值相同都可以用，唯独“秩相等”不行。",
   "kp": ["rank-ineq", "rank-basic"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "judge", "n": 11,
   "stem": r"由于 $A$ 和 $A^{\mathrm T}$ 有相同的特征值，所以也有一样的特征向量。",
   "opts": [], "ans": r"错误",
   "steps": r"前半句对：$\lvert\lambda E-A^{\mathrm T}\rvert=\lvert(\lambda E-A)^{\mathrm T}\rvert=\lvert\lambda E-A\rvert$，特征值相同。<br>后半句错：特征向量是 $(\lambda E-A)x=0$ 的解空间，转置后方程变了。反例 $A=\begin{pmatrix}1&1\\0&2\end{pmatrix}$：$\lambda=1$ 时 $A-E=\begin{pmatrix}0&1\\0&1\end{pmatrix}$ 给出特征向量 $(1,0)^{\mathrm T}$；而 $A^{\mathrm T}-E=\begin{pmatrix}0&0\\1&1\end{pmatrix}$ 给出 $(1,-1)^{\mathrm T}$，二者不同。<br><b>要点</b>：特征值、行列式、迹、秩都是“相似（含转置）不变量”，特征向量不是——它依赖于具体的矩阵写法。",
   "kp": ["eigen-prop"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "judge", "n": 12,
   "stem": r"$n$ 阶方阵 $A$ 为正交矩阵的充要条件是 $A$ 的行（列）向量组为规范正交基。",
   "opts": [], "ans": r"正确",
   "steps": r"把 $A$ 按列分块 $A=(\gamma_1,\cdots,\gamma_n)$，则 $A^{\mathrm T}A=E$ 的第 $(i,j)$ 元就是 $\gamma_i^{\mathrm T}\gamma_j$，于是<br>$A^{\mathrm T}A=E\iff \gamma_i^{\mathrm T}\gamma_j=\begin{cases}1,&i=j\\0,&i\neq j\end{cases}$，即列向量两两正交且都是单位向量（规范正交）。<br>同理 $AA^{\mathrm T}=E$ 给出“行向量组规范正交”，而 $A^{\mathrm T}A=E\iff AA^{\mathrm T}=E$（同阶方阵）。$n$ 个两两正交的非零向量必线性无关，恰好构成 $\mathbb{R}^{n}$ 的基。<br><b>要点</b>：正交矩阵的三种等价说法——$A^{\mathrm T}A=E$、$A^{\mathrm T}=A^{-1}$、行（列）向量组是规范正交基。",
   "kp": ["symmetric-orth"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "judge", "n": 13,
   "stem": r"$\lvert kA\rvert=k^{n}\lvert A\rvert$（$A$ 为 $n$ 阶方阵；卷面数乘符号被扫描丢失，记作 $k$）。",
   "opts": [], "ans": r"正确",
   "steps": r"$kA$ 是把 $A$ 的<b>每一个</b>元素（因而每一行、每一列）都乘 $k$。按行列式的“某行有公因子可提出”性质，逐行提出：<br>$\lvert kA\rvert=k\lvert\,\text{第 1 行提出后的矩阵}\rvert=\cdots=k^{n}\lvert A\rvert$。<br>例（$n=2$）：$A=E$，$k=2$，则 $\lvert 2E\rvert=\begin{vmatrix}2&0\\0&2\end{vmatrix}=4=2^{2}\lvert E\rvert$ ✓。<br><b>要点</b>：数乘提出时要带阶数 $n$（常见错写成 $k\lvert A\rvert$）；与之对照，$\lvert A+B\rvert\neq\lvert A\rvert+\lvert B\rvert$，行列式对加法没有分配律。",
   "kp": ["determinant-prop"]},

  # ======================= 三、计算与解答题（14-19，共 60 分） =======================
  {"y": "2015-16-2", "paper": "乙A", "t": "big", "n": 14,
   "stem": r"（8 分）已知行列式 $D=\begin{vmatrix}1&x&y&z\\x&1&0&0\\y&0&1&0\\z&0&0&1\end{vmatrix}=1$（右端的 $1$ 与行列式在扫描件中挤在一起，按答案卷“要使得左边 $=$ 右边”反推），求 $x,y,z$。",
   "opts": [], "ans": r"$x=y=z=0$",
   "steps": r"<b>第 1 步（选展开行）</b>：第 4 行只有两个非零元 $a_{41}=z$、$a_{44}=1$，按第 4 行展开：<br>$D=z\cdot(-1)^{4+1}M_{41}+1\cdot(-1)^{4+4}M_{44}=-zM_{41}+M_{44}$。<br><b>第 2 步（算 $M_{41}$）</b>：划去第 4 行第 1 列，按剩下的第 1 行展开：$M_{41}=\begin{vmatrix}x&y&z\\1&0&0\\0&1&0\end{vmatrix}=x\cdot0-y\cdot0+z\cdot(1\cdot1-0\cdot0)=z$。<br><b>第 3 步（算 $M_{44}$）</b>：$M_{44}=\begin{vmatrix}1&x&y\\x&1&0\\y&0&1\end{vmatrix}=1\cdot(1-0)-x\cdot(x-0)+y\cdot(0-y)=1-x^{2}-y^{2}$。<br><b>第 4 步（合并）</b>：$D=-z\cdot z+(1-x^{2}-y^{2})=1-x^{2}-y^{2}-z^{2}$。<br><b>第 5 步（解方程）</b>：令 $D=1$，得 $x^{2}+y^{2}+z^{2}=0$；$x,y,z$ 为实数，平方和为零只能各自为零，故 $x=y=z=0$。<br><b>验算</b>：取 $x=y=z=1$，行列式按公式为 $1-3=-2$（脚本复算一致）；$x=y=z=0$ 时 $D=1$ ✓。<br><b>要点</b>：先在含零最多的行（列）展开；本题本质是分块矩阵 $\begin{pmatrix}1&u^{\mathrm T}\\u&E\end{pmatrix}$ 的 Schur 补，$D=1-u^{\mathrm T}u=1-\lVert u\rVert^{2}$。",
   "kp": ["determinant-calc", "determinant-prop"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "big", "n": 15,
   "stem": r"（10 分）设 $n$ 阶方阵 $A$ 和 $B$ 都可逆，求 $\begin{pmatrix}O&A\\B&D\end{pmatrix}^{-1}$（其中 $D$ 为任意 $n$ 阶方阵）。",
   "opts": [], "ans": r"$\begin{pmatrix}O&A\\B&D\end{pmatrix}^{-1}=\begin{pmatrix}-B^{-1}DA^{-1}&B^{-1}\\A^{-1}&O\end{pmatrix}$",
   "steps": r"<b>第 1 步（待定块）</b>：设逆矩阵按同阶块写为 $\begin{pmatrix}X_1&X_2\\X_3&X_4\end{pmatrix}$，其中每块都是 $n$ 阶。<br><b>第 2 步（块乘法）</b>：<br>$\begin{pmatrix}O&A\\B&D\end{pmatrix}\begin{pmatrix}X_1&X_2\\X_3&X_4\end{pmatrix}=\begin{pmatrix}AX_3&AX_4\\BX_1+DX_3&BX_2+DX_4\end{pmatrix}=\begin{pmatrix}E&O\\O&E\end{pmatrix}$。<br><b>第 3 步（逐块比较）</b>：由 $AX_3=E$ 得 $X_3=A^{-1}$（用到 $A$ 可逆）；由 $AX_4=O$ 及 $A$ 可逆得 $X_4=O$；由 $BX_2+DX_4=E$ 得 $BX_2=E$，即 $X_2=B^{-1}$；最后由 $BX_1+DX_3=O$ 得 $BX_1=-DA^{-1}$，即 $X_1=-B^{-1}DA^{-1}$（用到 $B$ 可逆）。<br><b>第 4 步（写出结果）</b>：$\begin{pmatrix}O&A\\B&D\end{pmatrix}^{-1}=\begin{pmatrix}-B^{-1}DA^{-1}&B^{-1}\\A^{-1}&O\end{pmatrix}$。<br><b>验算</b>：把两者相乘，左上 $O\cdot(-B^{-1}DA^{-1})+A\cdot A^{-1}=E$，右上 $O\cdot B^{-1}+AO=O$，左下 $B(-B^{-1}DA^{-1})+DA^{-1}=O$，右下 $BB^{-1}+DO=E$ ✓（已用随机可逆块脚本复核）。<br><b>要点</b>：分块求逆只做“块乘法 + 逐块比较”，切勿对块用 $\lvert\cdot\rvert$ 或整体公式；注意本题四块中 $A$ 在右上、$B$ 在左下，结果里 $D$ 只出现在左上块，且 $D$ 不需可逆。",
   "kp": ["block-matrix", "inverse-matrix"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "big", "n": 16,
   "stem": r"（10 分）已知向量组 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，讨论 $\beta_1=2\alpha_1+3\alpha_2$，$\beta_2=\alpha_2+4\alpha_3$，$\beta_3=\alpha_1+5\alpha_3$ 的线性相关性。",
   "opts": [], "ans": r"$\beta_1,\beta_2,\beta_3$ 线性无关（其系数矩阵行列式为 $22\neq0$）",
   "steps": r"<b>第 1 步（设线性组合为零）</b>：令 $k_1\beta_1+k_2\beta_2+k_3\beta_3=0$，代入 $\beta_i$ 的表达式并按 $\alpha_1,\alpha_2,\alpha_3$ 归并：<br>$(2k_1+k_3)\alpha_1+(3k_1+k_2)\alpha_2+(4k_2+5k_3)\alpha_3=0$。<br><b>第 2 步（用 $\alpha$ 组无关）</b>：因 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，三个系数必须全为零：<br>$\begin{cases}2k_1+0\cdot k_2+k_3=0\\3k_1+k_2+0\cdot k_3=0\\0\cdot k_1+4k_2+5k_3=0\end{cases}$，其系数矩阵 $K=\begin{pmatrix}2&0&1\\3&1&0\\0&4&5\end{pmatrix}$。<br><b>第 3 步（算行列式）</b>：$\lvert K\rvert=2(1\cdot5-0\cdot4)-0\cdot(\ )+1(3\cdot4-1\cdot0)=10+12=22\neq0$。<br><b>第 4 步（结论）</b>：$K$ 可逆，齐次方程组只有零解 $k_1=k_2=k_3=0$，故 $\beta_1,\beta_2,\beta_3$ 线性无关。<br><b>要点</b>：$(\beta_1,\beta_2,\beta_3)=(\alpha_1,\alpha_2,\alpha_3)K$，$K$ 可逆时两组“同秩、同相关”，$\lvert K\rvert=0$ 时则相关；系数按列写成 $K$，别把 $\beta$ 的系数按行排列。",
   "kp": ["vector-dep", "vector-represent"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "big", "n": 17,
   "stem": r"（10 分）解齐次线性方程组 $\begin{cases}x_1+2x_2+x_3-x_4=0\\3x_1+6x_2-x_3-3x_4=0\\5x_1+10x_2+x_3-5x_4=0\end{cases}$",
   "opts": [], "ans": r"$X=k_1\begin{pmatrix}-2\\1\\0\\0\end{pmatrix}+k_2\begin{pmatrix}1\\0\\0\\1\end{pmatrix},\ k_1,k_2\in\mathbb{R}$",
   "steps": r"<b>第 1 步（写系数矩阵并消元）</b>：$A=\begin{pmatrix}1&2&1&-1\\3&6&-1&-3\\5&10&1&-5\end{pmatrix}$，作 $r_2-3r_1,\ r_3-5r_1$：<br>$\to\begin{pmatrix}1&2&1&-1\\0&0&-4&0\\0&0&-4&0\end{pmatrix}\xrightarrow{r_3-r_2}\begin{pmatrix}1&2&1&-1\\0&0&-4&0\\0&0&0&0\end{pmatrix}$。<br><b>第 2 步（化最简形）</b>：$r_2\div(-4)$ 后 $r_1-r_2$：$\to\begin{pmatrix}1&2&0&-1\\0&0&1&0\\0&0&0&0\end{pmatrix}$。<br><b>第 3 步（判解）</b>：$r(A)=2\lt n=4$，有无穷多解，基础解系含 $4-2=2$ 个向量；主元在第 1、3 列，故 $x_1,x_3$ 为基本未知量，$x_2,x_4$ 为自由未知量。<br><b>第 4 步（写同解方程）</b>：$x_1=-2x_2+x_4$，$x_3=0$。<br><b>第 5 步（取基础解系）</b>：令 $(x_2,x_4)=(1,0)$ 得 $\xi_1=(-2,1,0,0)^{\mathrm T}$；令 $(x_2,x_4)=(0,1)$ 得 $\xi_2=(1,0,0,1)^{\mathrm T}$。<br><b>第 6 步（通解）</b>：$X=k_1\xi_1+k_2\xi_2$，$k_1,k_2\in\mathbb{R}$。<br><b>验算</b>：$\xi_1$ 代入第一式 $-2+2+0-0=0$，第二式 $-6+6-0-0=0$，第三式 $-10+10+0-0=0$ ✓；$\xi_2$ 代入第一式 $1-1=0$，第二式 $3-3=0$，第三式 $5-5=0$ ✓。<br><b>要点</b>：齐次方程组只需行变换化最简形；自由未知量取标准单位向量，通解写成基础解系的线性组合。",
   "kp": ["system-solve", "system-structure"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "big", "n": 18,
   "stem": r"（10 分）设 $V_1=\{x=(x_1,x_2,\cdots,x_n)\mid x_1+x_2+\cdots+x_n=0\}$，$V_2=\{x=(x_1,x_2,\cdots,x_n)\mid x_1+x_2+\cdots+x_n=1\}$，验证 $V_1,V_2$ 是不是向量空间，为什么？",
   "opts": [], "ans": r"$V_1$ 是向量空间；$V_2$ 不是向量空间",
   "steps": r"<b>($V_1$) 对加法封闭</b>：任取 $x,y\in V_1$，即 $\sum x_i=0,\ \sum y_i=0$，则 $\sum(x_i+y_i)=0+0=0$，故 $x+y\in V_1$。<br><b>对乘法封闭</b>：对任意 $k\in\mathbb{R}$，$\sum kx_i=k\sum x_i=0$，故 $kx\in V_1$。<br><b>非空</b>：零向量 $(0,\cdots,0)\in V_1$（运算封闭 + 非空即已满足 8 条公理，因为其余公理由 $\mathbb{R}^{n}$ 的运算继承）。所以 $V_1$ 是向量空间（它是齐次方程组 $x_1+\cdots+x_n=0$ 的解空间，$\dim V_1=n-1$）。<br><b>($V_2$) 不含零向量</b>：零向量满足 $\sum 0=0\neq1$，故 $0\notin V_2$，仅此一条即知 $V_2$ 不是向量空间。<br><b>($V_2$) 对加法也不封闭</b>：取 $x=(1,0,\cdots,0),\ y=(1,0,\cdots,0)$，二者都在 $V_2$ 中，但 $x+y=(2,0,\cdots,0)$ 的分量和为 $2\neq1$，不在 $V_2$ 中；对加法不封闭是更本质的理由。<br><b>要点</b>：判断向量空间只看三条——非空（含 $0$）、对加法封闭、对数乘封闭；凡定义里带“$=1$”这类非零常数项的解集都不是子空间（$V_2$ 只是 $V_1$ 的一个平移，称为仿射子空间）。",
   "kp": ["vector-space"]},

  {"y": "2015-16-2", "paper": "乙A", "t": "big", "n": 19,
   "stem": r"（12 分）设 $A=\begin{pmatrix}2&-2&0\\-2&1&-2\\0&-2&0\end{pmatrix}$，求正交矩阵 $T$，使得 $T^{-1}AT$ 为对角矩阵。",
   "opts": [],
   "ans": r"$T=\dfrac13\begin{pmatrix}2&2&1\\1&-2&2\\-2&1&2\end{pmatrix}$，$T^{-1}AT=\begin{pmatrix}1&0&0\\0&4&0\\0&0&-2\end{pmatrix}$",
   "steps": r"<b>第 1 步（特征值）</b>：$\lvert\lambda E-A\rvert=\begin{vmatrix}\lambda-2&2&0\\2&\lambda-1&2\\0&2&\lambda\end{vmatrix}=\lambda^{3}-3\lambda^{2}-6\lambda+8=(\lambda-1)(\lambda-4)(\lambda+2)$，故 $\lambda_1=1,\ \lambda_2=4,\ \lambda_3=-2$（迹 $3=1+4-2$、行列式 $-8$ 可校验）。<br><b>第 2 步（逐个求特征向量）</b>：$\lambda=1$ 时 $E-A\to$ 得 $x_1=2x_2,\ x_3=-2x_2$，取 $p_1=(2,1,-2)^{\mathrm T}$；$\lambda=4$ 时得 $x_1=-x_2,\ x_2=-2x_3$，取 $p_2=(2,-2,1)^{\mathrm T}$；$\lambda=-2$ 时得 $x_2=x_3,\ x_1=\frac12x_2$，取 $p_3=(1,2,2)^{\mathrm T}$。<br><b>第 3 步（正交性）</b>：特征值互异且 $A$ 实对称，故 $p_1,p_2,p_3$ 自动两两正交（如 $p_1^{\mathrm T}p_2=4-2-2=0$），只需单位化，无需施密特正交化。<br><b>第 4 步（拼 $T$）</b>：$T=(\eta_1,\eta_2,\eta_3)=\frac13\begin{pmatrix}2&2&1\\1&-2&2\\-2&1&2\end{pmatrix}$，$T^{\mathrm T}T=E$、$\lvert T\rvert=-1$，故 $T^{-1}AT=\mathrm{diag}(1,4,-2)$。<br><b>要点</b>：实对称矩阵一定可正交对角化；$T$ 的列序须与对角元顺序一致，单位化别漏 $\frac13$。",
"kp": ["eigenvalue", "symmetric-orth", "spectral"]},
]
