import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceReuse
open Finset

/-- Interchange the sums of fiber hit probabilities across fixed slots
and labels. This needs no independence between the slots. -/
theorem transposeBudget {I J : Type*} (s : Finset I) (p : Finset J)
    (a b : I → J → ℝ) (t : ℝ)
    (hs : ∀ i ∈ s, (∑ j ∈ p, (a i j+b i j)/2) ≤ t) :
    (∑ j ∈ p, ∑ i ∈ s, (a i j+b i j)) ≤ (s.card : ℝ)*(2*t) := by
  rw [sum_comm]
  calc
    _ ≤ ∑ _i ∈ s, 2*t := by
      refine sum_le_sum fun i hi => ?_
      have h := hs i hi
      simp_rw [div_eq_mul_inv] at h
      rw [← sum_mul, ← div_eq_mul_inv] at h
      linarith
    _ = _ := by simp

/-- Exponential moment comparison on the bad event. -/
theorem badMass (p x e r : ℝ) (he : 0 < e) (hevent : p*e ≤ x)
    (hmoment : x ≤ r*e) : p ≤ r := by
  exact le_of_mul_le_mul_right (hevent.trans hmoment) he

/-- The number of spoiled labels is bounded even if a slot contributes
to both sides at one label. -/
theorem labelBudget (bad p t total : ℝ) (ht : 0 < t)
    (hs : bad*t ≤ total) (hp : total ≤ p*t/8) :
    bad ≤ p/8 := by
  apply le_of_mul_le_mul_right _ ht
  linarith

/-- The sum left by removing the high-use slots can be moved to a fixed
subspace, allowing arbitrary signs in the two remaining slot sets. -/
theorem remove (v h lo c : ℝ) (hi : v-c = h+lo) : v = c+h+lo := by
  linarith

/-- Three paid hinges per coordinate and one shared hinge compute
the box support even on the sorting and clipping boundaries. -/
theorem sorter (s t : ℝ) :
    max (t + max (s-t) 0) 0 + max (s - max (s-t) 0) 0 - max t 0 =
      max s 0 := by
  rcases le_total s t with h | h
  · rw [max_eq_right (sub_nonpos.mpr h), add_zero, sub_zero]
    ring
  · rw [max_eq_left (sub_nonneg.mpr h), show t+(s-t) = s by ring,
        show s-(s-t) = t by ring]
    ring

/-- Canonical adjoints at the price with the dummy input positive.
The zero word cancels, and the one word needs the low-use term t. -/
theorem slots (s t x : ℝ) :
    -(1-x)*(s-t)+s-t = x*(s-t) ∧
    -(1-x)*(s-t)+s-t+x*t = x*s := by
  constructor <;> ring

end PriceReuse
