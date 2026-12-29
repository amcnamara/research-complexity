import Mathlib.Algebra.Group.Pi.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Group.Basic

/- At a changing edge, restrict the displacement to center columns at
   its private rows, ordered from the end that has a single center neighbor.
   These rows are first differences of a sequence of scaled unit vectors. -/

namespace Layers

variable {k : ℕ} {H A : Type} [AddLeftCancelSemigroup H] [AddCommGroup A]

/-- The center at each position records the pool and the shifted edge. -/
def center (e : H) (p : Equiv.Perm (Fin k)) (b : Fin k → H) (i : Fin k) :=
  (p i, e + b (p i))

noncomputable def signal (e : H) (a : A) (p : Equiv.Perm (Fin k))
    (b : Fin k → H) (n : ℕ) (c : Fin k × H) : A := by
  classical
  exact if h : n < k then if c = center e p b ⟨n, h⟩ then a else 0 else 0

def jump {B : Type} [Sub B] (f : ℕ → B) : ℕ → B
  | 0 => f 0
  | n+1 => f (n+1) - f n

theorem telescope {B : Type} [AddCommGroup B] {f g : ℕ → B}
    (agree : ∀ i < k, jump f i = jump g i) (n : ℕ) (hn : n < k) :
    f n = g n := by
  induction n with
  | zero => exact agree 0 hn
  | succ n ih =>
    have h := agree (n+1) hn
    simp only [jump, ih (Nat.lt_of_succ_lt hn)] at h
    exact sub_left_inj.mp h

/-- A second placement explaining the same changing private rows must
    use the very same permutation and all the same cyclic shifts. -/
theorem identify (e : H) (a a' : A) (ha : a ≠ 0)
    (p q : Equiv.Perm (Fin k)) (b b' : Fin k → H)
    (agree : ∀ i < k, jump (signal e a p b) i = jump (signal e a' q b') i) :
    p = q ∧ b = b' := by
  classical
  have same (i : Fin k) : center e p b i = center e q b' i := by
    by_contra bad
    have h := congrFun (telescope agree i.val i.isLt) (center e p b i)
    simp [signal, i.isLt, bad, ha] at h
  have eq : p = q := Equiv.ext fun i => congrArg Prod.fst (same i)
  subst q
  refine ⟨rfl, ?_⟩
  funext j
  obtain ⟨i, rfl⟩ := p.surjective j
  exact add_left_cancel (congrArg Prod.snd (same i))

/-- A list smaller than a family of placements omits one placement
    whenever no entry can be visible on two distinct placements. -/
theorem avoid {I J : Type} [Fintype I] [Fintype J] (hits : I → J → Prop)
    (unique : ∀ i i' j, hits i j → hits i' j → i = i')
    (small : Fintype.card J < Fintype.card I) : ∃ i, ∀ j, ¬ hits i j := by
  classical
  by_contra! bad
  choose f h using bad
  have inj : Function.Injective f := by
    intro i i' eq
    exact unique i i' (f i) (h i) (eq.symm ▸ h i')
  exact (Nat.not_le.mpr small) (Fintype.card_le_of_injective f inj)

#print axioms telescope
#print axioms identify
#print axioms avoid

end Layers
