import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BalancedPairs

noncomputable def omission (a b x y : ℝ) := (1+a*x)*(1+b*y)/4
def localScore (a b x y : ℝ) := -(a*b)*(1+a*x+b*y)

theorem affineOnThree (a b x y : ℝ) (ha : a^2 = 1) (hb : b^2 = 1) :
    x*y - localScore a b x y = 4*a*b * omission a b x y := by
  unfold localScore omission
  calc
    _ = 4*a*b * ((1+a*x)*(1+b*y)/4) + (1-a^2*b^2)*x*y := by ring
    _ = _ := by rw [ha, hb]; ring

theorem jointLevel {ι : Type*} (s : Finset ι) (a b x y w : ι → ℝ)
    (ha : ∀ i ∈ s, a i ^ 2 = 1) (hb : ∀ i ∈ s, b i ^ 2 = 1)
    (h : ∀ i ∈ s, omission (a i) (b i) (x i) (y i) = 0) :
    (∑ i ∈ s, w i * (x i * y i)) =
      ∑ i ∈ s, w i * localScore (a i) (b i) (x i) (y i) := by
  apply Finset.sum_congr rfl
  intro i hi
  have hz := affineOnThree (a i) (b i) (x i) (y i) (ha i hi) (hb i hi)
  rw [h i hi, mul_zero] at hz
  rw [sub_eq_zero.mp hz]

theorem collisionComparison (r : ℕ) (z : ℝ) (h0 : 0 ≤ z) (h1 : z ≤ 1) :
    (1-z)^r ≤ (1-4*(1/3:ℝ)*(1-1/3)*z)^r := by
  apply pow_le_pow_left₀ (by linarith) (by linarith)

#print axioms affineOnThree
#print axioms jointLevel
#print axioms collisionComparison
end BalancedPairs
