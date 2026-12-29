import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Basic

namespace RareFiber

open Fintype

/-- Distinct witnesses indexed by rows. The projection onto the disabled
    positions has a missing pattern and at most 2^d witnesses per fiber. -/
theorem count {X B : Type*} [Fintype X] [Fintype B] [DecidableEq B]
    (f : X → B) (z : B) (missing : ∀ x, f x ≠ z)
    (k w d : ℕ) (rows : card X = 2^k) (patterns : card B = 2^w)
    (small : ∀ b, card {x // f x = b} ≤ 2^d) :
    k + 1 ≤ w + d := by
  have empty : IsEmpty {x // f x = z} := ⟨fun x => missing x.val x.property⟩
  have less : (∑ b : B, card {x // f x = b}) < ∑ _b : B, 2^d := by
    refine Finset.sum_lt_sum (fun i _ => small i) ⟨z, Finset.mem_univ _, ?_⟩
    rw [card_eq_zero_iff.mpr empty]
    exact Nat.pow_pos (by decide)
  have eq := card_congr (Equiv.sigmaFiberEquiv f)
  rw [card_sigma, rows] at eq
  rw [eq, Finset.sum_const, Finset.card_univ, patterns] at less
  change 2^k < (2:ℕ)^w * 2^d at less
  rw [← Nat.pow_add] at less
  exact Nat.lt_of_not_ge fun h => (Nat.not_le_of_gt less)
    (Nat.pow_le_pow_right (by decide) h)

#print axioms count

end RareFiber
