import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace MixedCaps
open Finset

/-- A small strictly positive allocation works at every vertex. -/
theorem cap {ι : Type*} (V : Finset ι) (budget use : ι → ℝ)
    (pos : ∀ i ∈ V, 0 ≤ budget i) (incl : ∀ i ∈ V, 0 < use i → 0 < budget i) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ i ∈ V, 0 ≤ budget i - ε * use i := by
  classical
  let A := V.filter fun i => 0 < use i
  by_cases h : A.Nonempty
  · obtain ⟨a, ha, low⟩ := A.exists_min_image (fun i => budget i / use i) h
    obtain ⟨haV,haU⟩ := mem_filter.mp ha
    have hp := div_pos (incl a haV haU) haU
    refine ⟨_, hp, ?_⟩
    intro i hi
    apply sub_nonneg.mpr
    by_cases hy : 0 < use i
    · exact (le_div_iff₀ hy).mp (low i (mem_filter.mpr ⟨hi,hy⟩))
    · exact (mul_nonpos_of_nonneg_of_nonpos hp.le (le_of_not_gt hy)).trans (pos i hi)
  · refine ⟨1, one_pos, ?_⟩
    intro i hi
    have hn : ¬ 0 < use i := fun hu => h ⟨i, mem_filter.mpr ⟨hi,hu⟩⟩
    rw [one_mul]
    exact sub_nonneg.mpr ((le_of_not_gt hn).trans (pos i hi))

theorem center (loss mismatch amb smallest guard budget n : ℝ)
    (h : 0 < n) (a : loss=guard+mismatch) (b : budget=guard+smallest) :
    loss=(mismatch-amb+n*(budget/(2*n)))+(amb-smallest)+budget/2 := by
  rw [a,b]
  field_simp
  ring

theorem gate {ι : Type*} (I : Finset ι) (cons : ι → ℝ)
    (row ε : ℝ) :
    row - ε * (∑ i ∈ I, cons i) + ∑ i ∈ I, ε * cons i = row := by
  rw [← mul_sum, sub_add_cancel]

/-- z directions cost z+1 nonnegative rows. -/
theorem basisMean {ι : Type*} (I : Finset ι) (errors : ι → ℝ)
    (P δ : ℝ) :
    (P - δ * (∑ i ∈ I, errors i)) + ∑ i ∈ I, (P+δ*errors i)
    = ((I.card:ℝ)+1)*P := by
  rw [sum_add_distrib, ← mul_sum, sum_const, nsmul_eq_mul]
  ring

#print axioms cap
#print axioms center
#print axioms gate
#print axioms basisMean
end MixedCaps
