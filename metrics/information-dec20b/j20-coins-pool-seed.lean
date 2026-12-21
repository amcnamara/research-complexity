import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace PoolSeed
open Finset

/-- Tally the inverse squared pool sizes against active sites. -/
theorem tally {ι ρ : Type} [Fintype ι] [Fintype ρ]
    (pay : ι → ρ → ℝ) (s : ρ → ℝ) (L : ℝ) (hL : 0 < L)
    (large : ∀ r, L ≤ s r)
    (charged : ∀ r, ∑ i, pay i r ≤ 1 / s r) :
    (∑ i, ∑ r, pay i r) ≤ ∑ _r : ρ, 1 / L := by
  rw [sum_comm]
  exact sum_le_sum fun r _ =>
    (charged r).trans (one_div_le_one_div_of_le hL (large r))

/-- Constants in the upper and lower experiments. -/
theorem constants :
    (1-3/64 : ℝ)^48 < 1/8 ∧
    (1/8 + 1/6 : ℝ) < 1/3 ∧
    (96/100 : ℝ)*(99/100)*(4/7) > 54/100 := by norm_num

/-- Exponential lower control on the promise gap allows a fixed TV loss. -/
theorem gap (p q e : ℝ) (lo : p ≤ 1/3) (hi : 2/3-e ≤ q) (small : e ≤ 1/24) :
    1/4 < q-p := by linarith

#print axioms tally
#print axioms constants
#print axioms gap
end PoolSeed
