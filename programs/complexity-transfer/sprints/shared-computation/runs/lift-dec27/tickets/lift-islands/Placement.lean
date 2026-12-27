import Mathlib.Combinatorics.Pigeonhole

/-! The residue bound, the length obstruction and the forced local pairs. -/
namespace Placement
open Finset

theorem sparse {V : Type} (s : Finset V) (row : V → ℕ) (k : ℕ) (hk : 0 < k) :
    ∃ r ∈ range k, #{x ∈ s | row x % k = r} ≤ #s / k := by
  have h : #s < #(range k) * (#s / k + 1) := by
    rw [card_range, Nat.mul_add, Nat.mul_one]
    have he := Nat.mod_add_div (#s) k
    have hm := Nat.mod_lt (#s) hk
    omega
  obtain ⟨r, hr, hu⟩ := exists_card_fiber_lt_of_card_lt_mul (f := fun x => row x % k) h
  exact ⟨r, hr, Nat.le_of_lt_succ hu⟩

theorem hit (a k r : ℕ) (hk : 0 < k) (hr : r < k) :
    ∃ i < k, (a+i) % k = r := by
  have ha := Nat.mod_lt a hk
  by_cases h : a % k ≤ r
  · refine ⟨r - a % k, by omega, ?_⟩
    rw [Nat.add_mod, Nat.mod_eq_of_lt (show r - a % k < k by omega)]
    rw [show a % k + (r - a % k) = r by omega, Nat.mod_eq_of_lt hr]
  · refine ⟨k + r - a % k, by omega, ?_⟩
    rw [Nat.add_mod, Nat.mod_eq_of_lt (show k + r - a % k < k by omega)]
    rw [show a % k + (k + r - a % k) = r + k by omega, Nat.add_mod_right,
      Nat.mod_eq_of_lt hr]

/-- A path of length b in vertices. Every position with L more steps
    still to go avoids the residue chosen for long starts. -/
theorem length_bound (a k r b L : ℕ) (hk : 0 < k) (hr : r < k)
    (avoid : ∀ i, i + L < b → (a+i) % k ≠ r) :
    b < k+L := by
  obtain ⟨i, hi, he⟩ := hit a k r hk hr
  by_contra! hb
  exact avoid i (by omega) he

def bit (isXor a b : Bool) := if isXor then a ^^ b else !(a && b)

theorem incompatible : ∀ g x y : Bool, x ≠ y →
    bit g x (!x) = true ∧ bit g y (!y) = true ∧
      (bit g x (!y) = false ∨ bit g y (!x) = false) := by decide

theorem commonZero : ∀ g a b c d : Bool,
    bit g a b = false → bit g c d = false →
    (a ≠ c ∨ b ≠ d) → bit g a d = true := by decide

#print axioms sparse
#print axioms hit
#print axioms length_bound
#print axioms incompatible
#print axioms commonZero
end Placement
