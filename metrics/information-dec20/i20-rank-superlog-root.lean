import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace RankNNRoot
open Finset

theorem tilt (p z : ℝ) :
    (p^2*(1-z))*(1-p^2*z) - (p*(1-p*z))^2 =
    -p^2*(1-p)^2*z := by ring

theorem contrast {ι : Type*} [Fintype ι] [DecidableEq ι]
    (a b : ι → ℝ) (d c : ℝ) (hb : ∑ j, b j = 0) :
    (∑ i, ∑ j, a i * b j * (if i = j then d else c)) =
    (d-c) * ∑ i, a i * b i := by
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  have h (j : ι) :
      a i * b j * (if i = j then d else c) =
      a i * c * b j + if i = j then (d-c) * (a i * b i) else 0 := by
    by_cases hij : i = j
    · subst j
      rw [if_pos rfl, if_pos rfl]
      ring
    · rw [if_neg hij, if_neg hij]
      ring
  simp_rw [h]
  rw [sum_add_distrib, ← mul_sum, hb, mul_zero, zero_add]
  simp

#print axioms tilt
#print axioms contrast
end RankNNRoot
