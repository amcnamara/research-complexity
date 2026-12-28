import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite marginal calculations. The input tables are joint masses,
not products of individual probabilities. -/

namespace FreeCounts
open Finset

variable {ι : Type} [Fintype ι]

/-- t a x counts tied roots with X at x, q x y counts two X flags.
The column identity includes the sign transport conditioned at x. -/
theorem second (m : ι → ℝ) (t q : ι → ι → ℝ) (s : ℝ)
    (total : ∑ a, m a = s ^ 2)
    (rows : ∀ a, ∑ x, t a x = m a)
    (cols : ∀ x, ∑ a, t a x = ∑ y, q x y) :
    ∑ x, ∑ y, q x y = s ^ 2 := by
  simp_rw [← cols]
  rw [sum_comm]
  simp_rw [rows]
  exact total

/-- p is the mass of a cylinder, u its mass times the first moment. -/
noncomputable def tilt (s w p u : ℝ) := (s * p + u) / (s + w)

theorem marginal (p u : ι → ℝ) (s w a b : ℝ)
    (hp : ∑ i, p i = a) (hu : ∑ i, u i = b) :
    ∑ i, tilt s w (p i) (u i) = tilt s w a b := by
  simp only [tilt, div_eq_mul_inv, ← sum_mul, sum_add_distrib, ← mul_sum, hp, hu]

theorem unitMass (s w : ℝ) (hs : 0 < s) (hw : 0 ≤ w) :
    tilt s w 1 w = 1 := by
  have h : 0 < s + w := by linarith
  simp only [tilt, mul_one, div_self h.ne']

theorem support (s w p u : ℝ) (hs : 0 < s) (hw : 0 ≤ w)
    (hp : 0 ≤ p) (hu : 0 ≤ u) (hz : p = 0 → u = 0) :
    0 < tilt s w p u ↔ 0 < p := by
  constructor
  · intro h
    rcases eq_or_lt_of_le hp with he | he
    · have hz' := hz he.symm
      simp [tilt, ← he, hz'] at h
    · exact he
  · intro h
    exact div_pos (add_pos_of_pos_of_nonneg (mul_pos hs h) hu)
      (add_pos_of_pos_of_nonneg hs hw)

/-- The sum over extensions carrying an X flag is exactly s times
the mass of this cylinder. There is no assumption on u beyond moments. -/
theorem first (p u : ι → ℝ) (s w a b : ℝ)
    (hp : ∑ i, p i = b) (hu : ∑ i, u i = s ^ 2 * a) :
    ∑ i, tilt s w (p i) (u i) = s * tilt s w a b := by
  rw [marginal p u s w b (s ^ 2 * a) hp hu]
  unfold tilt
  rw [← mul_div_assoc]
  congr 1
  ring

/-- a gives corner masses and r their joint masses with all other
defects (with multiplicity). The remaining contribution is nonnegative. -/
theorem cheapCorner (a r : ι → ℝ) (bad : ℝ)
    (hr : ∀ i, 0 ≤ r i) (hb : 0 ≤ bad)
    (square : 1 - ∑ i, a i + ∑ i, r i + bad = 0) :
    1 ≤ ∑ i, a i ∧ ∃ i, 0 < a i ∧ r i < a i := by
  have h : 0 ≤ ∑ i, r i := sum_nonneg fun i _ => hr i
  constructor
  · linarith
  · by_contra hf
    have H : ∑ i, a i ≤ ∑ i, r i := by
      apply sum_le_sum
      intro i _
      by_contra! hh
      exact hf ⟨i, lt_of_le_of_lt (hr i) hh, hh⟩
    linarith

end FreeCounts

#print axioms FreeCounts.second
#print axioms FreeCounts.marginal
#print axioms FreeCounts.unitMass
#print axioms FreeCounts.support
#print axioms FreeCounts.first
#print axioms FreeCounts.cheapCorner
