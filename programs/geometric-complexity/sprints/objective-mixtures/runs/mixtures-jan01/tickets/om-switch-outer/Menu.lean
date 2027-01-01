import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Selected steps of the direction-family obstruction. -/
namespace SwitchOuter
open Finset

/-- One normalized coordinate in a common first round, after division by
    the two positive first scales. The allowed residual size is a. -/
theorem diameter (x y q v a : ℝ) (hq : 1 ≤ q)
    (hx : |q*x-v| ≤ a) (hy : |q*y-v| ≤ a) : |x-y| ≤ 2*a := by
  have b : |q*(x-y)| ≤ 2*a := by
    rw [show q*(x-y) = (q*x-v)-(q*y-v) by ring]
    exact (abs_sub _ _).trans (by linarith)
  rw [abs_mul, abs_of_nonneg (show 0 ≤ q by linarith)] at b
  nlinarith [abs_nonneg (x-y)]

/-- Apply on the unit-infinity section of one vertex cone. The marked
    pairing is on y, the true mixture is scale times x. -/
theorem tight_mean {d : ℕ} (x y u : Fin d → ℝ) (scale a : ℝ)
    (hs : 0 ≤ scale) (hb : scale ≤ 1) (ha : 0 ≤ a)
    (hn : ∑ i, |u i| = 1) (h : ∀ i, |x i-y i| ≤ 2*a)
    (mark : ∑ i, y i * u i < 0) :
    scale * (∑ i, x i * u i) ≤ 2*a := by
  have h₁ : ∑ i, x i * u i ≤ ∑ i, (y i * u i + 2*a * |u i|) := by
    apply sum_le_sum
    intro i _
    have z := (le_abs_self ((x i-y i)*u i))
    rw [abs_mul] at z
    linarith [mul_le_mul_of_nonneg_right (h i) (abs_nonneg (u i))]
  rw [sum_add_distrib, ← mul_sum, hn] at h₁
  exact (mul_le_mul_of_nonneg_left (show ∑ i, x i * u i ≤ 2*a by linarith)
    hs).trans (by nlinarith)

/-- With the swapped pair held fixed, write D for the row differences
    against the remaining outside labels. A first swap controls the mean,
    a second swap controls the centered part. -/
theorem exchanges {J : Type*} [Fintype J] (p D : J → ℝ)
    (hp : ∀ i, 0 ≤ p i) (mass : ∑ i, p i = 1) :
    ∑ i, p i * |D i| ≤ |∑ i, p i*D i| +
      ∑ i, p i * ∑ j, p j * |D i-D j| := by
  let μ := ∑ i, p i * D i
  have aux (i : J) : |D i| ≤ |μ| + ∑ j, p j * |D i-D j| := by
    have ctrl : |D i-μ| ≤ ∑ j, p j * |D i-D j| := by
      apply abs_le.mpr
      have eq : D i-μ = ∑ j, p j * (D i-D j) := by
        simp only [mul_sub, sum_sub_distrib, ← sum_mul, mass, one_mul, μ]
      rw [eq]
      constructor
      · rw [← sum_neg_distrib]
        apply sum_le_sum
        intro j _
        rw [← mul_neg]
        exact mul_le_mul_of_nonneg_left (neg_abs_le _) (hp j)
      · exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (le_abs_self _) (hp j)
    have t := abs_add_le μ (D i-μ)
    rw [add_sub_cancel] at t
    exact t.trans (by linarith)
  have h : ∑ i, p i * |D i| ≤
      ∑ i, p i * (|μ| + ∑ j, p j * |D i-D j|) :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (aux i) (hp i)
  simp only [mul_add, sum_add_distrib, ← sum_mul, mass, one_mul] at h
  exact h

/-- The quantitative gap to use after averaging the disjoint and
    one-hit layers, with r ≥ 3 and C ≥ 1032d. -/
theorem gap (d C m₀ m₁ m₂ : ℝ) (hd : 0 < d) (hc : 1032*d ≤ C)
    (hn : 0 ≤ m₁ + m₂) (hm : 0 ≤ m₂)
    (inv : 1 ≤ 43*d*(m₀+m₁+m₂)) (near : C*(m₁+m₂) ≤ 4) :
    1 ≤ 172*d*(m₀/2-m₁) := by
  have h := mul_le_mul_of_nonneg_right hc hn
  nlinarith [mul_nonneg hd.le hm]

#print axioms diameter
#print axioms tight_mean
#print axioms exchanges
#print axioms gap
end SwitchOuter
