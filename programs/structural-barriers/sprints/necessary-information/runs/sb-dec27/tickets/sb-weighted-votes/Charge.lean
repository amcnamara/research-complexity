import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/-! The two weighted intersection estimates in repair.md.
    The functions a,b,f i,g j are indicators in the application.
    u and v are weights restricted to the respective question, with
    index types already restricted. Errors are one on missed heavy
    pairs and zero elsewhere. -/

namespace WeightedVotes

open Finset

variable {X I J : Type} [Fintype X] [Fintype I] [Fintype J]

def joint (p a b : X → ℝ) : ℝ := ∑ x, p x * (a x * b x)

def cover (u : I → ℝ) (f : I → X → ℝ) (x : X) : ℝ := ∑ i, u i * f i x

theorem expand (p a : X → ℝ) (u : I → ℝ) (f : I → X → ℝ) :
    joint p a (cover u f) = ∑ i, u i * joint p a (f i) := by
  simp only [joint, cover, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro x _
  ac_rfl

theorem flip (p a b : X → ℝ) : joint p a b = joint p b a := by
  apply sum_congr rfl
  intro x _
  rw [mul_comm (a x)]

theorem right_bound (p a b : X → ℝ) (hp : ∀ x, 0 ≤ p x) (ha : ∀ x, 0 ≤ a x)
    (v : J → ℝ) (g : J → X → ℝ) (cov : ∀ x, b x ≤ cover v g x) :
    joint p a b ≤ ∑ j, v j * joint p a (g j) := by
  rw [← expand]
  apply sum_le_sum
  intro x _
  exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (cov x) (ha x)) (hp x)

theorem row_charge (p a b : X → ℝ) (hp : ∀ x, 0 ≤ p x) (ha : ∀ x, 0 ≤ a x)
    (v : J → ℝ) (g : J → X → ℝ) (hv : ∀ j, 0 ≤ v j)
    (cov : ∀ x, b x ≤ cover v g x) (τ : ℝ) (err : J → ℝ)
    (cap : ∀ j, joint p a (g j) ≤ τ + err j) :
    joint p a b ≤ (∑ j, v j) * τ + ∑ j, v j * err j := by
  calc
    joint p a b ≤ ∑ j, v j * joint p a (g j) := right_bound p a b hp ha v g cov
    _ ≤ ∑ j, v j * (τ + err j) :=
      sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (cap j) (hv j)
    _ = _ := by simp only [mul_add, sum_add_distrib, sum_mul]

theorem pair_charge (p a b : X → ℝ) (hp : ∀ x, 0 ≤ p x) (hb : ∀ x, 0 ≤ b x)
    (u : I → ℝ) (f : I → X → ℝ) (hu : ∀ i, 0 ≤ u i) (hf : ∀ i x, 0 ≤ f i x)
    (covA : ∀ x, a x ≤ cover u f x)
    (v : J → ℝ) (g : J → X → ℝ) (hv : ∀ j, 0 ≤ v j)
    (covB : ∀ x, b x ≤ cover v g x) (τ : ℝ) (err : I → J → ℝ)
    (cap : ∀ i j, joint p (f i) (g j) ≤ τ + err i j) :
    joint p a b ≤ (∑ i, u i) * ((∑ j, v j) * τ) + ∑ i, u i * ∑ j, v j * err i j := by
  calc
    joint p a b = joint p b a := flip p a b
    _ ≤ ∑ i, u i * joint p b (f i) := right_bound p b a hp hb u f covA
    _ ≤ ∑ i, u i * ((∑ j, v j) * τ + ∑ j, v j * err i j) := by
      apply sum_le_sum
      intro i _
      apply mul_le_mul_of_nonneg_left _ (hu i)
      rw [flip p b]
      exact row_charge p (f i) b hp (hf i) v g hv covB τ (err i) (cap i)
    _ = _ := by simp only [mul_add, sum_add_distrib, sum_mul]

#print axioms row_charge
#print axioms pair_charge

end WeightedVotes
