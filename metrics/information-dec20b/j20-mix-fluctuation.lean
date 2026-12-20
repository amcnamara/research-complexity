import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace PairFluctuation
open Finset

/-- Expected remaining entropy deficit plus the full transcript's deficit.
    A common initial label can be included in the expectations. -/
theorem recursiveBudget (d e : ℕ → ℝ) (nonneg : ∀ i, 0 ≤ e i)
    (step : ∀ i, d (i+1)+e i ≤ 2*d i) (k : ℕ) :
    d k + ∑ i ∈ range k, e i ≤ 2^k*d 0 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ, pow_succ]
    linarith [step k, sum_nonneg (s := range k) (fun i _ => nonneg i)]

/-- The decomposition for a crossed edge after fixing all group records. -/
theorem expand (x y m n u v : ℝ) :
    x*y = m*n + u*v + m*(y-n) + (x-m)*n + (x-m-u)*(y-n) + u*(y-n-v) := by ring

/-- An edge that survives a split has double weight in its child.
    Edges crossing two children disappear exactly. -/
theorem duplicate {ι : Type*} (s : Finset (ι × ι)) (x w : ι → ℝ)
    (a : ι × ι → ℝ) (hw : ∀ i, w i = 1 ∨ w i = -1) :
    (∑ p ∈ s, a p * (x p.1 * x p.2 + (w p.1*x p.1)*(w p.2*x p.2))) =
    ∑ p ∈ s, if w p.1 = w p.2 then 2*a p*x p.1*x p.2 else 0 := by
  apply sum_congr rfl
  intro p _
  rcases hw p.1 with h|h <;> rcases hw p.2 with g|g <;> norm_num [h, g] <;> ring

#print axioms recursiveBudget
#print axioms expand
#print axioms duplicate
end PairFluctuation
