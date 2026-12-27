# An ordered coupling for the three-state walk of Lyons and White

**Zhouding Liu · 27 December 2026 · AI-assisted preprint · No independent peer review**

[Manuscript](Clocks.pdf) · [LaTeX](Clocks.tex) · [Result metadata](result.json) · [Finite checks](check.py)

## Original question and numbering

Russell Lyons and Graham White, *Monotonicity for continuous-time random walks*, [Annals of Probability 51 (2023), 1112–1138](https://doi.org/10.1214/22-AOP1615).

- **Question 2.40** in the [published text, page 1128](https://rdlyons.pages.iu.edu/pdf/major-pub.pdf).
- **Question 2.41** in the [arXiv text, page 18](https://arxiv.org/pdf/2109.10386).

The question is about the absorbing three-state chain. The nearby questions on transient Cayley graphs, concavity of Coxeter speed and comparison of random environments have different statements.

## Proposed answer

**Yes.** Start at zero, use the same rate for each arrow $0\to1$, $1\to0$, $1\to2$, and absorb at two. A single coupling works for all positive clock speeds. For every slower and faster pair, the slower state stays below or equal to the faster state at every time.

For unequal base rates $a,b,c$ in the arrow order above, the proof works for $a,c>0$, $b\ge0$, $a\le b+c$, $b\le c$. It also gives a necessary restriction on high return probabilities. The manuscript leaves a gap between those parameter ranges.

The faster walk proposes excursions. A rejection test uses both the duration and the exit direction. A renewal identity gives the slower departure law, and a tail comparison pairs the remaining durations. The construction uses future information about a proposed excursion. Both marginal path laws are verified.

## Checks

Run **pdflatex Clocks.tex** twice. Run **python3 check.py** with Python 3.10 or later to check the acceptance, tail and renewal identities at a grid of parameters. The proof in the paper treats the continuum.

Search terms include Lyons White, 22-AOP1615, 2109.10386, coupling of the more active walk, continuous-time random walks, joint clock coupling, ordered sample paths, three states, absorbing Markov chain and stochastic domination. MSC 2020 codes are 60J27, 60E15, 60G55 and 60K05.
