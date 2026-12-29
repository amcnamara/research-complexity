import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
Arithmetic of a binary selector with free fan-out. The circuit proof must
supply the stated rank. No divisibility or full-last-block assumption.
-/
namespace ShortBands
open Finset

def copies (z : ℕ → Bool) (k : ℕ) (b : Bool) : ℕ :=
  ∑ i ∈ range k, if z i = b then 2^i else 0

theorem opposite_digits (z : ℕ → Bool) (k : ℕ) :
    copies z k true + copies z k false + 1 = 2^k := by
  unfold copies
  induction k with
  | zero => simp
  | succ k h =>
    rw [sum_range_succ, sum_range_succ, pow_succ]
    cases e : z k <;> simp only [Bool.false_eq_true, Bool.true_eq_false, if_false, if_true] <;> omega

theorem padded_weight (z : ℕ → Bool) (k n v a B w : ℕ)
    (rank : copies z k true = (n-v)/w)
    (start : v ≤ n) (room : B + v + w * (2^k-1) ≤ a) (hw : 0 < w) :
    let output := B + n + (a - (B + v + w * (2^k-1))) + w * copies z k false
    output = a + (n-v)%w ∧ a ≤ output ∧ output < a+w := by
  have h := opposite_digits z k
  rw [rank] at h
  have h' : (n-v)/w + copies z k false = 2^k - 1 := by omega
  have e := congrArg (fun x => w*x) h'
  change w*((n-v)/w + copies z k false) = w*(2^k-1) at e
  rw [Nat.mul_add] at e
  have dm := Nat.mod_add_div (n-v) w
  have rem := Nat.mod_lt (n-v) hw
  dsimp
  omega

#print axioms opposite_digits
#print axioms padded_weight
end ShortBands
