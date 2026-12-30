import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace PermutationMasks

/-- At each cut at most one interval starts below and ends above it.
    The hypotheses on the two counts would follow from a failure of
    interlacing in the two order statistics. -/
theorem cut {ι : Type} [DecidableEq ι] (s t : ι → ℝ) (x : ℝ) (k : ℕ)
    (before after : Finset ι) (h : ∀ i ∈ before, s i < x)
    (g : ∀ i, t i ≤ x → i ∈ after)
    (separate : ∀ i j, s i < x → x < t i → s j < x → x < t j → i = j)
    (many : k + 2 ≤ before.card) (few : after.card ≤ k) : False := by
  have small : (before \ after).card ≤ 1 := by
    refine Finset.card_le_one.mpr ?_
    intro i hi j hj
    obtain ⟨ib, ia⟩ := Finset.mem_sdiff.mp hi
    obtain ⟨jb, ja⟩ := Finset.mem_sdiff.mp hj
    exact separate i j (h i ib) (lt_of_not_ge (fun z => ia (g i z)))
      (h j jb) (lt_of_not_ge (fun z => ja (g j z)))
  have incl : before ⊆ (before \ after) ∪ after := by
    intro i hi
    by_cases ha : i ∈ after
    · exact Finset.mem_union_right _ ha
    · exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨hi, ha⟩)
  have bound := (Finset.card_le_card incl).trans (Finset.card_union_le _ _)
  omega

/-- The exclusive prefix of the sorted end-minus-start differences. -/
theorem lipschitz (s t f : ℕ → ℝ) (n : ℕ)
    (inter : ∀ r < n, s r ≤ t r ∧ t r ≤ s (r+1))
    (step : ∀ r < n, f (r+1) = f r + (t r - s r))
    (i j : ℕ) (hij : i ≤ j) (hj : j ≤ n) :
    0 ≤ f j - f i ∧ f j - f i ≤ s j - s i := by
  induction j, hij using Nat.le_induction with
  | base => simp
  | succ j _ ih =>
    obtain ⟨lo, hi⟩ := ih (by omega)
    have v := step j hj
    obtain ⟨st, ts⟩ := inter j hj
    constructor <;> linarith

/-- Constant-size signed circuit returning both unsorted tags. -/
theorem unswap (x y a b : ℝ) (ab : a ≤ b)
    (bound : b - a ≤ max x y - min x y) :
    let z := min (b - a) (max 0 (x-y))
    (a + z, b - z) = if x ≤ y then (a, b) else (b, a) := by
  dsimp
  split
  next le =>
    rw [max_eq_left (sub_nonpos.mpr le), min_eq_right (sub_nonneg.mpr ab)]
    simp
  next lt =>
    have le := le_of_not_ge lt
    rw [max_eq_left le, min_eq_right le] at bound
    rw [max_eq_right (sub_nonneg.mpr le), min_eq_left bound]
    exact Prod.ext (by dsimp; linarith) (by dsimp; linarith)

#print axioms cut
#print axioms lipschitz
#print axioms unswap

end PermutationMasks
