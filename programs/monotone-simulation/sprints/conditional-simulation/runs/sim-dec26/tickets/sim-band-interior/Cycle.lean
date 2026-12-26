import Std

namespace RankCycle

/- Inside a d by d cycle, a identifies the block, b its layer,
   z the truncated count of incident vertices. -/
def address (d a b z y : Nat) :=
  if z+a < d then a else if z+a = d then d+b+1-y else 2*d+1+a

theorem middle (d a b z y : Nat) (mid : z+a=d) (bit : y ≤ 1) :
    2*address d a b z y + y = 2*(d+b+1)-y := by
  simp only [address, mid, Nat.lt_irrefl, ite_false, ite_true]
  omega

theorem advanceBlock (d a a' b b' z z' y y' : Nat)
    (lt : a < a') (hi : a' < d) (range : b < d)
    (inc : z ≤ z') (yes : y ≤ 1) (yes' : y' ≤ 1) :
    address d a b z y < address d a' b' z' y' := by
  unfold address
  repeat' first | omega | split

theorem advanceMiddle (d b b' y y' : Nat)
    (lt : b < b') (yes : y ≤ 1) (yes' : y' ≤ 1) :
    2*(d+b+1)-y < 2*(d+b'+1)-y' := by omega

theorem charges (A B : Nat) (a : 1 ≤ A) (b : 1 ≤ B) :
    (A-1)+B+(A-1)+1 = 2*A+B-1 ∧ A+B ≤ 2*A+B-1 := by omega

theorem square (a b : Nat) : 4*(a*b) ≤ (a+b)*(a+b) := by
  have order (i j : Nat) (le : i ≤ j) : 4*(i*j) ≤ (i+j)*(i+j) := by
    have h := Nat.mul_le_mul_left i le
    have h' := Nat.mul_le_mul_right j le
    have h'' := Nat.mul_le_mul_right (j-i) le
    rw [Nat.mul_sub, Nat.mul_sub, Nat.mul_comm j i] at h''
    rw [Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.mul_comm j i]
    omega
  rcases Nat.le_total a b with k|k
  · exact order a b k
  · rw [Nat.mul_comm a b, Nat.add_comm a b]
    exact order b a k

#print axioms middle
#print axioms advanceBlock
#print axioms advanceMiddle
#print axioms charges
#print axioms square
end RankCycle
