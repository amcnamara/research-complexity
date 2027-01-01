import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SwitchSquares
open Finset

theorem reflected (n y : ℝ) : y^2+n*((n-y)-y) = (n-y)^2 := by ring

theorem shift (x u t h : ℝ) : (t+h*x-u)^2 =
    (t-u)^2+2*h*(t-u)*x+h^2*x^2 := by ring

theorem row (x u d : ℝ) (h : d ≤ (x-u)^2) :
    0 ≤ x^2-2*u*x+u^2-d ∧ (x-u)^2 = d+(x^2-2*u*x+u^2-d) :=
  ⟨by linarith, by ring⟩

theorem single (x v u s : ℝ) :
    (x+s*v-u)^2+(x-s*v-u)^2-2*(x-u)^2 = 2*s^2*v^2 := by ring

theorem common {k : ℕ} (x v u : Fin k → ℝ) (s : ℝ) :
    (∑ i, (x i+s*v i-u i)^2) + (∑ i, (x i-s*v i-u i)^2)
      - 2*(∑ i, (x i-u i)^2) = 2*s^2*∑ i, (v i)^2 := by
  rw [mul_sum, mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
  exact sum_congr rfl fun i _ => single _ _ _ _

#print axioms reflected
#print axioms shift
#print axioms row
#print axioms single
#print axioms common
end SwitchSquares
