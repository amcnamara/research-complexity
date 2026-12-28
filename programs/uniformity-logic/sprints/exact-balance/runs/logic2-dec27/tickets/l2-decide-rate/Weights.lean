import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Tactic.Ring

/- w is any loss bounded by the entire capacity of lengths through m.
   Squaring avoids square roots in both normalized tail estimates. -/
namespace Rate
open Finset

theorem full (n : ℕ) : (∑ j ∈ range n, (2:ℕ)^j) + 1 = 2^n := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ, pow_succ]; omega

theorem mass {k m a L w : ℕ} (bin : 2*k+2*m+a+2 = L)
    (cap : w ≤ ∑ j ∈ range (m+1), 2^j) :
    w^2 * 2^(2*k) * 2^a ≤ 2^L := by
  have bound : w ≤ 2^(m+1) := by have := full (m+1); omega
  calc
    _ ≤ (2^(m+1))^2 * 2^(2*k) * 2^a :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left bound 2))
    _ = 2^L := by
      rw [← pow_mul, ← pow_add, ← pow_add]
      congr 1
      omega

theorem clipped {k m a L w : ℕ} (bin : 2*k+2*m+a+2 = L)
    (cap : w ≤ ∑ j ∈ range (m+1), 2^j) (rest : L < (k+1)*2^a) :
    L * w^2 * 2^(2*k) ≤ (k+1)*2^L := by
  calc
    _ ≤ (k+1)*2^a * w^2 * 2^(2*k) :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (Nat.le_of_lt rest))
    _ = (k+1)*(w^2 * 2^(2*k) * 2^a) := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ (mass bin cap)

theorem longDeadline {k m a L w V : ℕ} (bin : 2*k+2*m+a+2 = L)
    (cap : w ≤ ∑ j ∈ range (m+1), 2^j) (late : L*V ≤ 2^a) :
    V*(L*w^2) ≤ 2^L := by
  have h : w^2 ≤ w^2 * 2^(2*k) :=
    Nat.le_mul_of_pos_right _ (Nat.pow_pos (by decide))
  calc
    _ = w^2 * (L*V) := by ring
    _ ≤ w^2 * 2^(2*k) * 2^a := Nat.mul_le_mul h late
    _ ≤ _ := mass bin cap

theorem bulk {k m a L : ℕ} (bin : 2*k+2*m+a+2 = L)
    (small : 2*(2*k+a) ≤ L) : L ≤ 4*(m+1) := by omega

#print axioms full
#print axioms mass
#print axioms clipped
#print axioms longDeadline
#print axioms bulk
end Rate
