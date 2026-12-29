import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace MovingMasks

variable {I : Type*} [DecidableEq I]

omit [DecidableEq I] in
/-- A fixed-point-free translation preserves the local term and cancels it
    in the binary sum over all masks. -/
theorem vanish (s : Finset I) (pair : I → I) (f : I → ZMod 2)
    (closed : ∀ x ∈ s, pair x ∈ s)
    (twice : ∀ x ∈ s, pair (pair x) = x)
    (away : ∀ x ∈ s, pair x ≠ x)
    (same : ∀ x ∈ s, f (pair x) = f x) :
    ∑ i ∈ s, f i = 0 := by
  apply sum_involution (fun x _ => pair x)
  · intro x hx
    rw [same x hx, ← two_mul]
    have hz : (2 : ZMod 2) = 0 := by decide
    rw [hz, zero_mul]
  · intro x hx _
    exact away x hx
  · exact closed
  · exact twice

/-- The unmasked evaluation at zero equals the sum over all other masks.
    A different translation may work for each monomial. -/
theorem recover {M : Type*} (terms : Finset M) (s : Finset I) (z : I)
    (hz : z ∈ s) (f : M → I → ZMod 2)
    (even : ∀ m ∈ terms, ∑ i ∈ s, f m i = 0) :
    ∑ i ∈ s.erase z, ∑ m ∈ terms, f m i = ∑ m ∈ terms, f m z := by
  have zero : ∑ i ∈ s, ∑ m ∈ terms, f m i = 0 := by
    rw [sum_comm]
    exact sum_eq_zero even
  rw [← sum_erase_add _ (fun i => ∑ m ∈ terms, f m i) hz] at zero
  apply add_right_cancel (b := ∑ m ∈ terms, f m z)
  rw [zero, ← two_mul]
  have hz' : (2 : ZMod 2) = 0 := by decide
  rw [hz', zero_mul]

/-- A unit change in the outer band cannot be hidden in the payload. -/
theorem bands (a b r s n : ℕ) (small : r < n) (rise : a < b) :
    n * a + r < n * b + s := by
  have h := Nat.mul_le_mul_left n rise
  change n * (a + 1) ≤ n * b at h
  rw [Nat.mul_add, Nat.mul_one] at h
  omega

def payload (m l u z : ℕ) : ℕ := l + (m - l + u) * z

/-- Either every flag has its legal value or the two full decisions differ
    in their payload. The number of groups plays no role in this step. -/
theorem off (m l u : ℕ) (hl : l ≤ m) (bad : l ≠ m ∨ u ≠ 0) :
    payload m l u 0 < payload m l u 1 := by
  simp only [payload, Nat.mul_zero, Nat.mul_one]
  omega

theorem onLaw (m z : ℕ) : payload m m 0 z = m := by simp [payload]

/-- For any fixed flag counts the diagonal score itself separates the signs. -/
theorem offOrder (m l u K p q : ℕ) (hl : l ≤ m) (bad : l ≠ m ∨ u ≠ 0)
    (bound : p ≤ K) :
    (K + 1) * payload m l u 0 + p < (K + 1) * payload m l u 1 + q :=
  bands _ _ _ _ _ (Nat.lt_succ_of_le bound) (off m l u hl bad)

/-- The inner computation can be masked on both inputs and output. -/
theorem lowerMask {A : Type*} (C : (A → Bool) → Bool) (x : A → Bool) (b : Bool) :
    (b || C (fun i => b || x i)) = (b || C x) := by cases b <;> simp

theorem upperMask {A : Type*} (C : (A → Bool) → Bool) (x : A → Bool) (b : Bool) :
    (b && C (fun i => b && x i)) = (b && C x) := by cases b <;> simp

#print axioms vanish
#print axioms recover
#print axioms bands
#print axioms off
#print axioms onLaw
#print axioms offOrder
#print axioms lowerMask
#print axioms upperMask

end MovingMasks
