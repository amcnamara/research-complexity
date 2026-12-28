import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace TiltedMasks
open Finset
variable {U I : Type*} [Fintype U] [Fintype I] [DecidableEq I]

/- Hold all later words fixed. Centering on fibers of the observed first row
   removes the change of density for every projected joint event. -/
theorem projection (mass sign : U → ℝ) (obs : U → I) (u : ℝ) (f : I → ℝ)
    (center : ∀ i, (∑ a, if obs a = i then mass a * sign a else 0) = 0) :
    ∑ a, mass a * (1 + sign a * u) * f (obs a) =
      ∑ a, mass a * f (obs a) := by
  have cent : (∑ a, mass a * sign a * f (obs a)) = 0 := by
    have c : (∑ i, (∑ a, if obs a = i then mass a * sign a else 0) * f i) = 0 := by
      simp [center]
    simp only [sum_mul] at c
    rw [sum_comm] at c
    simpa [ite_mul] using c
  apply sub_eq_zero.mp
  rw [← sum_sub_distrib]
  calc
    _ = (∑ a, mass a * sign a * f (obs a)) * u := by
      rw [sum_mul]
      exact sum_congr rfl (fun _ _ => by ring)
    _ = 0 := by rw [cent, zero_mul]

/- In the one-vote deficit case the event fails exactly when every
   nonfull row is empty, ignoring intersections. -/
theorem lastVote (eMinus ePlus rest : ℝ) :
    ((1-ePlus*rest) - (1-eMinus*rest))/2 = ((eMinus-ePlus)/2)*rest := by
  ring

/- Comparing gaps, the error is paid only under the original law. -/
theorem overlap (mass tilt actual ideal collision : U → ℝ)
    (hm : ∀ a, 0 ≤ mass a) (ht : ∀ a, |tilt a| ≤ 1)
    (hc : ∀ a, |actual a - ideal a| ≤ collision a) :
    |(∑ a, mass a * tilt a * actual a) - (∑ a, mass a * tilt a * ideal a)| ≤
      ∑ a, mass a * collision a := by
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro a _
  rw [← mul_sub, abs_mul, abs_mul, abs_of_nonneg (hm a), mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (hm a)
  exact (mul_le_of_le_one_left (abs_nonneg _) (ht a)).trans (hc a)

#print axioms projection
#print axioms lastVote
#print axioms overlap
end TiltedMasks
