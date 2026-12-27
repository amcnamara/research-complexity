import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Finite mass comparisons in shared.md. The leaf hypotheses are supplied
   by the affine argument, which is handwritten. -/
open Finset

namespace FiberWidth

/-- For one planted pair, move the whole exceptional charge to the
uniform law, even if internal leaves have different masses. -/
theorem transfer {ι : Type*} (leaves : Finset ι)
    (uniform planted distinct event charge : ι → ℝ)
    (norm : ∑ i ∈ leaves, planted i = ∑ i ∈ leaves, uniform i)
    (external : ∀ i ∈ leaves, charge i = 0 →
      planted i = uniform i ∧ event i ≤ 2 * distinct i)
    (internal : ∀ i ∈ leaves, charge i ≠ 0 →
      charge i = uniform i ∧ event i ≤ planted i)
    (pos : ∀ i ∈ leaves, 0 ≤ distinct i) :
    ∑ i ∈ leaves, event i ≤ 2 * (∑ i ∈ leaves, distinct i) +
      ∑ i ∈ leaves, charge i := by
  have aux : ∑ i ∈ leaves, event i ≤
      ∑ i ∈ leaves, (2 * distinct i + charge i + planted i - uniform i) := by
    apply sum_le_sum
    intro i hi
    by_cases h : charge i = 0
    · obtain ⟨he, hb⟩ := external i hi h
      linarith
    · obtain ⟨he, hb⟩ := internal i hi h
      linarith [pos i hi]
  rw [sum_sub_distrib, sum_add_distrib, sum_add_distrib, ← mul_sum, norm] at aux
  linarith

/-- At most c internal pairs per leaf, for arbitrary choices per leaf. -/
theorem averageCharge {ι κ : Type*} (leaves : Finset ι) (pairs : Finset κ)
    (mass : ι → ℝ) (loss : κ → ι → ℝ) (c : ℝ)
    (norm : ∑ i ∈ leaves, mass i = 1)
    (bound : ∀ i ∈ leaves, ∑ e ∈ pairs, loss e i ≤ c * mass i) :
    ∑ e ∈ pairs, ∑ i ∈ leaves, loss e i ≤ c := by
  rw [sum_comm]
  calc
    _ ≤ ∑ i ∈ leaves, c * mass i := sum_le_sum bound
    _ = c := by rw [← mul_sum, norm, mul_one]

/-- Probability of one hit in q+1 trials is at most one. -/
theorem sampled (q : ℕ) {x : ℝ} (hu : x ≤ 1) :
    ((q : ℝ) + 1) * x * (1-x)^q ≤ 1 := by
  have aux : (1 + (q : ℝ) * x) * (1-x)^q ≤ 1 := by
    induction q with
    | zero => simp
    | succ q ih =>
      have h : (1 + ((q : ℝ) + 1) * x) * (1-x) ≤ 1 + (q : ℝ) * x := by
        nlinarith [mul_nonneg (show 0 ≤ (q : ℝ) + 1 by positivity) (sq_nonneg x)]
      rw [Nat.cast_succ, pow_succ, mul_comm ((1-x)^q), ← mul_assoc]
      exact (mul_le_mul_of_nonneg_right h (pow_nonneg (sub_nonneg.mpr hu) q)).trans ih
  exact (mul_le_mul_of_nonneg_right (show ((q : ℝ)+1)*x ≤ 1+(q : ℝ)*x by linarith)
    (pow_nonneg (sub_nonneg.mpr hu) q)).trans aux

/-- Rearrangement of the inequality after summing the sampled charges.
Here ev is the exceptional pair charge per output, and err includes
the overlap and sampling factors, normalized by accepted mass. -/
theorem width {W ev err : ℝ} (hpos : 0 < 4*err + 2*ev)
    (h : 1/2 - W * ev ≤ 2 * W * err) : 1 / (4*err + 2*ev) ≤ W := by
  rw [div_le_iff₀ hpos]
  linarith

#print axioms transfer
#print axioms averageCharge
#print axioms sampled
#print axioms width
end FiberWidth
