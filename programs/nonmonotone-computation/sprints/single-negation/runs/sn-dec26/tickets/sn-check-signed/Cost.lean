import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- The index type I is the merged support. For a choice o, wide o lists
   the columns of excessive width whose raw parts have survived.
   The hypothesis at each choice is the interpolation inequality for
   the residual polynomial. No global bound on a coefficient is needed. -/
namespace SignedCost
open Finset

variable {I : Type*}

def capped (c : I → ℝ) (i : I) := min 1 |c i|

theorem localCost (c : I → ℝ) (s : Finset I) (value : ℝ)
    (lo : 1 - ∑ i ∈ s, |c i| ≤ value)
    (hi : value ≤ 3/2 * (1/3 + ∑ i ∈ s, |c i|)) :
    1/12 ≤ ∑ i ∈ s, capped c i := by
  by_cases big : ∃ i ∈ s, 1 ≤ |c i|
  · obtain ⟨i,hi,hc⟩ := big
    have hs : capped c i ≤ ∑ j ∈ s, capped c j :=
      single_le_sum (f := capped c) (fun j _ =>
        le_min (by norm_num) (abs_nonneg (c j))) hi
    rw [capped, min_eq_left hc] at hs
    linarith
  · have eq : ∑ i ∈ s, capped c i = ∑ i ∈ s, |c i| := by
      refine sum_congr rfl ?_
      exact fun i hi => min_eq_right (le_of_not_ge fun h => big ⟨i, hi, h⟩)
    rw [eq]
    linarith

variable {Ω : Type*} [Fintype I] [Fintype Ω] [Nonempty Ω]

open scoped Classical in
theorem bothPrices (c : I → ℝ) (wide : Ω → Finset I) (r : ℝ)
    (survive : ∀ i, (∑ o, if i ∈ wide o then (1:ℝ) else 0) ≤ (Fintype.card Ω:ℝ) * r)
    (interpolate : ∀ o, ∃ x : ℝ, 1 - ∑ i ∈ wide o, |c i| ≤ x ∧
      x ≤ 3/2 * (1/3 + ∑ i ∈ wide o, |c i|)) :
    1/12 ≤ r * ∑ i, capped c i ∧
      (∑ i, capped c i) ≤ min (Fintype.card I : ℝ) (∑ i, |c i|) := by
  constructor
  · have localBound (o : Ω) : 1/12 ≤ ∑ i ∈ wide o, capped c i := by
      obtain ⟨v,l,h⟩ := interpolate o
      exact localCost c (wide o) v l h
    have pos : (0:ℝ) < Fintype.card Ω := by positivity
    apply le_of_mul_le_mul_left _ pos
    calc
      _ = ∑ _o : Ω, (1/12:ℝ) := by simp
      _ ≤ ∑ o, ∑ i ∈ wide o, capped c i := sum_le_sum (fun o _ => localBound o)
      _ = ∑ o, ∑ i, (if i ∈ wide o then (1:ℝ) else 0) * capped c i := by
        apply sum_congr rfl
        intro o _
        simp [ite_mul, ← Finset.sum_filter]
      _ = ∑ i, (∑ o, if i ∈ wide o then (1:ℝ) else 0) * capped c i := by
        rw [sum_comm]
        simp only [sum_mul]
      _ ≤ ∑ i, ((Fintype.card Ω:ℝ) * r) * capped c i := by
        exact sum_le_sum (fun i _ => mul_le_mul_of_nonneg_right (survive i)
          (le_min (by norm_num) (abs_nonneg _)))
      _ = _ := by rw [← mul_sum, mul_assoc]
  · refine le_min ?_ (sum_le_sum fun i _ => min_le_right _ _)
    simpa using (sum_le_sum (s := (univ : Finset I)) (f := capped c)
      (g := fun _ => (1 : ℝ)) (fun i _ => min_le_left _ _))

#print axioms localCost
#print axioms bothPrices
end SignedCost
