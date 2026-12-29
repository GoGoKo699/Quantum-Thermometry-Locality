# At a quadratic band edge, space and time scale differently

[Operational model](model_and_results.md#operational-resources) · [Converse](edge_converse.md) · [Interior crossing](low_temperature.md) · [Checks](../verification/README.md)

At a linear Fermi crossing, a cold packet that resolves the thermal window occupies order $`B`$ sites and travels at order-one speed. At a quadratic edge it needs just order $`\sqrt B`$ sites. Its speed drops in the same proportion. A contact with many sites benefits from this higher density of thermal modes. A fixed contact still has to wait for them to arrive.

## Theorem

Take the XX half-chain with fixed known $`|\nu|=2`$, dimensionless inverse temperature $`b\in[B,2B]`$, and the [same minimax squared log-temperature loss](model_and_results.md#loss-units-and-minimax-risk). There is one thermal preparation. All controls have support inside the first $`r`$ sites and the apparatus. The outgoing bath bond is unchanged. Put

```math
L=\sqrt B,\qquad
Q=1+\frac rL+\frac{\tau}{L^2}.
```

There are positive constants independent of the three budgets such that for all sufficiently large $`B`$, every integer $`r\ge1`$ and every $`\tau\ge0`$,

```math
\frac{c}{Q}\le\mathcal R_{[B,2B]}(r,\tau)
\le\frac{C}{Q}.
```

The [lower bound](edge_converse.md) covers arbitrary allowed feedback, control strength, quantum memory and retained records. A spatial mode count or a finite coherent receiver attached to one site attains the upper bound. For any sufficiently small fixed relative root mean squared error, immediate readout takes order $`\sqrt B`$ sites. At one contact the time needed is of order $`B`$ in dimensionless units, or $`\hbar/(k_{\mathrm B}T)`$ in physical units. Clipping to the known octave makes relative and log losses comparable.

Work first at $`\nu=2`$. Conjugating the finite-chain model by a spin flip at every site preserves exchange and sends $`n_j`$ to $`1-n_j`$. The field changes sign up to an additive constant, thermal states map to each other and conjugated controls have exactly their old supports. The correspondence of experiments passes to the half-chain on local observables. It requires no operation on the inaccessible tail. At the opposite edge use the corresponding hole count and an initially filled lead.

## Resolving the thermal window

On the full line let $`E(k)=2-2\cos k`$ and $`v(k)=2\sin k`$. Choose the negative carrier $`k_*`$ with $`E(k_*)=1/B`$. For large $`L`$, both $`|k_*|`$ and $`|v_*|=|v(k_*)|`$ are between positive constant multiples of $`1/L`$. Choose a large fixed $`K`$ and a packet of width $`m=\lceil KL\rceil`$,

```math
\psi(a+j)=\sqrt{\frac{2}{m+1}}\,
\sin\!\left(\frac{\pi j}{m+1}\right)e^{ik_* (a+j)},
\qquad 1\le j\le m ,
```

and set it to zero elsewhere. The zero-padded envelope has first-difference norm $`2\sin(\pi/(2(m+1)))`$. With normalized Fourier measure this gives

```math
\Vert(e^{i(k-k_*)}-1)\widehat\psi\Vert_2\le \pi/(m+1).
```

For a small absolute $`c_0>0`$, circular distance $`|k-k_*|\le c_0/L`$ implies $`E(k)\in\mathcal I_B=[1/(2B),3/(2B)]`$. Indeed $`|E(k)-E(k_*)|\le |v_*||k-k_*|+|k-k_*|^2`$. The off-band norm is consequently at most $`C/K`$, using $`|e^{i\theta}-1|\ge2|\theta|/\pi`$ for principal angles. Also

```math
\Vert(v-v_*)\widehat\psi\Vert_2\le 2\pi/(m+1).
```

Localizing **momentum** avoids a boundary error. Applying the discrete Laplacian directly to the zero-padded packet produces endpoint amplitudes of order $`m^{-3/2}`$, larger than the desired energy resolution of order $`L^{-2}`$ at fixed $`K`$.

For a packet supported on positive sites, the odd extension $`Uq=(q-\mathscr R q)/\sqrt2`$ intertwines the original half-chain and full-line Hamiltonians, where $`q`$ is zero-extended and $`\mathscr R`$ reflects about zero. Energy projections commute with reflection. The half-chain off-band norm is at most $`\sqrt2`$ times the full-line one. Pack disjoint packets within the accessible sites to obtain $`\lfloor r/m\rfloor`$ orthonormal modes for immediate measurement.

## Waiting at one contact

Attach a vacuum lead with the same field and hopping on sites $`0,-1,\ldots`$ by the exchange bond to site one. First calculate with an infinite lead. At time $`\tau`$ pack disjoint packets with centers $`x`$ between $`v_*\tau/2`$ and $`v_*\tau/4`$. If $`\tau\ge C_0 K L^2`$ with $`C_0`$ sufficiently large, they are wholly in the lead and their number is at least $`c_K\tau/L^2`$.

Let $`h`$ be the full-line one-particle Hamiltonian, $`X`$ position and $`\phi=e^{ih\tau}\psi`$ the backward packet. Differentiating in Fourier coordinates as for the [interior receiver](low_temperature.md#one-site-temporal-readout) yields

```math
\Vert(X-x+\tau v_*)\phi\Vert
\le m+2\pi\tau/(m+1).
```

The backward center is at least $`|v_*|\tau/2`$ inside the bath. With $`q`$ the restriction of $`\phi`$ to positive sites, zero-extended,

```math
\Vert\phi-q\Vert
\le C\left(\frac{K L^2}{\tau}+\frac1K\right).
```

Full-line energy concentration is unchanged by evolution. The off-band norm of $`Uq`$ is at most $`\sqrt2(C/K+\Vert\phi-q\Vert)`$. This step uses the spectral measure of the original bath in which the unknown temperature resides.

Cut the lead at least $`16e\tau`$ hopping steps beyond every measured packet. The [hopping series bound](low_temperature.md#one-site-temporal-readout) changes each backward packet by exponentially little in norm. A lead of order $`\tau`$ spins suffices. Choose $`K`$, then $`C_0`$ and the lower cutoff for $`B`$ large enough that each actual bath component has squared projection on $`\mathcal I_B`$ at least one half. The same choice works for spatial packets. These estimates apply to orthogonal **output** modes. Their backward restrictions need not be orthogonal.

## Estimation and resource accounting

Rotate the selected modes by a number-preserving unitary within the measured region and count their occupations. This is an allowed instantaneous operation on the contact or on the apparatus alone. In a left-to-right Jordan–Wigner ordering the initial covariance is the direct sum of the lead vacuum and the thermal bath covariance. The product state is gauge invariant and Gaussian, and exchange implements the one-particle evolution used above.

For each mode with bath component $`q`$, the mean is $`\langle q,f_b(h_B)q\rangle`$. Its negative log-inverse-temperature derivative has spectral weight $`bE f_b(E)(1-f_b(E))`$. This is nonnegative on the entire band and bounded below by a positive constant when $`1/2\le bE\le3`$. The retained spectral mass gives a uniform positive lower bound on the magnitude of every slope.

For $`M`$ modes the mean count has slope of magnitude at least $`c M`$. Wick's rule gives variance $`\mathrm{Tr}[C_M(I-C_M)]\le M/4`$ with $`C_M`$ the covariance on the output modes. Clip to the known range of the mean and invert it. The inverse is Lipschitz with constant at most $`1/(c M)`$ in log inverse temperature. The risk is at most $`1/(4c^2M)`$.

Choose the larger scaled budget between $`r/L`$ and $`\tau/L^2`$. Above a fixed threshold the corresponding measurement supplies at least a constant times that many modes. Below it use the log-octave midpoint, with risk at most $`(\log2)^2/4`$. This proves the uniform upper bound. It uses one initial bath and charges footprint and elapsed time. Whether the [interior counted-spin receiver](cold_counted_sensor.md) retains its uniform guarantee at the edge remains open.

[Why arbitrary controls cannot extract the signal faster](edge_converse.md)
