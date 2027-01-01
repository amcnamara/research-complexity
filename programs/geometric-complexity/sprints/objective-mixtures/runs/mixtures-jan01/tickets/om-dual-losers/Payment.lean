import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LoserPayment
open Finset

/-- On one dual cone the sum over the negatively oriented words
lies below every individual word, including all tied words. -/
theorem inward {X : Type*} (s : Finset X) (g : X → ℝ)
    (inside : ∀ x ∈ s, g x ≤ 0) (outside : ∀ x ∉ s, 0 ≤ g x) :
    (∑ x ∈ s, g x) ≤ 0 ∧ ∀ y, (∑ x ∈ s, g x) ≤ g y := by
  classical
  have h := sum_nonpos inside
  refine ⟨h, fun y => ?_⟩
  by_cases hy : y ∈ s
  · have he : (∑ x ∈ s.erase y, g x) ≤ 0 :=
      sum_nonpos (fun i hi => inside i (mem_of_mem_erase hi))
    rw [← add_sum_erase s g hy]
    exact add_le_of_nonpos_right he
  · exact le_trans h (outside y hy)

/-- A forward operation on columns with nonnegative padding. -/
theorem aggregate {X : Type*} (s : Finset X) (g : X → ℝ)
    (m t r : ℝ) (hm : (s.card : ℝ) ≤ m) :
    0 ≤ m - s.card ∧
    (∑ i ∈ s, (g i+r*t)) + (m-s.card)*(r*t) =
      (∑ i ∈ s, g i) + m*r*t := by
  refine ⟨sub_nonneg.mpr hm, ?_⟩
  rw [sum_add_distrib, sum_const, nsmul_eq_mul]
  ring

/-- Adding the fixed lift slack to the single column. -/
theorem reversePayment (t u g M r : ℝ) :
    (r*t+u) + (M*t-(u-g)) = (r+M)*t+g := by ring

/-- Both the large and arbitrarily small shifts keep the actual gap. -/
theorem residual (t u M r : ℝ) (hM : M ≠ 0) :
    (r+M)*t-M*(t-u/M) = r*t+u := by
  have h : M*(u/M) = u := by rw [mul_div_cancel₀ _ hM]
  rw [mul_sub, h]
  ring

/-- If all charges are nonnegative on the tight masks but their
strictly positive mixture vanishes, they vanish separately. -/
theorem allTight {I : Type*} (s : Finset I) (p q : I → ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (hq : ∀ i ∈ s, 0 ≤ q i)
    (h : (∑ i ∈ s, p i * q i) ≤ 0) :
    ∀ i ∈ s, q i = 0 := by
  intro i hi
  have hnon : ∀ j ∈ s, 0 ≤ p j * q j :=
    fun j hj => mul_nonneg (hp j hj).le (hq j hj)
  have he : p i * q i ≤ 0 := le_trans (single_le_sum hnon hi) h
  exact le_antisymm (le_of_mul_le_mul_left (by simpa using he : p i * q i ≤ p i * 0)
    (hp i hi)) (hq i hi)

/-- The boundary column is forced to have multiplier at least one. -/
theorem forced (g m : ℝ) (hg : g < 0) (h : m*g ≤ g) : 1 ≤ m := by
  exact le_of_mul_le_mul_right (by linarith : 1*(-g) ≤ m*(-g)) (neg_pos.mpr hg)

/-- A centered signed variation gives its true pairing at every dilation. -/
theorem paired {I : Type*} (s : Finset I) (v t u : I → ℝ)
    (r : ℝ) (ht : (∑ i ∈ s, v i * t i) = 0)
    (hu : (∑ i ∈ s, v i * u i) < 0) :
    (∑ i ∈ s, v i * (r*t i + u i)) < 0 := by
  simp only [mul_add, sum_add_distrib]
  have he : (∑ i ∈ s, v i * (r*t i)) = r * ∑ i ∈ s, v i * t i := by
    rw [mul_sum]
    exact sum_congr rfl fun i _ => by ring
  rw [he, ht, mul_zero, zero_add]
  exact hu

#print axioms inward
#print axioms aggregate
#print axioms reversePayment
#print axioms residual
#print axioms allTight
#print axioms forced
#print axioms paired
end LoserPayment
