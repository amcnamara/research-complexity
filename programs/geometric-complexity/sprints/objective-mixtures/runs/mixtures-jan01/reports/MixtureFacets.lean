import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureFacets
open Finset

/-- A translation moving outward forces positive slack before translation. -/
theorem before {b y g : ℝ} (hg : g < 0) (h : y-g ≤ b) :
    -g ≤ b-y ∧ 0 < b-y := by
  constructor <;> linarith

/-- One scale works on both kinds of inequalities. -/
theorem after {b y g e t : ℝ} (ht : 0 ≤ t) (hy : y ≤ b)
    (h : g < 0 → e ≤ b-y ∧ -g ≤ t*e) :
    t*y - g ≤ t*b := by
  by_cases hg : g < 0
  · have hh := mul_le_mul_of_nonneg_left (h hg).1 ht
    linarith [(h hg).2]
  · linarith [mul_le_mul_of_nonneg_left hy ht]

/-- The support replacement costs only two products per original product. -/
theorem replace {I : Type*} [Fintype I] (u v a b : I → ℝ) (t : ℝ) :
    (∑ i, u i*v i) - t^2 * (∑ i, a i*b i) =
    (∑ i, (u i-t*a i)*v i) + (∑ i, (t*a i)*(v i-t*b i)) := by
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl (fun i _ => by ring)

/-- Keep the small positive subtraction in the other factorization. -/
theorem subtract {u v t e : ℝ} (ht : 0 < t) (he : 0 < e) :
    0 < t^2 * e ∧ u - t^2 * e = (u-t^2*v) + t^2*(v-e) := by
  exact ⟨mul_pos (pow_pos ht 2) he, by ring⟩

/-- Positive scalar domination from common support. -/
theorem dominate {u a m M t : ℝ} (ht : 0 < t)
    (h : t*M ≤ m) (ha : a ≤ M) (h0 : 0 ≤ u)
    (hs : a = 0 ∨ m ≤ u) : 0 ≤ u-t*a := by
  rcases hs with h' | h'
  · simpa [h'] using h0
  · linarith [mul_le_mul_of_nonneg_left ha ht.le]

#print axioms before
#print axioms after
#print axioms replace
#print axioms subtract
#print axioms dominate
end MixtureFacets
