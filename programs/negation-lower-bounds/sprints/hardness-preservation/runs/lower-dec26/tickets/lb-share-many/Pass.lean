import Mathlib.Data.Real.Archimedean
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderedPass
open Finset

variable {ι κ : Type*}

/-- K i j is the net change at j for a unit transfer out of i.
Rank is total graph weight. The terminal columns are omitted from T. -/
theorem fractions (T : Finset ι) (rank : ι → ℕ) (x : ι → ℝ) (K : ι → ι → ℝ)
    (self : ∀ i ∈ T, K i i = -1)
    (lower : ∀ i ∈ T, ∀ j ∈ T, j ≠ i → rank i ≤ rank j → K i j = 0) :
    ∃ f : ι → ℝ, ∀ i ∈ T,
      (0 ≤ f i ∧ f i < 1) ∧ ∃ m : ℤ, x i + ∑ j ∈ T, f j * K j i = m := by
  classical
  induction T using Finset.strongInductionOn with
  | _ S ih =>
    by_cases hs : S.Nonempty
    · obtain ⟨i, hi, minimal⟩ := S.exists_min_image rank hs
      obtain ⟨f, ok⟩ := ih (S.erase i) (erase_ssubset hi)
        (fun j hj => self j (mem_of_mem_erase hj))
        (fun j hj k hk => lower j (mem_of_mem_erase hj) k (mem_of_mem_erase hk))
      let y := x i + ∑ j ∈ S.erase i, f j * K j i
      let g := Function.update f i (Int.fract y)
      have same (j : ι) (hj : j ≠ i) : g j = f j := Function.update_of_ne hj _ _
      have at_i : g i = Int.fract y := Function.update_self _ _ _
      have line (k : ι) :
          ∑ j ∈ S, g j * K j k =
          (∑ j ∈ S.erase i, f j * K j k) + g i * K i k := by
        rw [← sum_erase_add _ _ hi]
        congr 1
        exact sum_congr rfl (fun j hj => by rw [same j (mem_erase.mp hj).1])
      refine ⟨g, ?_⟩
      intro k hk
      by_cases h : k = i
      · subst k
        refine ⟨by rw [at_i]; exact ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩,
          ⌊y⌋, ?_⟩
        rw [line, at_i, self i hi, ← add_assoc]
        change y + Int.fract y * (-1) = _
        linarith only [Int.fract_add_floor y]
      · rw [line, lower i hi k hk h (minimal k hk), mul_zero, add_zero, same k h]
        exact ok k (mem_erase.mpr ⟨h, hk⟩)
    · exact ⟨fun _ => 0, fun i hi => (hs ⟨i, hi⟩).elim⟩

/-- Simultaneous preservation of every observation is stable under all the
transfers, without requiring the received amounts to be integral. -/
theorem preserves (S T : Finset ι) (f x : ι → ℝ) (K : ι → ι → ℝ)
    (B : ι → κ → ℝ)
    (neutral : ∀ i ∈ T, ∀ k, ∑ j ∈ S, B j k * K i j = 0) (k : κ) :
    ∑ j ∈ S, B j k * (x j + ∑ i ∈ T, f i * K i j) =
    ∑ j ∈ S, B j k * x j := by
  have expand (j : ι) :
      B j k * (x j + ∑ i ∈ T, f i * K i j) =
      B j k * x j + ∑ i ∈ T, f i * (B j k * K i j) := by
    rw [mul_add, mul_sum]
    congr 1
    exact sum_congr rfl (fun i _ => by ring)
  simp_rw [expand]
  rw [sum_add_distrib, sum_comm (s := S) (t := T)]
  suffices h : ∑ i ∈ T, ∑ j ∈ S, f i * (B j k * K i j) = 0 by rw [h, add_zero]
  apply sum_eq_zero
  intro i hi
  rw [← mul_sum, neutral i hi, mul_zero]

/-- The error at a cell is bounded by its own incoming column sum,
independent of the number of previous transfers elsewhere. -/
theorem change (T : Finset ι) (f : ι → ℝ) (K : ι → ι → ℝ)
    (bound : ∀ i ∈ T, 0 ≤ f i ∧ f i < 1) (j : ι) :
    |∑ i ∈ T, f i * K i j| ≤ ∑ i ∈ T, |K i j| := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  apply sum_le_sum
  intro i hi
  rw [abs_mul, abs_of_nonneg (bound i hi).1]
  exact mul_le_of_le_one_left (abs_nonneg _) (bound i hi).2.le

#print axioms fractions
#print axioms preserves
#print axioms change

end OrderedPass
