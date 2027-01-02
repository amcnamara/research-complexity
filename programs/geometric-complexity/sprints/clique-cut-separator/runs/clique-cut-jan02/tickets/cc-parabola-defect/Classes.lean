import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleClasses
open Finset

/-- w is the observed tail pair, r the part with the chosen label.
Mass missing that label dominates the rest of the pair. -/
theorem forced (M p w r z : ℝ) (hr : 0 ≤ r)
    (hz : z ≤ p) (outside : w - r ≤ M - p) :
    max 0 (w+z-M) ≤ r :=
  max_le hr (by linarith)

/-- The truncated prefix increment never exceeds the proposed mass. -/
theorem truncate (a v u : ℝ) (hv : 0 ≤ v) :
    0 ≤ min u (a+v) - min u a ∧ min u (a+v) - min u a ≤ v := by
  constructor
  · exact sub_nonneg.mpr (min_le_min le_rfl (by linarith))
  · rcases le_total u a with h | h
    · rw [min_eq_left h]
      linarith [min_le_left u (a+v)]
    · rw [min_eq_right h]
      linarith [min_le_right u (a+v)]

/-- Two different exposed classes have combined penalty at least the mass. -/
theorem unique (M x y : ℝ) (h : M ≤ x+y) (hx : 0 < max 0 (M-2*x)) :
    max 0 (M-2*y) = 0 := by
  apply max_eq_left
  have h' : 0 < M-2*x := by
    by_contra! hn
    rw [max_eq_left hn] at hx
    exact lt_irrefl _ hx
  linarith

/-- Tail linear and constant terms become tail pairs, up to the
fixed-label discrepancies. Here t is the tail sum and e = 2-t. -/
theorem tail (t e b s w : ℝ) (h : e = 2-t) :
    b+s+w = (b*t*(t-1)/2 + (t-1)*s + w) + e*(b*(t+1)/2+s) := by
  rw [h]
  ring

/-- A zero capacity forbids a positive reference component if the
subtraction is positive and its coordinate stays close enough. -/
theorem vanishing (D A v w err : ℝ) (hd : 0 < D) (ha : A = 0)
    (hv : D*v ≤ A) (hc : w-v ≤ err) : w ≤ err := by
  have : v ≤ 0 := by
    by_contra! hn
    linarith [mul_pos hd hn]
  linarith

variable {ι τ : Type*}

/-- Sum the weight on compulsory zero sets, without assuming the
distinct reference coordinates yield disjoint families. -/
theorem count (E : Finset τ) (I : Finset ι)
    (w : ι → ℝ) (f : τ → ι → ℝ) (L : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i)
    (cover : ∀ t ∈ E, 1/2 ≤ ∑ i ∈ I, w i * f t i)
    (cap : ∀ i ∈ I, ∑ t ∈ E, f t i ≤ L) :
    (E.card : ℝ)/2 ≤ L * ∑ i ∈ I, w i := by
  have h := sum_le_sum cover
  rw [sum_comm (s := E) (t := I), sum_const, nsmul_eq_mul] at h
  have h' : ∑ i ∈ I, ∑ t ∈ E, w i * f t i ≤ ∑ i ∈ I, L * w i := by
    refine sum_le_sum fun i hi => ?_
    rw [← mul_sum, mul_comm L]
    exact mul_le_mul_of_nonneg_left (cap i hi) (hw i hi)
  rw [← mul_sum] at h'
  linarith

#print axioms forced
#print axioms truncate
#print axioms unique
#print axioms tail
#print axioms vanishing
#print axioms count
end TripleClasses
