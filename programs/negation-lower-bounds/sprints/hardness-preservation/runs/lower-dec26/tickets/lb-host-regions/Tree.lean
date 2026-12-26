import Std

namespace Region
inductive Tree where
  | tip (p q : Nat)
  | fork (a b : Tree)
open Tree

def piv : Tree → Nat
  | tip p _ => p
  | fork a b => piv a + piv b
def cost : Tree → Nat
  | tip _ q => q
  | fork a b => cost a + cost b

inductive Below (u : Tree) : Tree → Prop where
  | here : Below u u
  | left {x y : Tree} : Below u x → Below u (fork x y)
  | right {x y : Tree} : Below u y → Below u (fork x y)

theorem Below.trans {u v w : Tree} (a : Below u v) (b : Below v w) : Below u w := by
  induction b with
  | here => exact a
  | left _ ih => exact .left ih
  | right _ ih => exact .right ih

def narrow (x : Tree) (d : Nat) : Prop :=
  ∀ p q, Below (tip p q) x → p < d

def expensive (x : Tree) (d : Nat) : Prop :=
  (∀ u, Below u x → d ≤ piv u → piv u < 2*d → 128*d ≤ cost u) ∧
  (∀ u v, Below u x → Below v u → piv v + d ≤ piv u →
    piv u < piv v + 2*d → cost v + 128*d ≤ cost u)

theorem restrict {x y : Tree} {d : Nat} (sub : Below x y)
    (light : narrow y d) (price : expensive y d) :
    narrow x d ∧ expensive x d :=
  ⟨fun p q h => light p q (h.trans sub),
   fun u h => price.1 u (h.trans sub),
   fun u v h => price.2 u v (h.trans sub)⟩

def paid (x : Tree) (d : Nat) : Prop :=
  ∃ v, Below v x ∧ piv v ≤ piv x ∧ piv x < piv v + d ∧
       32*(piv v + 2*d) ≤ cost v ∧ cost v ≤ cost x

theorem selfPaid {x : Tree} {d : Nat} (pos : 0 < d)
    (enough : 32*(piv x + 2*d) ≤ cost x) : paid x d :=
  ⟨x,.here,Nat.le_refl _,by omega,enough,Nat.le_refl _⟩

theorem unary {x y : Tree} {d : Nat} (pos : 0 < d)
    (sub : Below y x) (rise : piv y ≤ piv x) (diff : piv x < piv y + d)
    (larger : cost y ≤ cost x) (price : expensive x d) (prev : paid y d) :
    paid x d := by
  obtain ⟨v,hv,p,q,a,b⟩ := prev
  by_cases lt : piv x < piv v + d
  · exact ⟨v,hv.trans sub,by omega,lt,a,by omega⟩
  · have step := price.2 x v .here (hv.trans sub) (by omega) (by omega)
    apply selfPaid pos
    omega

theorem accumulate {x : Tree} {d : Nat} (pos : 0 < d)
    (light : narrow x d) (price : expensive x d) (heavy : d ≤ piv x) :
    paid x d := by
  induction x with
  | tip p q =>
    exact False.elim (Nat.not_lt_of_ge heavy (light p q .here))
  | fork a b ia ib =>
    obtain ⟨la,pa⟩ := restrict (x := a) (.left .here) light price
    obtain ⟨lb,pb⟩ := restrict (x := b) (.right .here) light price
    have pp : piv (fork a b) = piv a + piv b := rfl
    have qq : cost (fork a b) = cost a + cost b := rfl
    by_cases ha : d ≤ piv a
    · by_cases hb : d ≤ piv b
      · obtain ⟨_,_,_,_,_,_⟩ := ia la pa ha
        obtain ⟨_,_,_,_,_,_⟩ := ib lb pb hb
        apply selfPaid pos
        omega
      · exact unary pos (.left .here) (by omega) (by omega) (by omega) price (ia la pa ha)
    · by_cases hb : d ≤ piv b
      · exact unary pos (.right .here) (by omega) (by omega) (by omega) price (ib lb pb hb)
      · have step := price.1 (fork a b) .here heavy (by omega)
        apply selfPaid pos
        omega

theorem cut {x : Tree} {d : Nat} (pos : 0 < d)
    (light : narrow x d) (heavy : d ≤ piv x) (ratio : cost x < 32*piv x) :
    (∃ u, Below u x ∧ d ≤ piv u ∧ piv u < 2*d ∧ cost u < 128*d) ∨
    (∃ u v, Below u x ∧ Below v u ∧ piv v + d ≤ piv u ∧
      piv u < piv v + 2*d ∧ cost u < cost v + 128*d) := by
  apply Classical.byContradiction
  intro no
  have price : expensive x d := by
    constructor
    · intro u h lo hi
      exact Nat.le_of_not_lt fun lt => no (.inl ⟨u,h,lo,hi,lt⟩)
    · intro u v h g lo hi
      exact Nat.le_of_not_lt fun lt => no (.inr ⟨u,v,h,g,lo,hi,lt⟩)
  obtain ⟨_,_,_,_,_,_⟩ := accumulate pos light price heavy
  omega

#print axioms unary
#print axioms accumulate
#print axioms cut
end Region
