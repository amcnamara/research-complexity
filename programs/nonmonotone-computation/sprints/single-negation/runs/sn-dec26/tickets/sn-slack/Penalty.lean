import Std

/-!
One trial moves the score gap by +1, -1 or 0. Its unnormalized
masses are f, b, z. Use a penalty p/q > 1. Clear the denominator
of the exponential test (q/p)^(#forward - #backward) per trial
by multiplying by p*q. No analytic facts are needed below.
-/
namespace Penalty

def step (p q f b z : Nat) := q*q*f + p*p*b + p*q*z

def paths (p q f b z : Nat) : Nat → Nat → Nat → Nat
  | 0, a, c => if a ≤ c then 1 else 0
  | n+1, a, c =>
      f * paths p q f b z n (a+1) c +
      b * paths p q f b z n a (c+1) +
      z * paths p q f b z n a c

-- Strict decrease in the expected potential as long as q*f > p*b.
theorem drift (p q f b z r : Nat) (h : q ≤ p) (gap : q*f ≥ p*b + r) :
    step p q f b z + (p-q)*r ≤ p*q*(f+b+z) := by
  obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le h
  rw [hd] at gap ⊢
  rw [Nat.add_sub_cancel_left]
  have g := Nat.mul_le_mul_left d gap
  simp only [step, Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_left_comm,
    Nat.mul_comm] at g ⊢
  omega

-- a and c count earlier forward and backward outcomes, respectively.
theorem pathsBound (p q f b z : Nat) (h : q ≤ p) (n a c : Nat) :
    paths p q f b z n a c * (p*q)^n * (p^a*q^c) ≤
      (step p q f b z)^n * (q^a*p^c) := by
  induction n generalizing a c with
  | zero =>
    simp only [paths, Nat.pow_zero, Nat.mul_one, Nat.one_mul]
    split
    next hle =>
      obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hle
      simp only [Nat.one_mul, Nat.pow_add]
      have le := Nat.mul_le_mul_left (p^a*q^a) (Nat.pow_le_pow_left h d)
      simpa only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using le
    next => simp
  | succ n ih =>
    have plus := Nat.mul_le_mul_left (f*q) (ih (a+1) c)
    have minus := Nat.mul_le_mul_left (b*p) (ih a (c+1))
    have tie := Nat.mul_le_mul_left (z*p*q) (ih a c)
    have le := Nat.add_le_add (Nat.add_le_add plus minus) tie
    rw [paths, Nat.pow_succ (p*q), Nat.pow_succ (step p q f b z)]
    conv => rhs; arg 1; arg 2; unfold step
    simpa only [Nat.pow_succ, Nat.mul_add, Nat.add_mul, Nat.mul_comm,
      Nat.mul_left_comm, Nat.mul_assoc] using le

theorem close (p q f b z : Nat) (h : q ≤ p) (n : Nat) :
    paths p q f b z n 0 0 * (p*q)^n ≤ (step p q f b z)^n := by
  simpa only [Nat.pow_zero, Nat.mul_one] using pathsBound p q f b z h n 0 0

-- A universal upper bound for one integer contribution to the
-- rounding variance. Here d is the denominator and v the residue.
theorem variance (d v : Nat) (h : v ≤ d) :
    4 * (v*(d-v)) ≤ d*d ∧ v*(d-v) ≤ d*v := by
  obtain ⟨u, hu⟩ := Nat.exists_eq_add_of_le h
  rw [hu, Nat.add_sub_cancel_left]
  constructor
  · rw [show 4*(v*u) = v*u + v*u + v*u + v*u by omega]
    rcases Nat.le_total u v with h' | h'
    · obtain ⟨e, he⟩ := Nat.exists_eq_add_of_le h'
      rw [he]
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc]
      omega
    · obtain ⟨e, he⟩ := Nat.exists_eq_add_of_le h'
      rw [he]
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc]
      omega
  · rw [Nat.mul_comm v u]
    exact Nat.mul_le_mul_right v (Nat.le_add_left u v)

#print axioms drift
#print axioms close
#print axioms variance

end Penalty
