import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace TwoSelectors

open Finset

/-- If branch one is chosen after averaging, the loss is exactly
the mean excess of branch two over branch one wherever two wins. -/
theorem regret (s : Finset ℕ) (p a b : ℕ → ℝ)
    (wins : ∑ i ∈ s, p i*b i ≤ ∑ i ∈ s, p i*a i) :
    (∑ i ∈ s, p i*max (a i) (b i)) -
    max (∑ i ∈ s, p i*a i) (∑ i ∈ s, p i*b i) =
    ∑ i ∈ s, p i*max (b i-a i) 0 := by
  rw [max_eq_left wins, ← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  rcases le_total (a i) (b i) with h|h
  · rw [max_eq_right h, max_eq_left (sub_nonneg.mpr h), mul_sub]
  · rw [max_eq_left h, max_eq_right (sub_nonpos.mpr h), mul_zero, sub_self]

/-- The relevant row is fixed before pairwise comparison to all negatives. -/
theorem pairGap (p a b c k g r : ℝ) (hk : 0 ≤ k)
    (a1 : c+g ≤ a) (b1 : b ≤ c) (charge : k*(a-b)-r ≤ p) :
    k*g-r ≤ p := by
  have h : g ≤ a-b := by linarith
  linarith only [mul_le_mul_of_nonneg_left h hk, charge]

/-- Comparing the two branch means with their respective no ceilings
retains the better lower bound. -/
theorem afterMaximum (x y a b k r : ℝ)
    (ha : k*a-r ≤ x) (hb : k*b-r ≤ y) :
    k*max a b-r ≤ max x y := by
  rcases le_total a b with h|h
  · rw [max_eq_right h]
    exact hb.trans (le_max_right _ _)
  · rw [max_eq_left h]
    exact ha.trans (le_max_left _ _)

/-- The same fixed threshold works after empirical deviations in both
directions. All variables are in mean units. -/
theorem sandwich (yes no c g : ℝ) (hg : 0 < g)
    (hi : c+g-g/4 ≤ yes) (lo : no ≤ c+g/4) :
    no < c+g/2 ∧ c+g/2 < yes := by
  constructor <;> linarith

/-- If either branch clears its threshold for a yes, then every no
below both thresholds is separated by their OR. -/
theorem fixedOr (a b u v c d : ℝ) (ha : c < a ∨ d < b)
    (hu : u < c) (hv : v < d) :
    (c ≤ a ∨ d ≤ b) ∧ ¬(c ≤ u ∨ d ≤ v) := by
  constructor
  · exact ha.imp le_of_lt le_of_lt
  · exact fun h => h.elim (not_le.mpr hu) (not_le.mpr hv)

theorem halfMix (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    max (x/4) (-3*y/4) > 0 ∧ max (-3*x/4) (y/4) > 0 ∧
    max ((x/4-3*x/4)/2) ((y/4-3*y/4)/2) < 0 := by
  refine ⟨lt_of_lt_of_le (by linarith : 0 < x/4) (le_max_left _ _),
    lt_of_lt_of_le (by linarith : 0 < y/4) (le_max_right _ _), ?_⟩
  exact max_lt (by linarith) (by linarith)

#print axioms regret
#print axioms pairGap
#print axioms afterMaximum
#print axioms sandwich
#print axioms fixedOr
#print axioms halfMix
end TwoSelectors
