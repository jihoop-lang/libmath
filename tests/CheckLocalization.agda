{-# OPTIONS --safe --cubical #-}
-- Cross-check the two lifting steps for normalized chains. All choices
-- of numerators, equalizers and common denominators stay truncated.
module CheckLocalization where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.Cubical.Path using (_≡_)
open import Agda.Builtin.Sigma
open import CheckUa using (refl; Equiv; transport)
open import CheckAlgebra using (_∙_; sym; cong; Empty; nontrivial; and; andComm)
open import CheckFirstIso using (Trunc; inc; join; truncRec)
open import CheckGeometry using (_×_)
open import CheckDerived using (Fin; first; next; Pair; module Shift; module TwoPoints)
open import CheckQuotient using (Quot; [_]; relate; squash; rec; indProp)

private
  variable
    D E X Y V W : Set

-- One proof tree suffices for all faces. The property at each index
-- must persist under multiplication by any further denominator.
module Finite {D : Set} (one : D) (_·_ : D → D → D)
              (comm : (a b : D) → a · b ≡ b · a) where
  common : (n : Nat) (P : Fin n → D → Set) →
           ((i : Fin n) (a b : D) → P i b → P i (a · b)) →
           ((i : Fin n) → Trunc (Σ D (P i))) →
           Trunc (Σ D (λ d → (i : Fin n) → P i d))
  common zero P m u = inc (one , λ ())
  common (suc n) P m u =
    truncRec (λ a → truncRec (combine a) join rest) join (u first)
    where
    rest = common n (λ i → P (next i)) (λ i → m (next i)) (λ i → u (next i))

    combine : Σ D (P first) → Σ D (λ d → (i : Fin n) → P (next i) d) →
              Trunc (Σ D (λ d → (i : Fin (suc n)) → P i d))
    combine (a , p) (b , q) = inc (a · b , all)
      where
      all : (i : Fin (suc n)) → P i (a · b)
      all first = transport (λ t → P first (comm b a t)) (m first b a p)
      all (next i) = m (next i) a b (q i)

-- The two fraction tests are assumptions on individual degrees only.
-- No ring axioms other than the scalar identities below are needed.
record Level (D X Y : Set) : Set where
  field
    one : D
    mul : D → D → D
    comm : (a b : D) → mul a b ≡ mul b a
    src : D → X → X
    dst : D → Y → Y
    src-mul : (a b : D) (x : X) → src (mul a b) x ≡ src a (src b x)
    dst-mul : (a b : D) (y : Y) → dst (mul a b) y ≡ dst a (dst b y)
    zx : X
    zy : Y
    src-zero : (a : D) → src a zx ≡ zx
    dst-zero : (a : D) → dst a zy ≡ zy
    h : X → Y
    at-zero : h zx ≡ zy
    linear : (a : D) (x : X) → h (src a x) ≡ dst a (h x)
    clear : (y : Y) → Trunc (Σ D (λ a → Σ X (λ x → h x ≡ dst a y)))
    detect : (x z : X) → h x ≡ h z → Trunc (Σ D (λ a → src a x ≡ src a z))

-- A face carries denominators down and a splitting degeneracy lifts
-- only the denominator. A section on all simplices is unnecessary.
record Face (A : Level D X Y) (B : Level E V W) : Set where
  open Level
  field
    down : D → E
    up : E → D
    split : (e : E) → down (up e) ≡ e
    ds : X → V
    dt : Y → W
    natural : (x : X) → h B (ds x) ≡ dt (h A x)
    ds-scale : (a : D) (x : X) → ds (src A a x) ≡ src B (down a) (ds x)
    dt-scale : (a : D) (y : Y) → dt (dst A a y) ≡ dst B (down a) (dt y)

module Lift {D E X Y V W : Set} (A : Level D X Y) (B : Level E V W)
            {n : Nat} (F : Fin n → Face A B) where
  open Level
  open Face

  Normal : X → Set
  Normal x = (i : Fin n) → ds (F i) x ≡ zx B

  Local : Y → Set
  Local y = (i : Fin n) → dt (F i) y ≡ zy B

  stable : (x : X) (i : Fin n) (d : D) → ds (F i) x ≡ zx B → ds (F i) (src A d x) ≡ zx B
  stable x i d p = ds-scale (F i) d x ∙ cong (src B (down (F i) d)) p ∙ src-zero B _

  -- Each zero equation in the target is detected one degree lower.
  kill : (x : X) (i : Fin n) → dt (F i) (h A x) ≡ zy B →
         Trunc (Σ D (λ d → ds (F i) (src A d x) ≡ zx B))
  kill x i p = truncRec lift-one join (detect B (ds f x) (zx B) (natural f x ∙ p ∙ sym (at-zero B)))
    where
    f = F i
    lift-one : Σ E (λ e → src B e (ds f x) ≡ src B e (zx B)) →
               Trunc (Σ D (λ d → ds f (src A d x) ≡ zx B))
    lift-one (e , q) = inc (up f e , ds-scale f (up f e) x ∙
      cong (λ b → src B b (ds f x)) (split f e) ∙ q ∙ src-zero B e)

  normalize : (x : X) → Local (h A x) → Trunc (Σ D (λ d → Normal (src A d x)))
  normalize x p = Finite.common (one A) (mul A) (comm A) n
    (λ i d → ds (F i) (src A d x) ≡ zx B)
    (λ i a b q → cong (ds (F i)) (src-mul A a b x) ∙ stable (src A b x) i a q)
    (λ i → kill x i (p i))

  -- All faces give cycles. All but the last give Moore chains.
  Cleared : Y → Set
  Cleared y = Σ D (λ d → Σ X (λ x → Normal x × (h A x ≡ dst A d y)))

  clear-normal : (y : Y) → Local y → Trunc (Cleared y)
  clear-normal y p = truncRec step join (clear A y)
    where
    step : Σ D (λ a → Σ X (λ x → h A x ≡ dst A a y)) → Trunc (Cleared y)
    step (a , x , q) = truncRec finish join (normalize x ok)
      where
      ok : Local (h A x)
      ok i = cong (dt (F i)) q ∙ dt-scale (F i) a y ∙
        cong (dst B (down (F i) a)) (p i) ∙ dst-zero B _

      finish : Σ D (λ d → Normal (src A d x)) → Trunc (Cleared y)
      finish (d , w) = inc (mul A d a , src A d x , w ,
        linear A d x ∙ cong (dst A d) q ∙ sym (dst-mul A d a y))

  -- The last equation is different. Its right-hand side need not
  -- vanish. Clear the residual equality using the last splitting.
  module Boundary (last : Face A B) where
    Bounds : V → Set
    Bounds v = Σ E (λ e → Σ X (λ x → Normal x × (ds last x ≡ src B e v)))

    reflect-boundary : (v : V) (y : Y) → Local y → dt last y ≡ h B v → Trunc (Bounds v)
    reflect-boundary v y p q = truncRec step join (clear-normal y p)
      where
      step : Cleared y → Trunc (Bounds v)
      step (a , x , w , r) = truncRec finish join (detect B (ds last x) (src B b v) eq)
        where
        b = down last a

        eq : h B (ds last x) ≡ h B (src B b v)
        eq = natural last x ∙ cong (dt last) r ∙ dt-scale last a y ∙
          cong (dst B b) q ∙ sym (linear B b v)

        finish : Σ E (λ e → src B e (ds last x) ≡ src B e (src B b v)) → Trunc (Bounds v)
        finish (e , t) = inc (mul B e b , src A (up last e) x ,
          (λ i → stable x i (up last e) (w i)) ,
          ds-scale last (up last e) x ∙ cong (λ d → src B d (ds last x)) (split last e) ∙
          t ∙ sym (src-mul B e b v))

-- Invert e = (1,0) in the product ring. The denominators are 1
-- and e, encoded by true and false. Localizing a product of identical
-- pointed modules simply projects to the first coordinate.
module Project (M : Set) (z : M) where
  act : Bool → Pair M → Pair M
  act true x = x
  act false x = fst x , z

  mult : (a b : Bool) (x : Pair M) → act (and a b) x ≡ act a (act b x)
  mult true _ _ = refl
  mult false true _ = refl
  mult false false _ = refl

  proj : Level Bool (Pair M) M
  Level.one proj = true
  Level.mul proj = and
  Level.comm proj = andComm
  Level.src proj = act
  Level.dst proj a y = y
  Level.src-mul proj = mult
  Level.dst-mul proj _ _ _ = refl
  Level.zx proj = z , z
  Level.zy proj = z
  Level.src-zero proj false = refl
  Level.src-zero proj true = refl
  Level.dst-zero proj _ = refl
  Level.h proj = fst
  Level.at-zero proj = refl
  Level.linear proj true _ = refl
  Level.linear proj false _ = refl
  Level.clear proj y = inc (true , (y , z) , refl)
  Level.detect proj x y p = inc (false , (λ i → p i , z))

projection-face : {M N : Set} (z : M) (w : N) (d : M → N) → d z ≡ w →
                  Face (Project.proj M z) (Project.proj N w)
Face.down (projection-face z w d p) a = a
Face.up (projection-face z w d p) a = a
Face.split (projection-face z w d p) a = refl
Face.ds (projection-face z w d p) x = d (fst x) , d (snd x)
Face.dt (projection-face z w d p) = d
Face.natural (projection-face z w d p) _ = refl
Face.ds-scale (projection-face z w d p) true x = refl
Face.ds-scale (projection-face z w d p) false x i = d (fst x) , p i
Face.dt-scale (projection-face z w d p) _ _ = refl

-- Use the actual normalized triangles and last face of the shifted
-- module, with the same last-vertex coordinates as CheckDerived.
module ShiftedProduct where
  open Shift Bool false renaming (V to Coordinates)
  z : Coordinates 2
  z _ = false

  A = Project.proj (Coordinates 2) z
  B = Project.proj Bool false

  early : Fin 2 → Face A B
  early first = projection-face z false (λ x → read (d₀ 1 x)) refl
  early (next first) = projection-face z false (λ x → read (d₁ 0 x)) refl
  early (next (next ()))

  last : Face A B
  last = projection-face z false TwoPoints.boundary refl

  open Lift A B early
  open Boundary last

  test : (v : Pair Bool) (t : Coordinates 2) → Local t → TwoPoints.boundary t ≡ fst v → Trunc (Bounds v)
  test = reflect-boundary

  -- The nonzero second component dies after localization. A preimage
  -- of the zero triangle must therefore use a genuine denominator.
  v : Pair Bool
  v = false , true

  lifted : Trunc (Bounds v)
  lifted = test v z empty-faces refl
    where
    empty-faces : Local z
    empty-faces first = refl
    empty-faces (next first) = refl
    empty-faces (next (next ()))

  need-denominator : (w : Bounds v) → fst w ≡ false
  need-denominator (false , x , p , q) = refl
  need-denominator (true , x , p , q) = CheckAlgebra.absurd (nontrivial
    (sym (cong snd q) ∙ cong TwoPoints.boundary (vanish 0 (snd x) face-zero face-one)))
    where
    face-zero : d₀ 1 (snd x) ≡ (λ _ → false)
    face-zero i first = snd (p first i)
    face-one : d₁ 0 (snd x) ≡ (λ _ → false)
    face-one i first = snd (p (next first) i)

  -- Read the two normalized degree-one classes independently.
  open TwoPoints using (H; get)
  Related : Pair Bool → Pair Bool → Set
  Related x y = TwoPoints.Related (fst x) (fst y) × TwoPoints.Related (snd x) (snd y)

  ProductH = Quot Related

  toPair : ProductH → Pair H
  toPair = rec (λ x y p q i j →
    squash _ _ (λ t → fst (p t)) (λ t → fst (q t)) i j ,
    squash _ _ (λ t → snd (p t)) (λ t → snd (q t)) i j)
    (λ x → [ fst x ] , [ snd x ])
    (λ x y r i → relate (fst x) (fst y) (fst r) i , relate (snd x) (snd y) (snd r) i)

  fromPair : Pair H → ProductH
  fromPair x = [ (get (fst x) , get (snd x)) ]

  product-homology : Equiv ProductH (Pair H)
  product-homology = toPair , ((fromPair , indProp (λ x → fromPair (toPair x) ≡ x)
    (λ x → squash _ _) (λ x → refl)) ,
    (fromPair , λ x i → TwoPoints.round-trip (fst x) i , TwoPoints.round-trip (snd x) i))

  -- Inverting e identifies pairs precisely when a common denominator does.
  module M = Project H [ false ]

  Same : Pair H → Pair H → Set
  Same x y = Trunc (Σ Bool (λ a → M.act a x ≡ M.act a y))

  Localized = Quot Same

  equal : (x y : Pair H) → Same x y → fst x ≡ fst y
  equal x y = truncRec step (squash _ _)
    where
    step : Σ Bool (λ a → M.act a x ≡ M.act a y) → fst x ≡ fst y
    step (true , p) = cong fst p
    step (false , p) = cong fst p

  project : Localized → H
  project = rec squash fst equal

  embed : H → Localized
  embed x = [ (x , [ false ]) ]

  inverse : (x : Localized) → embed (project x) ≡ x
  inverse = indProp (λ x → embed (project x) ≡ x) (λ x → squash _ _)
    λ x → relate _ _ (Level.detect M.proj _ _ refl)

  compare : Equiv Localized H
  compare = project , ((embed , inverse) , (embed , λ _ → refl))

  value : Bool → Bool → Localized
  value a b = [ ([ a ] , [ b ]) ]

  survives : value true false ≡ value false false → Empty
  survives p = nontrivial (cong (λ x → get (project x)) p)

  killed : value false true ≡ value false false
  killed = relate _ _ (inc (false , refl))

  induced : ProductH → H
  induced = rec squash (λ x → [ fst x ]) (λ x y r → relate (fst x) (fst y) (fst r))

  comparison-on-classes : (x : ProductH) → project [ toPair x ] ≡ induced x
  comparison-on-classes = indProp (λ x → project [ toPair x ] ≡ induced x)
    (λ x → squash _ _) (λ x → refl)
