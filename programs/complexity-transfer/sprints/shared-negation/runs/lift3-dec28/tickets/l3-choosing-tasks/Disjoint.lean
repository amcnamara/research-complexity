import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.Basic

namespace Disjoint
open Finset

/-- A colour with a varying response supplies a nonempty sensitive block
    contained in that colour. -/
theorem inside {ι C : Type} (f : ι → C)
    (h : (ι → Bool) → ℕ) (x y : ι → Bool) (a : C)
    (same : ∀ i, f i ≠ a → x i = y i) (diff : h x ≠ h y) :
    (∃ i, x i ≠ y i) ∧ ∀ i, x i ≠ y i → f i = a := by
  constructor
  · by_contra hn
    exact diff (congrArg h (funext fun i => by
      by_contra hd
      exact hn ⟨i,hd⟩))
  · intro i hi
    by_contra e
    exact hi (same i e)

/-- Different colours witness variations on disjoint coordinate sets. -/
theorem apart {ι C : Type} (f : ι → C) (a b : C) (ab : a ≠ b)
    (x y z : ι → Bool) (ha : ∀ i, x i ≠ y i → f i = a)
    (hb : ∀ i, x i ≠ z i → f i = b) :
    Disjoint {i | x i ≠ y i} {i | x i ≠ z i} :=
  Set.disjoint_left.mpr fun i hi hj => ab ((ha i hi).symm.trans (hb i hj))

theorem many {C : Type} [DecidableEq C] (all bad : Finset C) (b : ℕ)
    (sub : bad ⊆ all) (small : bad.card ≤ b)
    (size : all.card = 2*(b+1)) :
    (all \ bad).card ≥ b+1 := by
  rw [card_sdiff sub]
  omega

#print axioms inside
#print axioms apart
#print axioms many
end Disjoint
