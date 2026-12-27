import Std

namespace TagPrice

/-- If the proportion missed is small enough, q draws halve the mass. -/
theorem decay (a b q : Nat) (h : a * (q+1) ≤ b*q) (n : Nat) :
    a^n * (q+n) ≤ b^n * q := by
  induction n with
  | zero => simp
  | succ n ih =>
    have step : a * (q+n.succ) ≤ (q+n) * b := by
      have h' : a * q ≤ b*q := Nat.le_trans (Nat.mul_le_mul_left a (Nat.le_succ _)) h
      by_cases hz : q = 0
      · subst q
        simp at h
        simp [h]
      have hab : a ≤ b := Nat.le_of_mul_le_mul_right h' (by omega)
      have han := Nat.mul_le_mul_left n hab
      rw [Nat.mul_add, Nat.mul_succ, Nat.add_mul, Nat.mul_comm n b,
          Nat.mul_comm q b]
      rw [Nat.mul_succ] at h
      rw [Nat.mul_comm n a, Nat.mul_comm n b] at han
      omega
    rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc]
    apply Nat.le_trans (Nat.mul_le_mul_left (a^n) step)
    rw [← Nat.mul_assoc, Nat.mul_right_comm (b^n) b q]
    exact Nat.mul_le_mul_right b ih

theorem halving (a b q : Nat) (hq : 0 < q) (h : a * (q+1) ≤ b*q) :
    2*a^q ≤ b^q := by
  have z := decay _ _ _ h q
  rw [Nat.mul_add, ← Nat.add_mul, ← Nat.two_mul] at z
  exact Nat.le_of_mul_le_mul_right z hq

theorem blocks (a b q s : Nat) (hq : 0 < q) (h : a * (q+1) ≤ b*q) :
    2^s*a^(q*s) ≤ b^(q*s) := by
  rw [Nat.pow_mul, Nat.pow_mul, ← Nat.mul_pow]
  exact Nat.pow_le_pow_left (halving _ _ _ hq h) _

def mass (n : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => x^n + mass n xs

/-- Entries are miss counts for a single draw, one per large relation. -/
theorem aggregate (b q s : Nat) (hq : 0 < q) (xs : List Nat)
    (h : ∀ a ∈ xs, a * (q+1) ≤ b*q) :
    2^s * mass (q*s) xs ≤ xs.length * b^(q*s) := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    rw [mass, Nat.mul_add, List.length_cons, Nat.succ_mul, Nat.add_comm (xs.length * _)]
    exact Nat.add_le_add (blocks _ _ _ _ hq (h a (by simp)))
      (ih (by intro x hx; exact h x (by simp [hx])))

theorem cover (b q s : Nat) (hb : 0 < b) (hq : 0 < q) (xs : List Nat)
    (h : ∀ a ∈ xs, a * (q+1) ≤ b*q) (small : xs.length < 2^s) :
    mass (q*s) xs < b^(q*s) := by
  have aux := Nat.lt_of_le_of_lt (aggregate b q s hq xs h)
    (Nat.mul_lt_mul_of_pos_right small (Nat.pow_pos (n := q*s) hb))
  exact Nat.lt_of_mul_lt_mul_left aux

#print axioms halving
#print axioms cover
end TagPrice
