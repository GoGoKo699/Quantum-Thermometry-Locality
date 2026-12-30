# Learning temperature with an unknown chemical potential

An unknown Fermi energy shifts the part of the spectrum that responds to cooling. A narrow detector tuned to one energy can confuse this displacement with a change in temperature. We measure a bank of bands on a single preparation. A cumulative count locates the crossing and two nearby bands determine the slope.

## Model and claim

Use the [XX half-chain](model_and_results.md) with known dimensionless dispersion $`E(k)=\nu-2\cos k`$. The initial state is gauge-invariant Gaussian with covariance

```math
C_{b,\mu}=f_{b,\mu}(h_B),\qquad
f_{b,\mu}(E)=\frac{1}{1+e^{b(E-\mu)}}.
```

The chemical potential $`\mu`$ is in units of $`J`$ and belongs to a known compact interval $`I`$ strictly inside the band. It affects the preparation alone. Subsequent evolution uses the known hopping and field. The dimensionless inverse temperature $`b`$ is in the known octave $`[B,2B]`$. Keep the same first-$`r`$ contact, apparatus and elapsed-time budget $`\tau`$ as in the [operational model](model_and_results.md#operational-resources).

For all sufficiently large $`B`$ and every $`r\ge1,\tau\ge0`$,

```math
\inf_{\rm protocols}\sup_{b,\mu}
\mathbb E_{b,\mu}(\widehat{\log b}-\log b)^2
=\Theta_{I,\nu}\left(\min\{1,B/(r+\tau)\}\right).
```

This includes biased estimators. It requires no prior estimate of the crossing within a thermal width. The attaining temporal construction uses a coherent lead and many final occupation measurements. Whether one counted sensor attains the same law with unknown chemical potential is a separate question.

For the lower bound fix any $`\mu_0\in I`$. In the [interior converse](low_temperature.md#converse), replace the initial energy variable by $`E-\mu_0`$. The compressed spectral density stays bounded by a constant times the marginal length near the shifted crossing. The locality step involves the actual known dynamics, which are unchanged. The same two-temperature test proves the claimed lower order.

## Simultaneous packets for many energies

Use scaled coordinates $`a=b/B\in[1,2]`$ and $`x=B\mu`$. For every integer $`j`$ from $`\lfloor B\min I\rfloor-8`$ to $`\lceil B\max I\rceil+8`$ we want modes centered near energy $`j/B`$. Write

```math
p_j(a,x)=\ell(a(j-x)),\qquad \ell(z)=(1+e^z)^{-1}.
```

We construct $`M`$ orthonormal modes per bin, mutually orthogonal also across bins, with $`M\asymp (r+\tau)/B`$ whenever the latter ratio is sufficiently large. Write $`m_j(a,x)`$ for the **actual expected occupation fraction** in bin $`j`$. Write norm for the Euclidean or Hilbert-space norm, as appropriate. For any fixed small $`\epsilon\gt0`$ we can ensure uniformly

```math
|m_j-p_j|+\mathrm{norm}(\nabla_{a,x}(m_j-p_j))\le\epsilon .
```

Constants, including the required budget ratio, may depend on this fixed tolerance. The fit below uses the actual means, so a fixed energy resolution does not create residual bias.

Use windows of length $`L=\lceil KB\rceil`$ and a larger compact interior energy interval covering all target energies for large $`B`$. The corresponding negative momenta have velocities $`2\sin k\le -v_0\lt0`$, with fixed $`v_0`$ after a small enlargement. Choose each carrier $`k_j`$ nearest to its target on the grid $`4\pi\mathbb Z/(L+1)`$. Then $`|B E(k_j)-j|\le4\pi/K`$. Take $`K`$ large enough for distinct grid points. On a window beginning after site $`s`$ use

```math
\psi_j(s+l)=\sqrt{\frac2{L+1}}\sin\frac{\pi l}{L+1}
\,e^{ik_j(s+l)},\quad 1\le l\le L.
```

The squared envelope has only the Fourier harmonics $`0,\pm1`$ on the $`L+1`$ grid, including its zero at $`l=0`$. Distinct carriers differ by at least two grid steps and by less than a half circle in this negative momentum interval, giving exact orthogonality. Disjoint windows preserve it. Using adjacent single Fourier steps would give an overlap of magnitude one half.

For spatial access put the windows within the first $`r`$ sites. For temporal access join a matched vacuum lead at the boundary. Use disjoint output windows centered in $`[-v_0\tau/2,-v_0\tau/4]`$. When $`\tau/L`$ is large, all of their backward centers are at least $`v_0\tau/2`$ into the bath. The two arrangements supply respectively order $`r/L`$ or $`\tau/L`$ windows. Use the larger resource.

Here are details of uniform accuracy. On the full line the sine envelope gives energy and velocity residual norms at most $`2\pi/(L+1)`$ around each carrier by taking the first difference. For a time window centered at $`s_0`$ the backwards packet $`\phi=e^{ih\tau}\psi_j`$ satisfies

```math
\mathrm{norm}((X-s_0+\tau v(k_j))\phi)
\le L+2\pi\tau/(L+1).
```

This follows by Fourier differentiation, as in the [packet transport calculation](low_temperature.md#one-site-temporal-readout). Its norm outside the bath is bounded by twice the right side divided by $`v_0\tau`$. A lead of length $`O(\tau)`$ suffices. Keeping its far end at distance at least $`16e\tau`$ from the windows changes each backwards vector by at most $`2\sum_{l\ge16e\tau}(2\tau)^l/l!`$ by the hopping expansion. Let $`q`$ be the actual bath component. Thus $`\mathrm{norm}(\phi-q)`$ is uniformly small. For a spatial window take $`\phi=q=\psi_j`$.

For any fixed $`\eta\gt0`$ choose $`K`$ so that the scaled carrier rounding error is below $`\eta/2`$. Outside $`|BE-j|\le\eta`$ the full-line spectral norm of the packet is at most $`4\pi/(K\eta)`$ by the energy residual and invariance under free evolution. Odd extension of $`q`$ from the bath intertwines the half-line and full-line Hamiltonians. Reflection commutes with spectral projections, so its half-line off-band norm is at most

```math
\sqrt2\left(\frac{4\pi}{K\eta}+\mathrm{norm}(\phi-q)\right).
```

The expected occupation is $`\langle q,f_{b,\mu}(h_B)q\rangle`$. As functions of $`y=BE`$, the logistic $`\ell(a(y-x))`$ and its two parameter derivatives are uniformly bounded and uniformly Lipschitz in $`y`$. Indeed the only extra factors are powers of $`y-x`$ multiplying exponentially decaying derivatives. Integrate over the band and its complement, using also $`1-\mathrm{norm}(q)^2\le 2\mathrm{norm}(\phi-q)`$. First choose $`\eta`$ small, then $`K`$ large, then the fixed threshold on the budget ratio and $`B`$ large. This proves the claimed uniform accuracy of the means and gradients. Only per-mode accuracy was used.

## Locating the crossing without a search penalty

Measure occupations in the constructed basis by one number-preserving rotation and occupation readout, on the contacted block or on the lead. As in the [single-count argument](low_temperature.md#estimate-from-a-single-count), these are physical spin measurements within the allowed region. Let $`N_j`$ be the count of the $`M`$ modes in bin $`j`$.

For any set of $`s`$ bins, the sum of their counts has the law of a sum of $`sM`$ independent Bernoulli variables. In fact the state restricted to that union is gauge-invariant Gaussian, and a unitary diagonalizing its compressed covariance leaves the **total** particle number invariant. In the diagonal basis Wick's formula factors the occupation law. Thus a deviation by $`u`$ from the mean has either one-sided tail at most $`\exp[-2u^2/(sM)]`$ by Hoeffding. Individual bins need not be independent.

Choose $`j_*`$ maximizing the prefix sum $`\sum_{i\le j}(N_i-M/2)`$ over the bin range, including the empty prefix indexed by one below its start. Break ties by smallest index. For $`i\ge x+1/2`$ the mean increment is at most $`-cM`$, while for $`i\le x-1/2`$ it is at least $`cM`$, since $`\epsilon`$ is smaller than half the logistic margin there.

If a maximizing index lies above $`x+2`$, its prefix must beat or tie the prefix ending at $`\lceil x+1/2\rceil-1`$. The intervening $`s`$ bins have negative mean drift and their total must deviate by at least $`csM`$. Summing over lengths costs at most $`\sum_{s\ge1}e^{-2c^2sM}`$. Compare on the left with the prefix ending at $`\lfloor x-1/2\rfloor`$ in the same way. Therefore

```math
\Pr\{|j_*-x|\gt2\}\le C e^{-c' M}.
```

There is no factor proportional to the number of candidate energies.

## Fitting the slope from two bands

For an index $`j`$ with $`|j-x|\le2`$ consider the rectangle $`a\in[1,2]`$ and $`x\in[j-2,j+2]\cap BI`$. The two ideal means at $`j-3,j+3`$ have an inverse with uniformly bounded Lipschitz constant on this rectangle. Indeed both logits $`z_\pm=\log((1-p_{j\pm3})/p_{j\pm3})`$ lie in $`[-10,10]`$, and

```math
a=(z_+-z_-)/6,\qquad x-j=-(z_++z_-)/(2a).
```

These formulas bound parameter distance by a constant times Euclidean distance of mean vectors. The gradient approximation on the convex rectangle perturbs every difference of predictions by at most $`\sqrt2\epsilon`$ times parameter distance. Choosing $`\epsilon`$ sufficiently small preserves a uniform lower Lipschitz bound for the **actual** pair of means.

Use $`j=j_*`$ and minimize distance of the actual predictions to the observed pair of fractions on this rectangle. Return $`\log B+\log\hat a`$. If either bin is unavailable or the rectangle empty, use the log-octave midpoint. Everything uses known dynamics and apparatus settings. The continuous fit can also be replaced by a mesh of order $`M^{-1/2}`$, including both ends of each coordinate, using bounded gradients.

On the good localization event the true point is feasible and the norm of its prediction error bounds that of the minimizer. The inverse bound and triangle inequality therefore bound squared log error by a constant times the sum of the two squared count-fraction errors. To account for selection, sum these nonnegative errors over **all** indices within two of the true $`x`$, at most five candidates. Each individual fraction has unconditional variance at most $`1/(4M)`$. The bad event costs at most $`(\log2)^2 C e^{-c'M}`$ by clipping. The total risk is $`O(1/M)`$. Below the fixed budget threshold the midpoint gives the required bound after increasing the constant.

## Interpretation and checks

Local thermal susceptibility, as in [De Pasquale et al.](https://arxiv.org/abs/1504.07787), addresses sensitivity of equilibrium marginals. The [known-crossing packet argument](low_temperature.md) supplies the propagation and concentration mechanism here. Using many exactly orthogonal carriers, locating the crossing and fitting two actual means address the unknown preparation offset. The model does not cover an unknown hopping calibration or a chemical potential approaching a band edge with temperature.

The [NumPy check](../verification/check_extension.py) compares even and adjacent carrier steps, verifies two-band identifiability and checks the finite packet Jacobian by a half-chain sine transform. It exercises finite examples, leaving the uniform bounds to the proof.
