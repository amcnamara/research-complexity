import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace AdaptiveProduct
open Finset

/-- Extend the feasible subsets to the full powerset and normalize. -/
theorem normalize {ι : Type*} (s : Finset ι) (L : ι → ℝ) (w : ℝ) :
    (∑ t ∈ s.powerset, ∏ i ∈ t, w * L i) / (1+w)^s.card =
      ∏ i ∈ s, ((1 + w*L i)/(1+w)) := by
  rw [prod_div_distrib, prod_const, prod_one_add]

noncomputable def factor (w u v : ℝ) : ℝ := (1+w*((u+v)/2))/(1+w)

theorem entry (w : ℝ) (h : 0 ≤ w) : factor w 1 1 = 1 := by
  unfold factor
  rw [show ((1:ℝ)+1)/2 = 1 by ring, mul_one]
  exact div_self (by linarith)

/-- Conditional on any earlier history, only this cell's pair of
post-entry likelihoods can change. -/
theorem fair (w b u v others : ℝ) :
    (others * factor w (u*(1+b)) (v*(1-b)) +
     others * factor w (u*(1-b)) (v*(1+b))) / 2 =
    others * factor w u v := by
  unfold factor
  ring

theorem absorb (h m : ℝ) (big : m/2 < h) : 3*m ≤ 6*h := by linarith

#print axioms normalize
#print axioms entry
#print axioms fair
#print axioms absorb
end AdaptiveProduct
