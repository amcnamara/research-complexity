import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HiddenGroups
open Finset

/-- Subtract the earlier blocks regardless of their total mass.
The signed test is twice the middle discrepancy less the endpoints. -/
theorem three (s : Finset ℕ) (x : ℕ → ℝ) (pick : ℕ → Prop)
    [DecidablePred pick] (a b c : ℝ)
    (mid : b = a + ∑ i ∈ s, if pick i then x i else 0)
    (last : c = a + ∑ i ∈ s, x i) :
    (∑ i ∈ s, if pick i then x i else -x i) = 2*b - a - c := by
  have h : (∑ i ∈ s, if pick i then x i else -x i) =
      ∑ i ∈ s, (2 * (if pick i then x i else 0) - x i) := by
    refine sum_congr rfl fun i _ => ?_
    by_cases hi : pick i <;> simp only [hi, ↓reduceIte] <;> ring
  rw [h, sum_sub_distrib, ← mul_sum, mid, last]
  ring

theorem threeCost (a b c : ℝ) :
    |2*b - a - c| ≤ 2*(|a| + |b| + |c|) := by
  apply abs_le.mpr
  constructor <;> linarith only [le_abs_self a, le_abs_self b, le_abs_self c,
    neg_le_abs a, neg_le_abs b, neg_le_abs c]

/-- Every missing tag pays its squared mass in its own group. -/
theorem holes (s t : Finset ℕ) (x : ℕ → ℝ) (v : ℝ) (hs : t ⊆ s)
    (zero : ∀ i ∈ t, x i = v) :
    (t.card : ℝ)*v^2 ≤ ∑ i ∈ s, (x i)^2 := by
  calc
    _ = ∑ _i ∈ t, v^2 := by rw [sum_const, nsmul_eq_mul]
    _ = ∑ i ∈ t, (x i)^2 := sum_congr rfl (fun i hi => by rw [zero i hi])
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg hs (fun i _ _ => sq_nonneg _)

/-- Counts of missing markers give both lower bounds after summing roots.
The parameter h represents the square root of the group size. -/
theorem aggregate (s : Finset ℕ) (u : ℕ → ℝ) (r h : ℝ)
    (roots : ∀ i ∈ s, 0 ≤ u i ∧ u i ≤ h)
    (nr : ∑ i ∈ s, (u i)^2 = r) :
    r ≤ (∑ i ∈ s, u i)^2 ∧ r ≤ h * ∑ i ∈ s, u i := by
  rw [← nr]
  constructor
  · rw [pow_two, mul_sum]
    refine sum_le_sum fun i hi => ?_
    have hs := single_le_sum (f := u) (fun j hj => (roots j hj).1) hi
    rw [pow_two]
    exact mul_le_mul_of_nonneg_right hs (roots i hi).1
  · rw [mul_sum]
    refine sum_le_sum fun i hi => ?_
    rw [pow_two]
    exact mul_le_mul_of_nonneg_right (roots i hi).2 (roots i hi).1

/-- Mix the two charges before paying a global implementation error. -/
theorem together (z a b X e : ℝ) (lo : 0 ≤ z) (hi : z ≤ 1)
    (h : (1-z)*a + z*b - e ≤ X) :
    min a b - e ≤ X := by
  have u := mul_le_mul_of_nonneg_left (min_le_left a b) (sub_nonneg.mpr hi)
  have v := mul_le_mul_of_nonneg_left (min_le_right a b) lo
  linarith only [h, u, v]

#print axioms three
#print axioms threeCost
#print axioms holes
#print axioms aggregate
#print axioms together
end HiddenGroups
