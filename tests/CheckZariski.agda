{-# OPTIONS --safe --cubical #-}
-- A point-free check using finite derivation trees. The Jihoop library
-- instead describes the radical by existence of a power in an ideal.
module CheckZariski where

open import Agda.Builtin.Cubical.Path using (_≡_)
open import Agda.Builtin.Sigma
open import Agda.Builtin.Bool
open import CheckFamilies using (boolSet)
open import CheckUa using (refl; IsProp; transport)
open import CheckAlgebra using (_∙_; sym; cong; Empty; absurd; nontrivial; andComm; andAssoc; distL)
open import CheckGeometry using (_×_; pairProp; Alt; left; right)
open import CheckFirstIso using (Trunc; inc; join; truncRec)
import CheckGeometry as Two

private
  variable
    J : Set

-- Keep only the commutative ring laws actually used below.
module Frame {A : Set} (_+_ _·_ : A → A → A) (O I : A)
             (comm : (x y : A) → x · y ≡ y · x)
             (assoc : (x y z : A) → (x · y) · z ≡ x · (y · z))
             (dist : (x y z : A) → x · (y + z) ≡ (x · y) + (x · z))
             (null : (x : A) → x · O ≡ O)
             (unit : (x : A) → x · I ≡ x) where

  private
    variable
      x y f g : A
      P Q : A → Set

  subst : (P : A → Set) → x ≡ y → P x → P y
  subst P p = transport (λ i → P (p i))

  data Tree (P : A → Set) : A → Set where
    leaf : {a : A} → P a → Tree P a
    zero : Tree P O
    plus : {a b : A} → Tree P a → Tree P b → Tree P (a + b)
    times : (a : A) → {b : A} → Tree P b → Tree P (a · b)
    root : {a : A} → Tree P (a · a) → Tree P a

  record Open : Set₁ where
    field
      mem : A → Set
      prop : (x : A) → IsProp (mem x)
      origin : mem O
      add : {x y : A} → mem x → mem y → mem (x + y)
      scale : (x : A) → {y : A} → mem y → mem (x · y)
      radical : {x : A} → mem (x · x) → mem x

  open Open

  infix 4 _≤_
  _≤_ : Open → Open → Set
  U ≤ V = (x : A) → mem U x → mem V x

  close : (A → Set) → Open
  mem (close P) a = Trunc (Tree P a)
  prop (close P) a = join
  origin (close P) = inc zero
  add (close P) p q = truncRec (λ a → truncRec (λ b → inc (plus a b)) join q) join p
  scale (close P) a = truncRec (λ u → inc (times a u)) join
  radical (close P) = truncRec (λ u → inc (root u)) join

  fold : (U : Open) → ((a : A) → P a → mem U a) → Tree P x → mem U x
  fold U h (leaf p) = h _ p
  fold U h zero = origin U
  fold U h (plus a b) = add U (fold U h a) (fold U h b)
  fold U h (times x a) = scale U x (fold U h a)
  fold U h (root a) = radical U (fold U h a)

  least : (U : Open) → ((a : A) → P a → mem U a) → close P ≤ U
  least U h x = truncRec (fold U h) (prop U x)

  D : A → Open
  D f = close (λ a → f ≡ a)

  generator : (f : A) → mem (D f) f
  generator f = inc (leaf refl)

  principal : (f : A) (U : Open) → mem U f → D f ≤ U
  principal f U p = least U (λ a q → subst (mem U) q p)

  bottom : (U : Open) → D O ≤ U
  bottom U = principal O U (origin U)

  top : (U : Open) → U ≤ D I
  top U x p = subst (mem (D I)) (unit x) (scale (D I) x (generator I))

  infixr 6 _∩_
  _∩_ : Open → Open → Open
  mem (U ∩ V) x = mem U x × mem V x
  prop (U ∩ V) x = pairProp (prop U x) (prop V x)
  origin (U ∩ V) = origin U , origin V
  add (U ∩ V) p q = add U (fst p) (fst q) , add V (snd p) (snd q)
  scale (U ∩ V) x p = scale U x (fst p) , scale V x (snd p)
  radical (U ∩ V) p = radical U (fst p) , radical V (snd p)

  ⋁ : (J → Open) → Open
  ⋁ {J} V = close (λ x → Σ J (λ j → mem (V j) x))

  into : (V : J → Open) (j : J) → V j ≤ ⋁ V
  into V j x p = inc (leaf (j , p))

  upper : (V : J → Open) (U : Open) → ((j : J) → V j ≤ U) → ⋁ V ≤ U
  upper V U h = least U (λ x pair → h (fst pair) x (snd pair))

  -- The right adjoint to multiplication by c preserves radicality.
  -- In the square step, multiply once more by c before taking a root.
  swap : (c a b : A) → c · (a · b) ≡ a · (c · b)
  swap c a b = sym (assoc c a b) ∙ cong (λ t → t · b) (comm c a) ∙ assoc a c b

  double : (c x : A) → c · (c · (x · x)) ≡ (c · x) · (c · x)
  double c x = cong (λ t → c · t) (swap c x x) ∙ sym (assoc c x (c · x))

  colon : Open → A → Open
  mem (colon U c) x = mem U (c · x)
  prop (colon U c) x = prop U (c · x)
  origin (colon U c) = subst (mem U) (sym (null c)) (origin U)
  add (colon U c) {x} {y} p q = subst (mem U) (sym (dist c x y)) (add U p q)
  scale (colon U c) a {b} p = subst (mem U) (sym (swap c a b)) (scale U a p)
  radical (colon U c) {x} p = radical U (subst (mem U) (double c x) (scale U c p))

  multiply : (U : Open) → mem U x → (y : A) → mem U (x · y)
  multiply {x} U p y = subst (mem U) (comm y x) (scale U y p)

  product : (f g : A) → D (f · g) ≤ D f ∩ D g
  product f g = principal _ (D f ∩ D g)
    (multiply (D f) (generator f) g , scale (D g) f (generator g))

  intersect : (f g : A) → D f ∩ D g ≤ D (f · g)
  intersect f g x (a , b) = radical U (principal f (colon U x) q x a)
    where
    U = D (f · g)
    p : mem U (f · x)
    p = principal g (colon U f) (generator (f · g)) x b
    q : mem U (x · f)
    q = subst (mem U) (comm f x) p

  distribute : (U : Open) (V : J → Open) → U ∩ ⋁ V ≤ ⋁ (λ j → U ∩ V j)
  distribute U V x (p , q) = radical W (upper V (colon W x) h x q)
    where
    W = ⋁ (λ j → U ∩ V j)
    h : ∀ j → V j ≤ colon W x
    h j a u = inc (leaf (j , multiply U p a , scale (V j) x u))

  collect : (U : Open) (V : J → Open) → ⋁ (λ j → U ∩ V j) ≤ U ∩ ⋁ V
  collect U V = upper (λ j → U ∩ V j) (U ∩ ⋁ V) λ j x v → fst v , into V j x (snd v)

  -- A code for a finite subfamily. Neither repetition nor the empty
  -- family requires decidable equality on the index set.
  data Pick (J : Set) : Set where
    none : Pick J
    single : J → Pick J
    union : Pick J → Pick J → Pick J

  select : (J → Open) → Pick J → A → Set
  select V none x = Empty
  select V (single j) x = mem (V j) x
  select V (union s t) x = Alt (select V s x) (select V t x)

  subfamily : (V : J → Open) (s : Pick J) → close (select V s) ≤ ⋁ V
  subfamily V none = least (⋁ V) (λ a → absurd)
  subfamily V (single j) = least (⋁ V) (into V j)
  subfamily V (union s t) = least (⋁ V) λ a →
    λ { (left u) → subfamily V s a (inc (leaf u))
      ; (right v) → subfamily V t a (inc (leaf v)) }

  mapTree : ((a : A) → P a → Q a) → Tree P x → Tree Q x
  mapTree h (leaf p) = leaf (h _ p)
  mapTree h zero = zero
  mapTree h (plus a b) = plus (mapTree h a) (mapTree h b)
  mapTree h (times a b) = times a (mapTree h b)
  mapTree h (root p) = root (mapTree h p)

  support : (V : J → Open) → Tree (λ a → Σ J (λ j → mem (V j) a)) x →
            Σ (Pick J) (λ s → Tree (select V s) x)
  support V (leaf (j , p)) = single j , leaf p
  support V zero = none , zero
  support V (plus a b) with support V a | support V b
  ... | s , u | t , v = union s t ,
    plus (mapTree (λ _ → left) u) (mapTree (λ _ → right) v)
  support V (times a b) with support V b
  ... | s , u = s , times a u
  support V (root p) with support V p
  ... | s , u = s , root u

  compact : (f : A) (V : J → Open) → D f ≤ ⋁ V →
            Trunc (Σ (Pick J) (λ s → D f ≤ close (select V s)))
  compact {J} f V u = truncRec (λ p → inc (witness (support V p))) join (u f (generator f))
    where
    witness : Σ (Pick J) (λ s → Tree (select V s) f) →
              Σ (Pick J) (λ s → D f ≤ close (select V s))
    witness (s , t) = s , principal f (close (select V s)) (inc t)

-- Specialize to the disjoint cover of the Boolean function ring.
-- No classification of its points is used.
module Example where
  open Two using (R; _+_; _·_; O; I; mask; partition; disjoint)
  open Frame _+_ _·_ O I
    (λ x y i b → andComm (x b) (y b) i)
    (λ x y z i b → andAssoc (x b) (y b) (z b) i)
    (λ x y z i b → distL (x b) (y b) (z b) i)
    (λ x i b → andComm (x b) false i)
    (λ x i b → andComm (x b) true i)
  open Open

  V : Bool → Open
  V b = D (mask b)

  cover : D I ≤ ⋁ V
  cover = principal I (⋁ V) (subst (mem (⋁ V)) partition
    (add (⋁ V) (into V false _ (generator _)) (into V true _ (generator _))))

  noOverlap : V false ∩ V true ≤ D O
  noOverlap x p = principal _ (D O) (inc (leaf (sym disjoint))) x
    (intersect (mask false) (mask true) x p)

  -- At a fixed coordinate, functions vanishing there form a radical ideal.
  vanish : Bool → Open
  mem (vanish b) f = f b ≡ false
  prop (vanish b) f = boolSet (f b) false
  origin (vanish b) = refl
  add (vanish b) p q i = CheckAlgebra.xor (p i) (q i)
  scale (vanish b) x p = cong (CheckAlgebra.and (x b)) p ∙ andComm (x b) false
  radical (vanish b) {x} p with x b
  ... | false = refl
  ... | true = p

  proper : (b : Bool) → (D I ≤ V b) → Empty
  proper false h = nontrivial (principal (mask false) (vanish true) refl I (h I (generator I)))
  proper true h = nontrivial (principal (mask true) (vanish false) refl I (h I (generator I)))

  finite : Trunc (Σ (Pick Bool) (λ s → D I ≤ close (select V s)))
  finite = compact I V cover
