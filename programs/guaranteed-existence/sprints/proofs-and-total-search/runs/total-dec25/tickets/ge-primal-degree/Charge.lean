import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DegreeCharge
open Finset
variable {V : Type*}

/-- Group surviving restrictions according to the exact endpoint set S.
Outside that set, u S prescribed additional labels must enter the block.
The two hypotheses are probability and cost bounds for a whole class of
restrictions. There is no independence assumption on the label draws. -/
theorem discount (P : Finset V) {q : ℕ} (pairs : P.card = 2*q)
    (u : Finset V → ℕ) (mass hit : Finset V → ℝ) {p B : ℝ}
    (hp : 0 ≤ p) (hb : 1 ≤ B) (tiny : 64*B*p ≤ 1)
    (cost : ∀ s ∈ P.powerset, mass s ≤ hit s * (B^s.card * 2^(u s)))
    (tail : ∀ s ∈ P.powerset, 2^q * hit s ≤ 2^s.card * p^(s.card+u s)) :
    ∑ s ∈ P.powerset, mass s ≤ ((1089:ℝ)/2048)^q := by
  have hB : 0 < B := by linarith
  have ht : 2*p ≤ 1 := by nlinarith [mul_le_mul_of_nonneg_right hb hp]
  apply le_of_mul_le_mul_left _ (show 0 < (2:ℝ)^q by positivity)
  rw [mul_sum]
  calc
    _ ≤ ∑ s ∈ P.powerset, (2*B*p)^s.card := by
      refine sum_le_sum ?_
      intro s hs
      calc
        _ ≤ 2^q * (hit s * (B^s.card * 2^(u s))) :=
            mul_le_mul_of_nonneg_left (cost s hs) (by positivity)
        _ ≤ (2^s.card * p^(s.card+u s)) * (B^s.card * 2^(u s)) := by
            rw [← mul_assoc]
            exact mul_le_mul_of_nonneg_right (tail s hs) (by positivity)
        _ = (2*B*p)^s.card * (2*p)^(u s) := by
            simp only [pow_add, mul_pow]
            ring
        _ ≤ _ := mul_le_of_le_one_right (by positivity)
            (pow_le_one₀ (by positivity) ht)
    _ = (1 + 2*B*p)^P.card := by
      simpa using (prod_one_add (f := fun _ : V => 2*B*p) P).symm
    _ ≤ ((33:ℝ)/32)^(2*q) := by
      rw [pairs]
      exact pow_le_pow_left₀ (by positivity) (by linarith) _
    _ = _ := by
      rw [pow_mul, ← mul_pow]
      norm_num

#print axioms discount
end DegreeCharge
