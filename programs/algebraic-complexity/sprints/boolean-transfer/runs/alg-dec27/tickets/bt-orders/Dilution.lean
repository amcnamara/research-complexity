import Std

/-!
Use one phase per selected branch. For each coordinate an arbitrary
phase carries the active input value. The other phases carry the
reference value. This includes a passive branch using the same two
input values but supplying no central bit in any phase.
-/
namespace CommonInput

def total (slot active reference : Nat) : List Nat → Nat
  | [] => 0
  | i :: rest =>
    (if slot = i then active else reference) + total slot active reference rest

theorem missing {slot : Nat} (active reference : Nat) (xs : List Nat)
    (h : slot ∉ xs) :
    total slot active reference xs = xs.length * reference := by
  induction xs with
  | nil => simp [total]
  | cons i rest ih =>
    simp only [List.mem_cons, not_or] at h
    rw [total, if_neg h.1, ih h.2, List.length_cons, Nat.add_mul, Nat.one_mul]
    omega

theorem one_phase {slot : Nat} (active reference : Nat) (xs : List Nat)
    (h : slot ∈ xs) (nd : xs.Nodup) :
    total slot active reference xs + reference = active + xs.length * reference := by
  induction xs with
  | nil => simp at h
  | cons i rest ih =>
    rw [List.nodup_cons] at nd
    rw [total, List.length_cons, Nat.add_mul, Nat.one_mul]
    rcases List.mem_cons.mp h with eq | inside
    · subst slot
      rw [if_pos rfl, missing active reference rest nd.1]
      omega
    · have ne : slot ≠ i := by
        intro he
        subst i
        exact nd.1 inside
      rw [if_neg ne]
      have hh := ih inside nd.2
      omega

theorem same_input (active reference : Nat) {a b : Nat} {xs ys : List Nat}
    (ha : a ∈ xs) (hb : b ∈ ys) (nx : xs.Nodup) (ny : ys.Nodup)
    (len : xs.length = ys.length) :
    total a active reference xs = total b active reference ys := by
  have x := one_phase active reference xs ha nx
  have y := one_phase active reference ys hb ny
  rw [len] at x
  omega

theorem union_budget (r q : Nat) (h : 2*r < 2^(2*q)) :
    2*r * 2^(2*q) < 16^q := by
  have g : 0 < 2^(2*q) := Nat.pow_pos (by decide)
  have a := Nat.mul_lt_mul_of_pos_right h g
  rw [← Nat.pow_add, ← Nat.add_mul, Nat.pow_mul 2 (2 + 2) q] at a
  exact a

#print axioms missing
#print axioms one_phase
#print axioms same_input
#print axioms union_budget
end CommonInput
