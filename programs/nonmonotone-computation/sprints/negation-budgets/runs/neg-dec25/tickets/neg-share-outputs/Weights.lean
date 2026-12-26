import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
The two grouped calculations in (14), with arbitrary real weights.
The out-neighbor contribution uses both orders of each pair of losers.
The tournament partition into cyclic triples and triples with a local
winner is a separate combinatorial input.
-/
noncomputable section
namespace Grouped
open Finset
variable {V : Type*} [DecidableEq V]
variable (A : Finset V) (p : V → ℝ)

def pairs : ℝ :=
  (∑ i ∈ A, p i ^ 2) * (∑ j ∈ A, p j) - ∑ i ∈ A, p i ^ 3

theorem pair_count :
    (∑ i ∈ A, ∑ j ∈ A.erase i, p i ^ 2 * p j) = pairs A p := by
  unfold pairs
  rw [sum_mul, ← sum_sub_distrib]
  refine sum_congr rfl fun i hi => ?_
  rw [← mul_sum, ← add_sum_erase A p hi]
  ring

theorem all_count :
    (∑ i ∈ A, ∑ j ∈ A.erase i, ∑ _k ∈ (A.erase i).erase j, p i ^ 2 * p j) =
      ((A.card : ℝ) - 2) * pairs A p := by
  rw [← pair_count, mul_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [mul_sum]
  refine sum_congr rfl fun j hj => ?_
  rw [sum_const, nsmul_eq_mul, card_erase_of_mem hj,
      Nat.cast_sub (Nat.succ_le_of_lt (card_pos.mpr ⟨j, hj⟩)),
      card_erase_of_mem hi, Nat.cast_sub (Nat.succ_le_of_lt (card_pos.mpr ⟨i, hi⟩))]
  push_cast
  ring

def half (x y z : ℝ) := x^2*y + x*y^2 + y^2*z

theorem both (x y z : ℝ) :
    half x y z + half x z y = x^2*(y+z) + y^2*(x+z) + z^2*(x+y) := by
  unfold half
  ring

theorem winner_count (x : ℝ) :
    (∑ i ∈ A, ∑ j ∈ A.erase i, half x (p i) (p j)) =
      ((A.card : ℝ) - 1) * (x^2*(∑ i ∈ A, p i) + x*(∑ i ∈ A, p i ^ 2)) +
      pairs A p := by
  rw [← pair_count, mul_sum, mul_sum, ← sum_add_distrib, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun i hi => ?_
  simp only [half, sum_add_distrib, sum_const, nsmul_eq_mul,
      card_erase_of_mem hi, Nat.cast_sub (Nat.succ_le_of_lt (card_pos.mpr ⟨i, hi⟩)),
      Nat.cast_one]
  ring

theorem rounding (mu estimate sample level : ℝ)
    (pos : 0 < level) (low : level ≤ estimate) (high : estimate ≤ (4/3)*level)
    (under : mu ≤ estimate) (over : estimate ≤ (17/16)*mu)
    (good : (15/16)*mu ≤ sample) (cap : sample ≤ (17/16)*mu) :
    2/3 ≤ 4*sample/(5*level) ∧ 4*sample/(5*level) ≤ 4/3 := by
  have h : 0 < 5*level := by linarith
  rw [le_div_iff₀ h, div_le_iff₀ h]
  constructor <;> linarith

#print axioms all_count
#print axioms both
#print axioms winner_count
#print axioms rounding
end Grouped
