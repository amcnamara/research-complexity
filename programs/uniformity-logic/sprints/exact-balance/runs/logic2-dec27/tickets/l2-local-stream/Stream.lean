import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset

namespace StreamCut

variable {Z T : Type} [Fintype Z] [Fintype T]

/-- Each retained name costs one unit summed over the measured times. -/
theorem listCap (p : Z → T → ℝ) (q : T → ℝ) (H : ℕ)
    (unit : ∀ z, ∑ t, p z t = 1)
    (sub : ∀ t, ∑ z, p z t ≤ q t)
    (cap : ∑ t, q t ≤ (H : ℝ)) :
    Fintype.card Z ≤ H := by
  have h : ∑ t, ∑ z, p z t ≤ (H : ℝ) :=
    (sum_le_sum (fun t _ => sub t)).trans cap
  rw [sum_comm] at h
  simp only [unit, sum_const, card_univ, nsmul_eq_mul, mul_one] at h
  exact_mod_cast h

/-- After exhaustion there is no need to order the retained names. -/
theorem weighted (p : Z → T → ℝ) (unit : ∀ z, ∑ t, p z t = 1)
    (a : Z → ℤ) :
    ∑ t, ∑ z, p z t * (a z : ℝ) = ((∑ z, a z : ℤ) : ℝ) := by
  rw [sum_comm]
  simp only [← sum_mul, unit, one_mul, Int.cast_sum]

/-- A first write has an odd charge. Every other switch has an even
charge. These premises are local to a switch. The two total equations
are over the conditional time marginals at the exhaustive reading. -/
theorem impossible (p : Z → T → ℝ) (unit : ∀ z, ∑ t, p z t = 1)
    (w f h : Z → ℤ) (charge : ∀ z, w z = f z + 2 * h z)
    (first : ∑ t, ∑ z, p z t * (f z : ℝ) = 1)
    (emptyEnds : ∑ t, ∑ z, p z t * (w z : ℝ) = 0) :
    False := by
  rw [weighted p unit] at first emptyEnds
  have fo : ∑ z, f z = 1 := by exact_mod_cast first
  have wo : ∑ z, w z = 0 := by exact_mod_cast emptyEnds
  simp only [charge, sum_add_distrib, ← mul_sum, fo] at wo
  omega

/-- The column count before one head gains at most one per switch.
Both the position expectation and the spent credit are evaluated
under a single retained test. -/
theorem noEnd (R spent prob : ℕ → ℝ) (P H : ℕ) (u : ℕ)
    (init : R 0 = 0) (credit : 0 ≤ spent 0)
    (pos : ∀ i < u, R (i+1) - R i ≤ prob i)
    (step : ∀ i < u, prob i ≤ spent (i+1) - spent i)
    (cap : spent u ≤ (H : ℝ)) (room : H + 1 < P)
    (atEnd : R u = (P : ℝ) - 1) : False := by
  have bound : ∀ i ≤ u, R i ≤ spent i := by
    intro i
    induction i with
    | zero => intro _; exact init.le.trans credit
    | succ i ih =>
      intro h
      have lt : i < u := h
      linarith only [ih lt.le, pos i lt, step i lt]
  have hh : (H : ℝ) + 1 < (P : ℝ) := by exact_mod_cast room
  linarith only [hh, atEnd, cap, bound u le_rfl]

end StreamCut

#print axioms StreamCut.listCap
#print axioms StreamCut.weighted
#print axioms StreamCut.impossible
#print axioms StreamCut.noEnd
