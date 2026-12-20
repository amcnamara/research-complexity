import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace PriorLift

/-- An overlap list indexed by positive ranks has a profitable level.
Sorting is needed only when using the returned rank as the size of a
superlevel set in the permutation argument. -/
theorem rank {ι : Type} [Fintype ι] [Nonempty ι]
    (a r : ι → ℝ) (h : ∀ i, 0 < r i) :
    ∃ k, (∑ i, a i) ≤ r k * a k * (∑ i, 1 / r i) := by
  classical
  obtain ⟨k, _, hk⟩ := Finset.exists_max_image Finset.univ
    (fun i => r i * a i) Finset.univ_nonempty
  refine ⟨k, ?_⟩
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  rw [← mul_div_assoc, mul_one, le_div_iff₀ (h i), mul_comm]
  exact hk i hi

/-- At a contact between H and f up to a constant, evaluate f
a distance u in the opposite direction to the desired type. -/
theorem contact {u center away target hc ha : ℝ}
    (hu : 0 < u)
    (concave : away + u * target ≤ (1 + u) * center)
    (maximal : ha - away ≤ hc - center) :
    target - center ≤ (hc - ha) / u := by
  rw [le_div_iff₀ hu]
  nlinarith

/-- An independent decoder guess of probability p can only add
further overlap on failures. -/
theorem guess {p a b c : ℝ} (hp : 0 ≤ p) (h1 : p ≤ 1)
    (hb : 0 ≤ b) (hit : p * a ≤ c) :
    p * min a b ≤ min c b := by
  exact le_min ((mul_le_mul_of_nonneg_left (min_le_left a b) hp).trans hit)
    ((mul_le_mul_of_nonneg_left (min_le_right a b) hp).trans (mul_le_of_le_one_left hb h1))

#print axioms rank
#print axioms contact
#print axioms guess
end PriorLift
