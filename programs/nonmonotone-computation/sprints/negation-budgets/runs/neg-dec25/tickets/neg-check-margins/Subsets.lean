import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/- Independent count for sharing one subproblem per cleared set.
   The proof uses only natural-number inequalities and the binomial theorem. -/
namespace MarginCheck
open Finset

private theorem compare (x n : ℕ) :
    x * (1+x)^n ≤ x^(n+1) + n*(1+x)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    calc
      x * (1+x)^(n+1) = (x*(1+x)^n) * (1+x) := by ring
      _ ≤ (x^(n+1) + n*(1+x)^n) * (1+x) := Nat.mul_le_mul_right _ ih
      _ = x^(n+1) + (x^(n+2) + n*(1+x)^(n+1)) := by ring
      _ ≤ (1+x)^(n+1) + (x^(n+2) + n*(1+x)^(n+1)) := by gcongr; omega
      _ = _ := by ring

theorem power (q : ℕ) (hq : 0 < q) :
    (1+2*q)^q ≤ 2 * (2*q)^q := by
  have step := compare (2*q) q
  rw [pow_succ (2*q), mul_assoc] at step
  apply Nat.le_of_mul_le_mul_left _ hq
  calc
    q * (1+2*q)^q ≤ (2*q)^q * (2*q) := by omega
    _ = q * (2*(2*q)^q) := by ring

theorem binary (q : ℕ) (hq : 0 < q) : 2*q ≤ 2^q := by
  induction q, hq using Nat.le_induction with
  | base => decide
  | succ q h ih => rw [pow_succ]; omega

theorem weighted (m w x : ℕ) (hw : w ≤ m) (hx : 0 < x) :
    (∑ i ∈ range (w+1), m.choose i) * x^(m-w) ≤ (1+x)^m := by
  rw [add_pow, sum_mul]
  calc
    _ ≤ ∑ i ∈ range (w+1), 1^i * x^(m-i) * m.choose i := by
      apply sum_le_sum
      intro i hi
      have hi' : i ≤ w := Nat.le_of_lt_succ (mem_range.mp hi)
      rw [one_pow, one_mul, mul_comm (m.choose i)]
      exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_right hx (by omega))
    _ ≤ _ := sum_le_sum_of_subset (range_mono (by omega))

/-- With m=q*h inputs and at most w cleared positions, qw ≤ h suffices
    for the number of distinct sets to be at most 2^(2h). -/
theorem count (q h w : ℕ) (hq : 0 < q) (hw : q*w ≤ h) :
    (∑ i ∈ range (w+1), (q*h).choose i) ≤ 2^(2*h) := by
  have small : w ≤ q*h :=
    (Nat.le_mul_of_pos_left w hq).trans (hw.trans (Nat.le_mul_of_pos_left h hq))
  have x : 0 < 2*q := by omega
  have digits : (2*q)^w ≤ 2^h := calc
    _ ≤ (2^q)^w := Nat.pow_le_pow_left (binary q hq) w
    _ = 2^(q*w) := (pow_mul _ _ _).symm
    _ ≤ _ := Nat.pow_le_pow_right (by decide) hw
  apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (n := q*h-w) x)
  calc
    _ ≤ (1+2*q)^(q*h) := weighted _ _ _ small x
    _ = ((1+2*q)^q)^h := pow_mul _ _ _
    _ ≤ (2 * (2*q)^q)^h := Nat.pow_le_pow_left (power q hq) h
    _ = 2^h * ((2*q)^w * (2*q)^(q*h-w)) := by
      rw [mul_pow, ← pow_mul, ← pow_add, Nat.add_sub_of_le small]
    _ ≤ 2^h * (2^h * (2*q)^(q*h-w)) := by gcongr
    _ = 2^(2*h) * (2*q)^(q*h-w) := by rw [two_mul h, pow_add, mul_assoc]

/-- Apply the same count to b bands of width d on b*d - 1 bits,
    including the unit-width case of the pinned family. -/
theorem pinned (b d : ℕ) (hb : 0 < b) :
    (∑ i ∈ range (d+1), (b*d-1).choose i) ≤ (4*b)^d := by
  have hd : d ≤ b*d := Nat.le_mul_of_pos_left d hb
  have x : 0 < 2*b := by omega
  have enlarged : (∑ i ∈ range (d+1), (b*d-1).choose i) ≤
      ∑ i ∈ range (d+1), (b*d).choose i :=
    sum_le_sum fun i _ => Nat.choose_le_choose i (Nat.sub_le _ _)
  refine enlarged.trans ?_
  apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (n := b*d-d) x)
  calc
    _ ≤ (1+2*b)^(b*d) := weighted _ _ _ hd x
    _ = ((1+2*b)^b)^d := pow_mul _ _ _
    _ ≤ (2*(2*b)^b)^d := Nat.pow_le_pow_left (power b hb) d
    _ = (4*b)^d * (2*b)^(b*d-d) := by
      rw [mul_pow, ← pow_mul, show 4*b = 2*(2*b) by ring, mul_pow 2 (2*b) d,
        mul_assoc, ← pow_add, Nat.add_sub_of_le hd]

#print axioms pinned
#print axioms power
#print axioms weighted
#print axioms count
end MarginCheck
