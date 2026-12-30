import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite slack identities. All coefficients, including the vector of
   differences d, are real. No backward sign condition is assumed. -/
namespace MatchingStability

open Finset

variable {ι : Type*} [Fintype ι]

noncomputable def downstream (A : ι → ι → ℝ) (c d : ι → ℝ) (i : ι) :=
  c i + ∑ j, d j * A j i

theorem twoLegs (a b z : ℝ) :
    (a-b) * max 0 z + b * max 0 (-z) = a * max 0 z - b*z := by
  rcases le_total z 0 with h | h
  · rw [max_eq_left h, max_eq_right (neg_nonneg.mpr h)]
    ring
  · rw [max_eq_right h, max_eq_left (neg_nonpos.mpr h)]
    ring

theorem slack (A : ι → ι → ℝ) (c d v z : ι → ℝ)
    (pre : ∀ i, z i = v i + ∑ j, A i j * max 0 (z j)) :
    (∑ i, c i * max 0 (z i)) - (∑ i, d i * v i) =
      ∑ i, ((downstream A c d i - d i) * max 0 (z i) + d i * max 0 (-z i)) := by
  have swap : (∑ i, (∑ j, d j * A j i) * max 0 (z i)) =
      ∑ i, d i * (∑ j, A i j * max 0 (z j)) := by
    simp only [sum_mul, mul_sum, mul_assoc]
    rw [sum_comm]
  have raw : (∑ i, d i * z i) =
      (∑ i, d i * v i) + ∑ i, d i * (∑ j, A i j * max 0 (z j)) := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    rw [← mul_add, ← pre i]
  simp only [twoLegs, downstream, add_mul, sum_sub_distrib, sum_add_distrib]
  rw [raw, swap]
  ring

theorem stableOne (a s z : ℝ)
    (stable : a < 0 → (0 < z → s = 1) ∧ (z < 0 → s = 0)) :
    (a - s*a) * max 0 z + s*a * max 0 (-z) =
      (1-s) * max 0 a * max 0 z + s * max 0 a * max 0 (-z) := by
  rcases lt_or_ge a 0 with h | h
  · rw [max_eq_left h.le]
    rcases lt_trichotomy z 0 with hn | he | hp
    · simp [(stable h).2 hn, max_eq_left hn.le]
    · simp [he]
    · simp [(stable h).1 hp, max_eq_left (neg_nonpos.mpr hp.le)]
  · rw [max_eq_right h]
    ring

/-- One common resolution in a column suffices across the tested rows.
    Apply this to each row. The RHS uses two nonnegative factors per gate. -/
theorem clipped (A : ι → ι → ℝ) (c d v z s : ι → ℝ)
    (pre : ∀ i, z i = v i + ∑ j, A i j * max 0 (z j))
    (mask : ∀ i, d i = s i * downstream A c d i)
    (frac : ∀ i, 0 ≤ s i ∧ s i ≤ 1)
    (stable : ∀ i, downstream A c d i < 0 →
      (0 < z i → s i = 1) ∧ (z i < 0 → s i = 0)) :
    ((∑ i, c i * max 0 (z i)) - (∑ i, d i * v i) =
      ∑ i, ((1-s i) * max 0 (downstream A c d i) * max 0 (z i) +
        s i * max 0 (downstream A c d i) * max 0 (-z i))) ∧
    (∀ i, 0 ≤ (1-s i) * max 0 (downstream A c d i) ∧
        0 ≤ s i * max 0 (downstream A c d i)) := by
  constructor
  · rw [slack A c d v z pre]
    apply sum_congr rfl
    intro i _
    rw [mask i]
    exact stableOne _ _ _ (stable i)
  · intro i
    exact ⟨mul_nonneg (sub_nonneg.mpr (frac i).2) (le_max_left _ _),
      mul_nonneg (frac i).1 (le_max_left _ _)⟩

#print axioms MatchingStability.slack
#print axioms MatchingStability.clipped

end MatchingStability
