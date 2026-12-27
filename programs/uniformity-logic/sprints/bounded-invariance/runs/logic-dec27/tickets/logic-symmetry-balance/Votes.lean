import Std

namespace Votes

-- One orientation of the contrary pairs. Scaling both arguments by d
-- scales the product by d^2, so compare ratios at a common denominator.
def pairs (n b : Nat) := b * (n-b)

theorem scale (n b d : Nat) :
    pairs (n*d) (b*d) = pairs n b * (d*d) := by
  unfold pairs
  rw [← Nat.sub_mul]
  ac_rfl

-- The increase identity is also used in logic-synth-orders/Inverse.lean.
theorem strict {x y n : Nat} (h : x < y) (m : 2*y ≤ n) :
    pairs n x < pairs n y := by
  let k := y-x
  have gap : 0 < k := by unfold k; omega
  have more : x*k < k*(n-y) := by
    rw [Nat.mul_comm x]
    exact Nat.mul_lt_mul_of_pos_left (by omega) gap
  calc
    pairs n x = x*(n-y) + x*k := by
      rw [← Nat.mul_add, show n-y+k = n-x by unfold k; omega]
      rfl
    _ < x*(n-y) + k*(n-y) := Nat.add_lt_add_left more _
    _ = pairs n y := by
      rw [← Nat.add_mul, show x+k = y by unfold k; omega]
      rfl

-- There are h complete blocks (including the structural positions) and
-- e uncovered vertices. Each block yields exactly p true starts among q.
theorem cap (p q h e : Nat) (pos : 0 < p) (half : 2*p ≤ q) :
    pairs q p * ((q*h+e)*(q*h+e)) ≤ pairs (q*h+e) (p*h) * (q*q) ↔ e = 0 := by
  let n := q*h+e
  have hm : 2*(p*n) ≤ q*n := by
    rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right n half
  have ident : p*n = p*h*q + p*e := by
    unfold n
    rw [Nat.mul_add]
    ac_rfl
  change pairs q p * (n*n) ≤ pairs n (p*h) * (q*q) ↔ _
  rw [← scale, ← scale, Nat.mul_comm n q]
  constructor
  · intro ge
    by_cases he : e = 0
    · exact he
    have hp := Nat.mul_pos pos (Nat.pos_of_ne_zero he)
    exact False.elim ((Nat.not_le_of_lt (strict (by omega) hm)) ge)
  · intro he
    rw [ident, he, Nat.mul_zero, Nat.add_zero]
    exact Nat.le_refl _

-- Maximality of the chosen size: b/n < goal/(n+1) if b < goal.
theorem adjacent (goal b n : Nat) (h : b < goal) (m : 2*goal ≤ n) :
    pairs n b * ((n+1)*(n+1)) < pairs (n+1) goal * (n*n) := by
  rw [← scale, ← scale, Nat.mul_comm (n+1) n]
  apply strict
  · have aux := Nat.mul_le_mul_right n (show b+1 ≤ goal by omega)
    rw [Nat.add_mul, Nat.one_mul] at aux
    rw [Nat.mul_add, Nat.mul_one]
    omega
  · rw [Nat.mul_comm n (n+1), ← Nat.mul_assoc]
    exact Nat.mul_le_mul_right n (by omega)

#print axioms scale
#print axioms strict
#print axioms cap
#print axioms adjacent
end Votes
