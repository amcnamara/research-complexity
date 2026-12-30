import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

import Mathlib.Tactic.Ring

namespace ChangingFlags
open Finset

/-- Repeated mass plus the support drop pays the excess over
the other part of the base slack. No factor count is used. -/
theorem repeat_or_drop {ι : Type} [Fintype ι] (loss : ι → ℝ)
    (peak c drop p : ℝ) (hm : p ≤ ∑ i, loss i) (hp : peak ≤ c+drop) :
    p-c ≤ (∑ i, loss i)-peak+drop := by linarith

/-- Sum the steps with the actual consecutive heights. -/
theorem cumulative (J h : ℕ → ℝ) (p : ℝ) (m : ℕ)
    (ha : ∀ i < m, p ≤ J i + h i - h (i+1)) :
    (m:ℝ)*p ≤ ∑ i ∈ range m, J i + h 0 - h m := by
  induction m with
  | zero => simp
  | succ m ih =>
    have hh := ih fun i hi => ha i (Nat.lt.step hi)
    rw [sum_range_succ, Nat.cast_succ]
    linarith [ha m (Nat.lt_succ_self m)]

/-- Value of the signed free-pair score. -/
theorem group_score (a b : ℝ) :
    a*b-a*(a-1)/2-b*(b-1)/2 = (a+b-(a-b)^2)/2 := by ring

/-- Common height gain from keeping one optional outside variable. -/
theorem retained (s u k m : ℝ) (hs : 0 ≤ s) (hm : 0 ≤ m)
    (x : ℝ) (hx : x ≤ 1) :
    u + m*(k+x)*s ≤ (u + m*k*s)+m*s := by
  linarith [mul_le_mul_of_nonneg_left hx (mul_nonneg hm hs)]

/-- A unit contributes at most half to the other coupled height,
and it cannot contribute anything at an integral endpoint. -/
theorem half (y l : ℝ) (h : l ≤ y) (k : l ≤ 1-y) :
    l ≤ 1/2 ∧ ((y=0 ∨ y=1) → l ≤ 0) := by
  refine ⟨by linarith, ?_⟩
  rintro (e|e) <;> linarith

#print axioms repeat_or_drop
#print axioms cumulative
#print axioms group_score
#print axioms retained
#print axioms half
end ChangingFlags
