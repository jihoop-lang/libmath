# Simplicial polynomial algebras

For an $R$-algebra $A$, give each element $x$ of the underlying set
a variable $[x]$ and write $P(A)=R[U(A)]$. In degree $n$ the standard
polynomial resolution uses $P^{n+1}(A)$. A simplicial input $A_\bullet$
gives the diagonal $P^{n+1}(A_n)$. No enumeration or decidable equality
on the variables is required.

[freeSimplicialRing](../resolution/diagonal.jhp) constructs the simplicial
ring for ordinary $A$. For a simplicial input, use `asSimplicialAlgebra`
from [diagram.jhp](../resolution/diagram.jhp) with a map from the constant
ring $R$, then `freeDiagonal`. The result retains the base map. Use
`forgetAlgebra` to obtain the [underlying simplicial ring](derived.md).

## How the operators work

The [tower](../resolution/tower.jhp) runs from $P^{n+1}(A)$
down to $A$ in $n+2$ stages. Moving up one step sends $x$ to $[x]$.
This is a function of sets. The free algebra property extends any
assignment to the variables uniquely to an algebra homomorphism.

A [simplex operator](../derived/simplex.jhp) acts by a monotone map
of cuts preserving both endpoints. The [identification with levels](../resolution/levels.jhp)
keeps track of these endpoints. Given $A\to B$, start there and
[lift](../resolution/lift.jhp) one level at a time. If two successive
cuts have the same image, evaluate the new variable. If the images
are two steps apart, wrap the value in two successive variables.

[towerUnique](../resolution/unique.jhp) compares the lifts on the base
and then on generators. This proves the [identity and composition laws](../resolution/action.jhp)
for all operators, including simultaneous changes of algebra. A map of
simplicial $R$-algebras induces [resolveMap](../resolution/functor.jhp).
The degreewise identities and composition laws are `polynomialMapId`
and `polynomialMapCompose`.

Run `jbuild test imports/freediagonal` to check the [first two stages and
functoriality](../tests/freediagonal.jhp).

The [formulas on generators](../resolution/brackets.jhp) include
$d_0[x]=x$ and $d_{i+1}[x]=[d_i x]$, using evaluation at the bottom.
These formulas give the boundaries of the [cotangent complex](cotangent.md).
When evaluation has an [algebra section](../resolution/section.jhp),
the extra last degeneracy also acts on the modules of differentials.
This fills cycles in every positive simplicial degree on the
[derived Hodge pages](hodge.md).

## Why the augmentation is a weak equivalence

[Evaluation](../resolution/augmentation.jhp) collapses all the layers of
polynomials. Its section sends an element to the corresponding nested
variable. On the underlying simplicial sets, the composite in the other
order is homotopic to the identity. At cut $i$, the [contraction](../resolution/contraction.jhp)
uses the map of levels $j\mapsto\max(i,j)$, then puts the missing
brackets back. Monotone maps preserve binary maxima, so this works
simultaneously for every simplex operator.

The section need not preserve zero. For a map $s$ of simplicial sets,
[pointFunction](../derived/based.jhp) sends $x$ to $s(x)-s(0)$.
To see why a pointed function $f$ [respects classes](../derived/basedpi.jhp),
suppose a normalized chain $z$ satisfies $d_{n+1}z=y-x$. Put $t=s_n x$,
using the last degeneracy. The early faces of $f(t+z)-f(t)$ vanish
and the final face is $f(y)-f(x)$. This also works in degree zero.
The [prism argument](../derived/homotopypi.jhp) subtracts the value
at zero and then the initial map. The alternating sum of the resulting
prism terms gives an explicit bounding chain.

[weakRetraction](../derived/retraction.jhp) assembles the two inverse
laws on homotopy classes. Apply [diagonalWeak](../resolution/weak.jhp)
to a simplicial algebra or `weakOverConstants` to a simplicial ring over
a constant base. For ordinary algebras use `freeAugmentationWeak`.
By naturality and two out of three, [resolveWeak](../resolution/invariance.jhp)
shows that `resolveMap` preserves and reflects weak equivalences.
Run `jbuild test imports/freeweak` for [both forms of input](../tests/freeweak.jhp).

## Strict pushouts

[tensorDiagram](../tensor/diagram.jhp) assembles a choice of ring
pushout in each degree of a simplicial span $A\leftarrow R\to B$. The base may vary
with the degree. [diagramPushout](../tensor/universal.jhp) proves its
universal property for strict simplicial maps. [tensorHom](../tensor/change.jhp)
acts on maps of spans. These results concern strict pushouts. Invariance
of a derived tensor product under weak equivalences is a separate question.
