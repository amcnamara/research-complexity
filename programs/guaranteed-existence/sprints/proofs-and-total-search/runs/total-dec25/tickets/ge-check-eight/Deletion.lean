import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Error accounting for one denied and one allowed hole.
The old row has q allowed holes. The deleted indicators are s and t,
with majority signs corresponding to s=0 and t=1. -/

namespace Opposite
open Finset

theorem center {n r q s t : ℝ} (hn : 1 < n) (hr : 0 ≤ r) (hq : q ≤ n)
    (hs : 0 ≤ s) (ht : t ≤ 1) :
    |2*r*(q-s-t)/(n-1) - 2*r*q/n| ≤
      (2*r/(n-1)) * ((1-q/n)+s+(1-t)) := by
  have hn0 : 0 < n := by linarith
  have hn1 : 0 < n-1 := by linarith
  have he : 2*r*(q-s-t)/(n-1) - 2*r*q/n = (2*r/(n-1)) * (q/n-s-t) := by
    field_simp
    ring
  have hv : q/n ≤ 1 := (div_le_iff₀ hn0).mpr (by simpa)
  have hpos : 0 ≤ 2*r/(n-1) := by positivity
  rw [he, abs_mul, abs_of_nonneg hpos]
  exact mul_le_mul_of_nonneg_left (abs_le.mpr ⟨by linarith, by linarith⟩) hpos

variable {I : Type*} [DecidableEq I]

/-- F S is the normalized permanent after changing the rows in S.
Each one-row estimate is obtained by expanding in that row using the
uniform minor bound K. No bound is needed on the reciprocal permanent. -/
theorem mixed (F : Finset I → ℝ) (q s t : I → ℝ) {n r K : ℝ}
    (hn : 1 < n) (hr : 0 ≤ r) (hK : 0 ≤ K)
    (hq : ∀ i, q i ≤ n) (hs : ∀ i, 0 ≤ s i) (ht : ∀ i, t i ≤ 1)
    (step : ∀ S i, i ∉ S → |F (insert i S) - F S| ≤
        K*|2*r*(q i-s i-t i)/(n-1) - 2*r*q i/n|) (U : Finset I) :
    |F U - F ∅| ≤ (K*(2*r/(n-1))) * ∑ i ∈ U, ((1-q i/n)+s i+(1-t i)) := by
  induction U using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih =>
    rw [sum_insert hi, mul_add]
    refine (abs_sub_le _ (F S) _).trans (add_le_add ?_ ih)
    rw [mul_assoc]
    exact (step S i hi).trans
      (mul_le_mul_of_nonneg_left (center hn hr (hq i) (hs i) (ht i)) hK)

/-- The two replacements for differentiating a permanent. z is the
row sign, b its center minus one, a the reference center minus one. -/
theorem denied (z b : ℝ) : (1+b) + (z-b) = z+1 := by ring

theorem allowed (z b a : ℝ) :
    |(1+b) - (1+2*a)*(z-b)| ≤
      2*|b-a| + 2*|a| * |b| + |1+2*a| * |1-z| := by
  rw [show (1+b) - (1+2*a)*(z-b) =
    (2*(b-a) + 2*a*b) + (1+2*a)*(1-z) by ring]
  refine (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans ?_) ?_)
  · simp [abs_mul]
  · exact le_of_eq (abs_mul _ _)

/-- The difference between the ideal cut charge and the finite factor,
before omitting the pinned hole. u=N/(2n), v=k/n and c=sqrt(2/n)*k. -/
theorem multiplier {u v c : ℝ} (hc : 0 ≤ c) :
    |c*u*(1-v)-c| ≤ c*(|u-1| + |u| * |v|) := by
  rw [show c*u*(1-v)-c = c*((u-1) - u*v) by ring, abs_mul, abs_of_nonneg hc]
  exact mul_le_mul_of_nonneg_left (by rw [← abs_mul]; exact abs_sub _ _) hc

#print axioms center
#print axioms mixed
#print axioms denied
#print axioms allowed
#print axioms multiplier

end Opposite
