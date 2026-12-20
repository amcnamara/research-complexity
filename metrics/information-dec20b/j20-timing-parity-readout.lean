import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ParityReadout

/-- Homogeneous count polynomial, before dividing by 320 * 9^2 * 3^2.
The four terms are the four permitted clean words. -/
def block {R : Type*} [CommSemiring R] (x y : R) : R :=
  62  * (5*x+4*y)^2 * (2*x+y)^2   * x^2 +
  125 * (5*x+4*y)^2 * (x+2*y)^2   * y^2 +
  8   * (4*x+5*y)^2 * (2*x+y)^2   * y^2 +
  125 * (4*x+5*y)^2 * (x+2*y)^2   * x^2

theorem reflect {R : Type*} [CommSemiring R] (x y : R) :
    block x y = block y x := by
  unfold block
  ring

/-- Two paired products have the same recorded signal whatever the
choice in the rest of the blocks. -/
theorem erase {R : Type*} [CommSemiring R] (x y r : R) :
    block x y * r = block y x * r := by
  rw [reflect x y]

/-- Numerator of the one-bit binary inverse against each clean input.
The variables x and y are the two possible output monomials. -/
theorem column (p x y : ℝ) :
    let a := (1-p)*x-p*y
    let b := (1-p)*y-p*x
    ((1-p)*a+p*b, p*a+(1-p)*b) = ((1-2*p)*x, (1-2*p)*y) := by
  dsimp
  apply Prod.ext <;> dsimp <;> ring

theorem weighted (q : ℝ) (hq : 0 ≤ q) :
    (1+q)^2 * (1-2*q) ≤ 1 ∧ (1+2*q)*(1-2*q) ≤ 1 := by
  constructor
  · nlinarith [sq_nonneg q, mul_nonneg (sq_nonneg q) hq]
  · nlinarith [sq_nonneg q]

/-- Matching failure ratio for two successive even sizes. -/
theorem matching_step (N k p p' : ℝ) (hp : 0 ≤ p)
    (hk : 0 < N-k-1) (h : k+1 ≤ N-k-1)
    (hr : (N-k-1)*p' = (k+1)*p) : p' ≤ p := by
  apply le_of_mul_le_mul_left _ hk
  rw [hr]
  exact mul_le_mul_of_nonneg_right h hp

#print axioms reflect
#print axioms erase
#print axioms column
#print axioms weighted
#print axioms matching_step
end ParityReadout
