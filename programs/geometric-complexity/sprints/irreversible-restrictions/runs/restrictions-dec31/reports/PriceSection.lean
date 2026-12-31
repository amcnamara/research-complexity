import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceSection
open Finset
variable {I : Type*} [Fintype I]

-- Translation by a point of the kernel preserves the payload, while
-- reversing the product of two different signs.
theorem offAxis (e : Equiv.Perm I) (row col bit : I → ℝ)
    (fixed : ∀ x, bit (e x) = bit x)
    (flip : ∀ x, row (e x) * col (e x) = -(row x * col x)) :
    ∑ x, row x * col x * bit x = 0 := by
  let f := fun x => row x * col x * bit x
  have he : ∑ x, f (e x) = -∑ x, f x := by
    rw [← sum_neg_distrib]
    apply sum_congr rfl
    intro x _
    dsimp [f]
    rw [flip x, fixed x, neg_mul]
  rw [Equiv.sum_comp e f] at he
  change ∑ x, f x = 0
  linarith

-- The diagonal reads the sum of the payload with a known scale.
theorem onAxis (row bit : I → ℝ) (sq : ∀ i, row i * row i = 1)
    (c v : ℝ) (hc : c ≠ 0) (size : ∑ x, bit x = c * v) :
    (∑ x, row x * row x * bit x) / c = v := by
  simp_rw [sq, one_mul]
  rw [size]
  exact mul_div_cancel_left₀ v hc

def error (u v w : ℤ) : ℤ := u*v-2*u*w-2*v*w+3*w

-- Only use this penalty once the two inputs have been forced into {0,1}.
theorem productPenalty (u v w : ℤ)
    (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1) (hw : w = 0 ∨ w = 1) :
    0 ≤ error u v w ∧ (error u v w = 0 ↔ w = u * v) := by
  rcases hu with rfl|rfl <;> rcases hv with rfl|rfl <;>
    rcases hw with rfl|rfl <;> decide

-- A failed earlier check must dominate a possibly negative later penalty.
theorem stage (a b C : ℤ) (ha : 1 ≤ a) (hc : 0 ≤ C) (hb : -C ≤ b) :
    1 ≤ (1+C)*a+b := by
  nlinarith [mul_nonneg hc (sub_nonneg.mpr ha)]

-- Once the combined integer penalty is positive, bound the entire price.
theorem prioritize (bad rest : ℤ) (p q : ℝ) (hb : 1 ≤ bad) (hr : 0 ≤ rest)
    (hq : 0 < q) (hp : p < q) : p - q * ((bad + rest : ℤ) : ℝ) < 0 := by
  have h : (1 : ℝ) ≤ ((bad + rest : ℤ) : ℝ) := by exact_mod_cast (show 1 ≤ bad + rest by omega)
  linarith [mul_le_mul_of_nonneg_left h hq.le]

theorem score (a v : ℝ) :
    -v^2+2*a*v-a^2 = -(v-a)^2 := by ring

theorem detect (a v : ℝ) (hne : a ≠ v) : -v^2+2*a*v-a^2 < 0 := by
  rw [score]
  exact neg_neg_of_pos (sq_pos_of_ne_zero (sub_ne_zero.mpr (Ne.symm hne)))

theorem hide (x e : ℝ) (lo : -e < x) (hi : x < e) :
    max (x-e) 0 = 0 ∧ max (-x-e) 0 = 0 := by
  constructor <;> apply max_eq_right <;> linarith

theorem identity (x : ℝ) : max x 0 - max (-x) 0 = x := by
  rcases le_total x 0 with hx|hx
  · rw [max_eq_right hx, max_eq_left (neg_nonneg.mpr hx), zero_sub, neg_neg]
  · rw [max_eq_left hx, max_eq_right (neg_nonpos.mpr hx), sub_zero]

#print axioms offAxis
#print axioms onAxis
#print axioms productPenalty
#print axioms stage
#print axioms prioritize
#print axioms score
#print axioms detect
#print axioms hide
#print axioms identity
end PriceSection
