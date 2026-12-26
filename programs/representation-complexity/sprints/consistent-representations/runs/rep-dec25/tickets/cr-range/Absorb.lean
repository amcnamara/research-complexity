import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! A signed transfer on two real coordinates. All updates and coefficients
    are local. A constant positive product is restored by singleton scaling. -/

namespace Absorb

theorem loss (a b c d x y : ℝ) :
    x^2+y^2 - ((a*x+b*y)^2+(c*x+d*y)^2) =
    (1-(a^2+b^2+c^2+d^2)) * (x^2+y^2) +
      (a*y-b*x)^2 + (c*y-d*x)^2 := by
  ring

theorem one_product (n : ℕ) (x y costs : ℕ → ℝ)
    (init : x 0 = 1) (init' : y 0 = 1)
    (step : ∀ t < n, costs t =
        x t^2+y t^2 - (x (t+1)^2 + y (t+1)^2)) :
    (1+x n)^2+(1+y n)^2+(∑ t ∈ Finset.range n, costs t) =
    4 + 2*(x n+y n) := by
  have h : (∑ t ∈ Finset.range n, costs t) =
      ∑ t ∈ Finset.range n, ((x (t+1)^2 + y (t+1)^2) - (x t^2+y t^2)) * (-1) := by
    apply Finset.sum_congr rfl
    intro t ht
    rw [step t (Finset.mem_range.mp ht)]
    ring
  rw [h, ← Finset.sum_mul, Finset.sum_range_sub (fun j => x j^2+y j^2), init, init']
  ring

/-- The n absorptions spend exactly one copy of the reserved product.
    Here raw t is the source with the last t sites replaced. -/
theorem account (n : ℕ) (raw Z : ℕ → ℝ) (A : ℝ)
    (paid : ∀ t < n, A * Z t =
      4*A + 4*n*(raw (t+1)-raw t)) :
    A * (∑ t ∈ Finset.range n, Z t) = 4*n*(A + raw n-raw 0) := by
  rw [Finset.mul_sum]
  have h := Finset.sum_congr (s₁ := Finset.range n) rfl
    (fun t ht => paid t (Finset.mem_range.mp ht))
  rw [h, Finset.sum_add_distrib, Finset.sum_const, Finset.card_range,
      nsmul_eq_mul, ← Finset.mul_sum, Finset.sum_range_sub]
  ring

theorem restart (a b c d : ℝ) :
    (a*c-b*d)^2+(a*d+b*c)^2=(a^2+b^2)*(c^2+d^2) := by
  ring

#print axioms loss
#print axioms one_product
#print axioms account
#print axioms restart

end Absorb
