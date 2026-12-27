import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The steps of the parity conversion which need a common witness.
The Farkas decomposition and its total positive surplus are hypotheses.
The block estimates use zero-based numbering. -/

namespace ShiftConversion

variable {W I Y : Type} [Fintype I] [Fintype Y]

/-- Absorb all nonnegative affine Farkas remainders into the old columns
of coefficients. This never adds a generator or changes the functions s. -/
theorem absorb (s : I → W → ℝ) (h : Y → W → ℝ) (a : Y → I → ℝ)
    (g : Y → ℝ) (C : ℝ) (ha : ∀ y i, 0 ≤ a y i) (hg : ∀ y, 0 ≤ g y)
    (farkas : ∀ y w, h y w = g y + ∑ i, a y i * s i w)
    (total : ∀ w, ∑ y, h y w = C) (gap : ∑ y, g y < C) :
    ∃ b : Y → I → ℝ, (∀ y i, 0 ≤ b y i) ∧
      ∀ y w, h y w = ∑ i, b y i * s i w := by
  have pos : 0 < C - ∑ y, g y := sub_pos.mpr gap
  have eq (w : W) : ∑ i, (∑ y, a y i) * s i w = C - ∑ y, g y := by
    simp only [Finset.sum_mul]
    rw [Finset.sum_comm]
    have ht := total w
    simp_rw [farkas, Finset.sum_add_distrib] at ht
    linarith
  refine ⟨fun y i => a y i + (g y / (C - ∑ z, g z)) * (∑ z, a z i), ?_, ?_⟩
  · intro y i
    exact add_nonneg (ha y i) (mul_nonneg (div_nonneg (hg y) pos.le)
      (Finset.sum_nonneg fun z _ => ha z i))
  · intro y w
    rw [farkas]
    simp only [add_mul, mul_assoc, Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [eq, div_mul_cancel₀ _ pos.ne', add_comm]

/-- Sum of the base block charges before the constant is absorbed. -/
theorem telescope (dist z : ℕ → ℝ) (k : ℕ) :
    (∑ i ∈ Finset.range k, (dist i + z i - z (i+1))) =
      (∑ i ∈ Finset.range k, dist i) + z 0 - z k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, ih]
    ring

/-- The k active forms sum to the negative shift at the excluded word.
Every real lift therefore has at least one violation of size ε/k. -/
theorem unavoidable (k : ℕ) (hk : 0 < k) (f : ℕ → ℝ) (ε : ℝ)
    (total : ∑ i ∈ Finset.range k, f i = -ε) :
    ∃ i ∈ Finset.range k, f i ≤ -(ε / k) := by
  have kp : (0 : ℝ) < k := Nat.cast_pos.mpr hk
  by_contra! above
  have lt := Finset.sum_lt_sum_of_nonempty (Finset.nonempty_range_iff.mpr hk.ne') above
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_neg,
    mul_div_cancel₀ _ kp.ne', total] at lt
  exact lt_irrefl _ lt

/-- In the lift with evenly distributed loss every active form has value -ε/k.
Here step is ε/k and j ranges from 0 through k-1. -/
noncomputable def err (ε step : ℝ) (j : ℕ) : ℝ :=
  if j = 0 then 0 else 1 - ε + j * step

theorem distributed (ε step : ℝ) (j : ℕ) :
    err ε step j - err ε step (j+1) + (if j = 0 then 1 - ε else 0) = -step := by
  by_cases z : j = 0 <;> simp [err,z] <;> ring

#print axioms absorb
#print axioms telescope
#print axioms unavoidable
#print axioms distributed
end ShiftConversion
