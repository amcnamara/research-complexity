import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The indices B and W stand for blocks and tensor basis vectors.
weights are squared coefficients. inc j i indicates nonconstant dependence
of vector j on block i. The three readings a, c, d in that block are the
constant-part energy, cross term and remaining energy for g + 1/8.
-/
namespace CliqueCut
open Finset

variable {B W : Type*} [Fintype B] [Fintype W]

theorem touched (weights : W → ℝ) (inc : W → B → ℝ) (t : ℝ)
    (pos : ∀ j, 0 ≤ weights j) (support : ∀ j, ∑ i, inc j i ≤ t) :
    (∑ i, ∑ j, weights j * inc j i) ≤ t * ∑ j, weights j := by
  rw [sum_comm, mul_sum]
  apply sum_le_sum
  intro j _
  rw [← mul_sum, mul_comm t]
  exact mul_le_mul_of_nonneg_left (support j) (pos j)

theorem block (a c d norm mass m : ℝ)
    (young : 0 ≤ a - 128*c + 4096*d)
    (mean : a ≤ (3/25)*norm) (rest : d ≤ m^2 * mass) :
    a + 2*c + d ≤ (39/320)*norm + 65*m^2*mass := by
  linarith

/-- Strict failure of localization even after an additive 1/1024 shift.
    The tensor basis, one-block mean and local PSD hypotheses are inputs. -/
theorem localize (weights : W → ℝ) (inc : W → B → ℝ) (t m ξ : ℝ)
    (a c d : B → ℝ)
    (pos : ∀ j, 0 ≤ weights j) (nonzero : 0 < ∑ j, weights j)
    (support : ∀ j, ∑ i, inc j i ≤ t)
    (young : ∀ i, 0 ≤ a i - 128*c i + 4096*d i)
    (mean : ∀ i, a i ≤ (3/25) * ∑ j, weights j)
    (rest : ∀ i, d i ≤ m^2 * ∑ j, weights j * inc j i)
    (cost : 65536*m^2*t ≤ (Fintype.card B : ℝ))
    (many : 0 < (Fintype.card B : ℝ)) (small : ξ ≤ 1/1024) :
    (∑ i, (a i + 2*c i + d i)) +
        (ξ - 1/8) * (Fintype.card B : ℝ) * (∑ j, weights j) < 0 := by
  have each := sum_le_sum (s := (univ : Finset B))
    (fun i _ => block _ _ _ _ _ _ (young i) (mean i) (rest i))
  conv_rhs at each => rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_sum]
  have used := mul_le_mul_of_nonneg_left (touched weights inc t pos support)
    (show (0:ℝ) ≤ 65*m^2 by linarith [sq_nonneg m])
  have budget := mul_le_mul_of_nonneg_right cost nonzero.le
  have total := mul_pos many nonzero
  have err := mul_le_mul_of_nonneg_right small total.le
  linarith

#print axioms touched
#print axioms block
#print axioms localize
end CliqueCut
