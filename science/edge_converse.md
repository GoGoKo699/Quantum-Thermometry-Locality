# Why fast controls cannot bypass slow thermal transport

[Band-edge theorem and receiver](band_edge.md) · [Allowed experiments](model_and_results.md#operational-resources) · [Kernel estimates](edge_kernels.md)

The fastest waves cross order $`\tau`$ sites in time $`\tau`$. Using only that velocity with the density of thermal modes would count order $`\tau/\sqrt B`$ temporal samples. At the quadratic band edge the waves sensitive to temperature are slower. We show how to remove distant contributions to the temperature derivative even when the controlled experiment destroys Gaussianity.

Use $`\nu=2`$, $`L=\sqrt B`$, $`T_0=\tau/L^2`$ and $`Q=1+r/L+T_0`$. The other edge follows by [spin conjugation](band_edge.md#theorem). Work on an open chain of $`N`$ sites with $`N`$ arbitrarily large. Write $`h`$ for its one-particle Hamiltonian and $`\lambda=\log b`$. Constants below are independent of the temperature within the octave, the controller, and all sufficiently large volumes.

## Purify the initial state

Dilate the apparatus, instruments and records as in the [complete-record argument](locality_converse.md#compressing-an-arbitrary-adaptive-experiment). Keep their environments. Let $`U_t`$ denote this parameter-independent joint evolution. A decision made earlier can be stored until the common terminal time. Include $`N`$ extra spins only for a mathematical purification, with no physical access and no dynamics on them.

Use Jordan–Wigner ordering from the extra spins through physical sites $`N,N-1,\ldots,1`$, keeping the apparatus outside this fermion representation. Nearest-neighbor exchange still gives the same symmetric hopping matrix. In each real sine eigenmode of energy $`E`$, occupy one orbital with components

```math
\left(\sqrt{f_b(E)},\,\sqrt{1-f_b(E)}\right)
```

in the physical and extra copies respectively. The resulting Slater determinant has physical covariance $`f_b(h)`$ and the Gibbs spin marginal. Indeed even physical products cancel the extra Jordan–Wigner strings and odd expectations vanish by number symmetry. Wick's rule gives the thermal state for the physical hopping Hamiltonian in this reversed ordering. Tensor in the purified initial apparatus to obtain $`\Psi_b`$.

For a matrix $`F`$ from extra sites to physical sites, write

```math
K(F)=d\Gamma
\begin{pmatrix}
0&-iF\\ iF^\dagger&0
\end{pmatrix}.
```

Here $`d\Gamma`$ denotes the number-conserving bilinear with the indicated one-particle matrix. This map is real-linear. Differentiating each occupied orbital rotates it toward the orthogonal vector $`(-\sqrt{1-f},\sqrt f)`$ at angular speed $`bE\sqrt{f(1-f)}/2`$. Hence

```math
\begin{aligned}
\partial_\lambda\Psi_b&=-iK(g_b(h))\Psi_b,\\
g_b(E)&=\frac{bE}{4\cosh(bE/2)} .
\end{aligned}
```

We need two different estimates. With $`\Vert\cdot\Vert_1`$ and $`\Vert\cdot\Vert_2`$ on matrices denoting nuclear and Hilbert–Schmidt norms,

```math
\begin{aligned}
\Vert K(F)\Vert_{\rm op}&\le\Vert F\Vert_1,\\
\Vert(K(F)-\langle K(F)\rangle)\Psi_b\Vert
&\le\sqrt2\,\Vert F\Vert_2 .
\end{aligned}
```

The one-particle eigenvalues come in pairs of opposite singular values, and a fermionic occupation sum cannot exceed the sum of the positive ones in absolute value. For the second bound write $`P`$ for the occupied projector and $`A`$ for the displayed block matrix. Acting on the determinant, the centered bilinear creates only mutually orthogonal single replacements of occupied orbitals by empty ones. Its squared norm is $`\Vert(I-P)AP\Vert_2^2\le\Vert A\Vert_2^2`$.

## Separate near and far columns

Use the [smooth momentum partition](edge_kernels.md#partition-and-local-size) $`g_b(h)=\sum_{j\ge0}G_j`$. The shell index $`j`$ measures momentum in units of $`1/L`$. Its typical speed is at most $`C(1+j)/L`$. In all estimates $`a_j`$ denotes a summable bound of form $`C(1+j)^p e^{-c j^2}`$, with constants allowed to change. Take

```math
D_j=\left\lceil A_0(1+j)L(1+T_0)\right\rceil,
```

with a sufficiently large numerical $`A_0`$. Split the **extra** columns of $`G_j`$ into $`H_j`$ on $`y\le r+D_j`$ and $`F_j`$ on the rest, padding by zeros. The column estimate in the [kernel proof](edge_kernels.md) gives

```math
\Vert H_j\Vert_2^2\le a_j^2(r+D_j)/L .
```

Let $`O`$ be any effect on the complete accessible output and $`O_0=U_\tau^\dagger O U_\tau`$. The derivative of its probability is the expectation of $`i[K(g_b(h)),O_0]`$. For each near term, subtract its scalar mean and use Cauchy–Schwarz. The total absolute contribution is at most

```math
2\sqrt2\sum_j\Vert H_j\Vert_2 \le C\sqrt Q .
```

This uses only an initial-state variance. It makes no restriction on how the controller redistributes those excitations.

## Cancel the distant derivative

Fix one far matrix $`F=F_j`$. Let $`\chi`$ be a smooth spatial cutoff sampled on the physical sites. It vanishes through site $`r+1`$ and is one beyond a transition of width $`L`$. Define

```math
P_t=e^{-iht}F,\qquad
A_t=U_t^\dagger K(\chi P_t)U_t .
```

Every bilinear in $`K(\chi P_t)`$ joins an extra spin to a physical site above $`r+1`$. In the chosen ordering its full spin string lies outside the controlled region. Therefore it commutes with every apparatus and contact operation, even parity-changing gates. At the final time it commutes with $`O`$, so $`[A_\tau,O_0]=0`$. Instantaneous control gates cause no jumps in $`A_t`$.

Between gates only the free bath Hamiltonian contributes to the Heisenberg commutator. Its one-particle action on the physical row of $`K(M)`$ gives $`K(ihM)`$ after including the factor $`i`$. The explicit derivative contributes $`K(-i\chi hP_t)`$. Thus exactly

```math
\dot A_t=U_t^\dagger K(i[h,\chi]P_t)U_t.
```

This is where the support restriction enters. The free propagator describes the comparison operator. It need not describe any actual controlled state. Subtract $`A_\tau`$ from $`K(F)`$ before taking its commutator with $`O_0`$. Integration and the nuclear norm estimate yield

```math
\begin{aligned}
\Vert K(F)-A_\tau\Vert_{\rm op}
&\le\Vert(I-\chi)F\Vert_1\\
&\quad+\int_0^\tau\Vert[h,\chi]P_t\Vert_1\,dt .
\end{aligned}
```

The [propagation and row estimates](edge_kernels.md#trace-norm-estimates) prove, uniformly in $`0\le t\le\tau`$,

```math
\begin{aligned}
\Vert(I-\chi)F\Vert_1 &\le a_j,\\
\Vert[h,\chi]P_t\Vert_1&\le a_j L^{-2}(1+T_0)^{-2}.
\end{aligned}
```

The time integral is at most $`a_j T_0/(1+T_0)^2`$. Summing over shells costs a constant for the far contribution. In particular, arbitrary interventions are never multiplied by an error per intervention.

## From probabilities to global risk

Combining both bounds gives $`|\partial_\lambda\Pr_b(O)|\le C\sqrt Q`$ on the entire octave for every final effect. With $`b=B`$, $`b'=B e^{d/\sqrt Q}`$ and $`0\lt d\le\log 2`$ sufficiently small, integration bounds the total variation distance of every binary decision by one half. This estimate is uniform in all sufficiently large finite baths and all allowed dilations.

Pass first to the half-chain using [local convergence of finite experiments](locality_converse.md#infinite-bath-and-continuous-records), and then to the operational limits in the [model](model_and_results.md#operational-resources). Only the two probabilities of a finite decision must converge. In particular we never differentiate an infinite-volume approximation.

Choose the closer of the two log temperatures from any reported estimate. At least one hypothesis has error probability at least one quarter. An error costs squared loss at least $`d^2/(4Q)`$, proving the required lower bound $`d^2/(16Q)`$. Together with the [packet measurement](band_edge.md#estimation-and-resource-accounting) this proves the two-resource law.
