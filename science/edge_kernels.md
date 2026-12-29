# Propagation estimates for the thermal derivative

[Converse](edge_converse.md) · [Band-edge theorem](band_edge.md)

We bound the distant part of the derivative of the purified state. Distances are measured in thermal lengths $`L=\sqrt B`$, and the dimensionless time horizon in this calculation is $`T_0=\tau/L^2`$. Throughout $`0\le t\le\tau`$ and $`B\le b\le2B`$. A factor $`a_j`$ may change between lines but is always bounded by a fixed polynomial in $`1+j`$ times $`C e^{-cj^2}`$.

## Partition and local size

Let $`\eta`$ be smooth, nonincreasing, equal to one on $`(-\infty,0]`$ and zero on $`[1,\infty)`$. For $`w\ge0`$ take $`\eta_0(w)=\eta(w)`$ and, for $`j\ge1`$,

```math
\eta_j(w)=\eta(w-j)-\eta(w-j+1).
```

Their sum is one by telescoping. Set $`E(k)=2-2\cos k`$, $`w=L\sqrt{E(k)}=2L|\sin(k/2)|`$, and

```math
m_j(k)=\eta_j(w)\,g_b(E(k)),\qquad
g_b(E)=\frac{bE}{4\cosh(bE/2)} .
```

The even periodic multipliers are smooth. At zero the right derivatives of the cutoffs of every positive order vanish. The corresponding matrices $`G_j`$ use the sine basis on the open chain. Only finitely many shells are nonzero at fixed $`L`$.

In the variable $`u=Lk`$ on the principal period, the support lies in $`|u|\le C(1+j)`$, since $`2|k|/\pi\le2|\sin(k/2)|`$. Every fixed order derivative in $`u`$ of $`m_j(u/L)`$ is bounded by $`a_j`$. Indeed $`bE=(b/B)w^2`$, the derivatives of $`w`$ on either side of zero are bounded in these units, and the hyperbolic factor decays exponentially in $`w^2`$. The support has $`w\ge j-1`$ for $`j\ge1`$.

The finite-chain sine functions have squared amplitude at most $`2/(N+1)`$, with momenta spaced by $`\pi/(N+1)`$. For $`N\ge L`$ there are at most $`C(1+j)(N+1)/L`$ available momenta in the support. Therefore every column has

```math
\sum_x |G_j(x,y)|^2\le a_j^2/L .
```

## Outside the slow propagation region

Write the full-line kernel as

```math
p_t(d)=\frac1{2\pi}\int_{-\pi}^{\pi}
e^{i(kd-tE(k))}m_j(k)\,dk .
```

For any fixed decay power $`M`$ and forward differences in the row coordinate of order $`\ell=0,1,2`$,

```math
|\nabla^\ell p_t(d)|
\le a_j L^{-1-\ell}(1+|d|/L)^{-M}
```

whenever $`|d|\ge C_*(1+j)L(1+T_0)`$ with sufficiently large absolute $`C_*`$. To prove it, rescale to $`u=Lk`$. The phase is $`\Phi(u)=ud/L-t E(u/L)`$. The derivative of the second term has magnitude at most $`C T_0(1+j)`$ on the support. Every higher derivative is bounded by $`C_m T_0`$ for $`L\ge1`$. Hence $`|\Phi'|\ge |d|/(2L)`$ on a neighborhood of the support, and the reciprocal and its derivatives through any fixed order have magnitude at most $`C_m L/|d|`$ there.

The difference multiplier $`(e^{iu/L}-1)^\ell`$ and its derivatives cost at most $`C_m (1+j)^\ell L^{-\ell}`$. Integrate by parts $`M`$ times, replacing an amplitude $`A`$ by $`-\partial_u(A/(i\Phi'))`$ each time. This operator is used only where the phase derivative is separated from zero, with the quotient extended by zero off the amplitude support. Each step gains a factor $`L/|d|`$. Periodic endpoint terms cancel because $`d`$ is integral. The integration length on the support is at most $`C(1+j)`$, absorbed into $`a_j`$. The measure supplies the remaining $`1/L`$.

For the open chain the exact sine kernel is the sum over integers $`n`$ of

```math
p_t(x-y+2n(N+1))-p_t(x+y+2n(N+1)).
```

This follows by odd periodic extension or discrete Fourier sampling. All image distances have magnitude at least $`|x-y|`$. Since the image spacing is at least $`2L`$, summing the estimate with two extra powers gives the same stated bound with $`|d|=|x-y|`$. This also works for differences in the row index inside the chain. No infinite-volume boundary estimate for a differentiated output is needed.

## Trace norm estimates

Use the far columns $`y>r+D_j`$ defined in the [converse](edge_converse.md#separate-near-and-far-columns). Let $`P_t=e^{-iht}F_j`$. Take $`\chi_x`$ to be a fixed smooth step at $`(x-r-1)/L`$ that is zero through argument zero and one from argument one onward. Its differences of orders one through three are bounded by constants times the corresponding inverse powers of $`L`$. Take a sufficiently large volume so the transition is well inside the far end. If the far column set is empty its bounds hold trivially.

For every row up to the end of the transition plus a fixed stencil margin, and every far column, we may apply the propagation estimate. Choose $`A_0`$ in $`D_j`$ large enough for this with room for neighboring indices. Write $`W_{xy}=(1+|x-y|/L)^{-M}`$, with $`M\ge6`$. Row differences through order two of $`P_t`$ are bounded by $`a_j L^{-1-\ell}W_{xy}`$. The commutator acts on each column $`p`$ by

```math
\begin{aligned}
([h,\chi]p)_x
&=-(\chi_{x+1}-2\chi_x+\chi_{x-1})p_x\\
&\quad-\sum_{e=\pm1}(\chi_{x+e}-\chi_x)(p_{x+e}-p_x).
\end{aligned}
```

Thus the commutator matrix has entries bounded by $`a_j L^{-3}W_{xy}`$ and first differences bounded by $`a_j L^{-4}W_{xy}`$, by the discrete product rule. It occupies at most $`C L`$ rows. A first-difference estimate on the cutoff alone would lose one power of $`L`$.

To convert these bounds to nuclear norms, take a slab of $`m\le C L`$ rows. For a matrix $`M_0`$ on those rows, let $`\nabla`$ take adjacent differences within the slab. Factoring through $`(I+L^2\nabla^\dagger\nabla)^{1/2}`$ and using the Schatten Cauchy–Schwarz inequality gives

```math
\Vert M_0\Vert_1
\le C\left(\Vert M_0\Vert_2^2+L^2\Vert\nabla M_0\Vert_2^2\right)^{1/2}.
```

Indeed the squared Hilbert–Schmidt norm of the inverse factor equals the sum of $`(1+4L^2\sin^2(\pi l/(2m)))^{-1}`$ for $`0\le l\lt m`$, by the cosine eigenbasis of the path Laplacian. The sum is bounded by a constant times $`\sum_{l\ge0}(1+l^2)^{-1}`$. The differences impose no conditions across slab boundaries.

At row distance at least $`D`$ from the far columns, their summed squared weights obey

```math
\sum_{y>r+D_j}W_{xy}^2
\le C L(1+D/L)^{-2M+1}.
```

On the commutator slab, $`D/L\ge c(1+T_0)`$. Combining the row count, column sum and slab inequality proves

```math
\Vert[h,\chi]P_t\Vert_1
\le a_j L^{-2}(1+T_0)^{-2}.
```

For the initial matrix $`(I-\chi)F_j`$, the corresponding entry and first-difference bounds are $`a_j L^{-1} W_{xy}`$ and $`a_j L^{-2} W_{xy}`$. Divide its support into slabs of width $`\lceil L\rceil`$ working leftward from the transition, with the final slab possibly shorter. On slab number $`l`$ starting at zero, $`D/L\ge c(1+T_0+l)`$. Its nuclear norm is at most $`a_j(1+T_0+l)^{-2}`$. Sum the padded slab matrices by the triangle inequality to get $`\Vert(I-\chi)F_j\Vert_1\le C a_j`$, independent of the footprint.

These two bounds complete the [distant derivative cancellation](edge_converse.md#cancel-the-distant-derivative).
