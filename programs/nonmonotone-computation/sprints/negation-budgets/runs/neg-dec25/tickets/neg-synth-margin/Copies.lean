import Std

/- Finite NOT accounting after choosing the two lengths.
   The rank addition and circuit compilation premises are external. -/
namespace Margin

def copies (p q' : Nat) : Nat := 2^(p-q')

theorem blocks {K D J N : Nat}
    (covers : N ≤ J*D) (least : ∀ j, N ≤ j*D → J ≤ j) :
    J ≤ K ↔ N ≤ K*D := by
  constructor
  · intro h
    exact Nat.le_trans covers (Nat.mul_le_mul_right D h)
  · exact least K

theorem count {p q' : Nat} (h : q' ≤ p) :
    copies p q' * 2^q' = 2^p := by
  unfold copies
  rw [← Nat.pow_add, Nat.sub_add_cancel h]

theorem source {p q q' d : Nat} (h : q' ≤ p) (drop : q ≤ q'+d) :
    copies p q' * (2^q - 1) + 1 ≤ 2^(p+d) := by
  have grow := Nat.pow_le_pow_right (n := 2) (by decide) drop
  have hmul := Nat.mul_le_mul_left (copies p q') grow
  rw [Nat.pow_add, ← Nat.mul_assoc, count h, ← Nat.pow_add] at hmul
  have pos : 0 < copies p q' := Nat.pow_pos (by decide)
  have pp : 0 < 2^(p+d) := Nat.pow_pos (by decide)
  rw [Nat.mul_sub, Nat.mul_one]
  omega

/-- Any positive cut budget s is allowed. w is the one-ballot
    width at s and the inequality is the assumed quota bound. -/
theorem target {p q' w : Nat} (h : q' ≤ p)
    (vote : copies p q' * w + 1 ≤ 2^p) :
    w + 1 ≤ 2^q' := by
  rw [← count h] at vote
  by_cases lo : 2^q' ≤ w
  · have := Nat.mul_le_mul_left (copies p q') lo
    omega
  omega

/-- A sufficient integer spacing of the two effective NOT budgets
    leaves at least half the slots unused. -/
theorem fit {p q' n m L l : Nat} (width : m < 2^(l+1))
    (length : 2^L ≤ n) (room : p-q'+l+2 ≤ L) :
    2 * (copies p q' * m) ≤ n := by
  have h := Nat.mul_le_mul_left 2 (Nat.mul_le_mul_left (copies p q') (Nat.le_of_lt width))
  refine Nat.le_trans h (Nat.le_trans ?_ length)
  unfold copies
  rw [← Nat.pow_add, Nat.mul_comm, ← Nat.pow_succ]
  apply Nat.pow_le_pow_right (by decide)
  omega

#print axioms blocks
#print axioms count
#print axioms source
#print axioms target
#print axioms fit
end Margin
