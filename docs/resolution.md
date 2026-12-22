# Simplicial polynomial algebras

For an $R$-algebra $A$, write $P(A)=R[U(A)]$, with one variable
$[x]$ for every element of the underlying set. The standard polynomial
resolution uses $P^{n+1}(A)$ in degree $n$. A simplicial input $A_\bullet$
gives the diagonal $P^{n+1}(A_n)$. No enumeration or decidable equality
on the variables is required.

[freeSimplicialRing](../resolution/diagonal.jhp) constructs the simplicial
ring for ordinary $A$. For a simplicial input, use `asSimplicialAlgebra`
from [diagram.jhp](../resolution/diagram.jhp) with a map from the constant
ring $R$, then `freeDiagonal`. The result retains the base map. Use
`forgetAlgebra` to obtain the [underlying simplicial ring](derived.md).

## How the operators work

The [tower](../resolution/tower.jhp) lists the $n+2$ stages from
$P^{n+1}(A)$ down to $A$. Moving up one step sends $x$ to $[x]$.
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
