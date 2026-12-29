import Mathlib.Data.Nat.Basic

namespace Plateau

/-- At the true count, the count omitting a position gives its dual. -/
theorem omitted (p b : ℕ) (ok : b ≤ p) : p ≤ p - b ↔ b = 0 := by omega

/-- Lower formal counts make no assumptions about the guessed polarities.
One stride offsets the entire possible loss in the rounded transcript. -/
theorem dominate (x y b c d j h K : ℕ) (bit : b ≤ 1) (early : j < h)
    (step : x < y + d) :
    2*(d*j + K + x) + b < 2*(d*h + K + y) + c := by
  have le := Nat.mul_le_mul_left d (show j+1 ≤ h by omega)
  rw [Nat.mul_succ] at le
  omega

theorem rounded (d t : ℕ) (hd : 0 < d) :
    d * (t/d) ≤ t ∧ t < d * (t/d) + d := by
  have h := Nat.mod_add_div t d
  have small := Nat.mod_lt t hd
  omega

/-- Any segment with fixed discrete counts has only the answer bit.
Changing any count pays for a reset of that bit. -/
theorem rawPotential (p q x y : ℕ) (inc : p ≤ q)
    (binary : x ≤ 1 ∧ y ≤ 1) (same : p = q → x < y) :
    2*p + x < 2*q + y := by omega

/-- Cutting off initial weights pays for the full positive bound
and for entering the retained raw ranks. -/
theorem trimmed (n m h u k c q : ℕ)
    (tr : u < n) (level : k+c < m) (branch : h ≤ q) (room : q+1 ≤ c) :
    u+k+h+2 ≤ n+m ∧ 2*(u+k+h)+1+1+3 ≤ 2*(n+m) := by omega

/-- Even the full grid bound is retained if the empty ranks cover
the accumulated stride as well. -/
theorem grid (n m h u k c d q : ℕ)
    (tr : u < n) (level : k+c < m) (branch : h ≤ q) (room : d*q ≤ c) :
    u+k+d*h+2 ≤ n+m := by
  have le := Nat.mul_le_mul_left d branch
  omega

#print axioms omitted
#print axioms dominate
#print axioms rounded
#print axioms rawPotential
#print axioms trimmed
#print axioms grid
end Plateau
