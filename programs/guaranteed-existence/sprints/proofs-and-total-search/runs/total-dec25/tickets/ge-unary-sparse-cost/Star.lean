import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SparseStar
open Finset

def dropBit (x y : ℝ) := x*(1-y)

-- No assumption on the order of the cut, or even that its values are bits.
theorem telescope (x y z : ℕ → ℝ) (m : ℕ) :
    (∑ j ∈ range m, (dropBit (x j) (x (j+1)) - dropBit (y j) (z j)
        - dropBit (x (j+1)) (x j) + dropBit (y j) (z j))) = x 0 - x m := by
  induction m with
  | zero => simp
  | succ m ih => rw [sum_range_succ, ih]; unfold dropBit; ring

theorem nextPrice (n e : ℝ) (j : ℕ) (hn : 2 ≤ n)
    (he : e ≤ 1/2) (hj : 2*(j:ℝ) ≤ n) :
    (1:ℝ)/8 ≤ (n-e-j)/(2*n-j) := by
  rw [le_div_iff₀ (by linarith)]
  linarith

-- The price bound pays for both summands and all leaves on each port.
theorem peak {V : Type*} (s : Finset V) (charge : V → ℝ) (mass cap : ℝ)
    (identity : ∑ v ∈ s, charge v = mass) (adverse : ∀ v ∈ s, |charge v| ≤ cap) :
    mass ≤ s.card * cap := by
  calc
    mass ≤ ∑ v ∈ s, |charge v| := by
      rw [← identity]
      exact sum_le_sum (fun x _ => le_abs_self _)
    _ ≤ ∑ _v ∈ s, cap := sum_le_sum adverse
    _ = _ := by simp

#print axioms telescope
#print axioms nextPrice
#print axioms peak
end SparseStar
