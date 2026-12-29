import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Data.Rat.Defs
import Mathlib.LinearAlgebra.Dual.Lemmas

/-! A local check of the short inclusion-exclusion test and the selected
stage of any small-step full path. -/
namespace GroupedPivot

def trunc (x : ℚ) : ℚ :=
  1 - (x-1) + 2*((x-1)*(x-2)/6) - 8*((x-1)*(x-2)*(x-4)/168)

theorem factor (x : ℚ) :
    trunc x = -(x-2)*(x-4)*(x-8)/21 := by
  unfold trunc
  ring

theorem cube (h : ℕ) :
    trunc (2^h) ≤ if h = 0 then 1 else 0 := by
  rw [factor]
  match h with
  | 0 | 1 | 2 => norm_num
  | j+3 =>
    have h : (8 : ℚ) ≤ 2^(j+3) := by
      have hp : (1 : ℚ) ≤ 2^j := one_le_pow₀ (by norm_num)
      rw [pow_add]
      linarith
    simp only [Nat.succ_ne_zero, if_false]
    exact div_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonpos_of_nonneg
        (mul_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)) (by linarith))
      (by norm_num)

/-- Short expectation bound with z = 2^(-dimension). -/
theorem moment (z : ℚ) (hz : 0 ≤ z) :
    1/4 ≤ 1-(1-z)+(1-z)*(1-2*z)/3-(1-z)*(1-2*z)*(1-4*z)/21 := by
  nlinarith [mul_nonneg (sq_nonneg z) hz]

theorem crossing (r d last x y z : ℕ) (before : r < 2*last)
    (step : 8*last ≤ 8*x+r) (after : 2*x ≤ r)
    (defect : r ≤ z+d) (total : z ≤ x+y) (small : 8*d ≤ r) :
    3*r ≤ 8*x ∧ 3*r ≤ 8*y := by omega

/-- Intersection with a graph is constant on a coset of D
once the specified agreement holds. -/
theorem coset {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] (G : V →ₗ[K] W) (x u : V) (y v : W)
    (agree : G u = v) : G (x+u) = y+v ↔ G x = y := by
  rw [map_add, agree, add_left_inj]

#print axioms factor
#print axioms cube
#print axioms moment
#print axioms crossing
#print axioms coset
end GroupedPivot
