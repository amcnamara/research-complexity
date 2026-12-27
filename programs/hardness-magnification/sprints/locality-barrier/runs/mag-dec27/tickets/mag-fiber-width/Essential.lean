import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

open Finset

namespace FiberEssential

/-- If every good input for a dropped flag shares its visible output
with a collision, all these inputs must be rejected. The good sets
are disjoint in (27). The construction of the witnesses is separate. -/
theorem missing {ι X Y : Type*} [DecidableEq X]
    (dropped : Finset ι) (good : ι → Finset X) (distinct : Finset X)
    (view : X → Y) (accept : Y → Bool) (q : ℕ)
    (sound : ∀ x, x ∉ distinct → accept (view x) = false)
    (live : ∀ i ∈ dropped, good i ⊆ distinct)
    (witness : ∀ i ∈ dropped, ∀ x ∈ good i,
      ∃ y, y ∉ distinct ∧ view x = view y)
    (sep : Set.PairwiseDisjoint (↑dropped : Set ι) good)
    (size : ∀ i ∈ dropped, distinct.card ≤ q * (good i).card) :
    dropped.card * distinct.card ≤
      q * (distinct.filter (fun x => accept (view x) = false)).card := by
  have cover : dropped.biUnion good ⊆
      distinct.filter (fun x => accept (view x) = false) := by
    intro x hx
    obtain ⟨i, hi, hxi⟩ := mem_biUnion.mp hx
    obtain ⟨y, hy, heq⟩ := witness i hi x hxi
    exact mem_filter.mpr ⟨live i hi hxi, heq.symm ▸ sound y hy⟩
  calc
    _ = ∑ _i ∈ dropped, distinct.card := by simp
    _ ≤ ∑ i ∈ dropped, q * (good i).card := sum_le_sum size
    _ = q * (dropped.biUnion good).card := by
      rw [card_biUnion sep, mul_sum]
    _ ≤ _ := Nat.mul_le_mul_left _ (card_le_card cover)

/-- Uniform additive remainder bounds in the two inclusion-exclusion
estimates give the stated ratio bound on the conditional marginals. -/
theorem ratio {a b p : ℝ} (hp : 0 < p) (ha : a ≤ p + p/16)
    (hb : p - p/16 ≤ b) : a/b ≤ 17/15 := by
  have pos : 0 < b := by linarith
  apply (div_le_iff₀ pos).mpr
  linarith

#print axioms missing
#print axioms ratio
end FiberEssential
