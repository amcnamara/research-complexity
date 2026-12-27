import Std

/- A binary tree of height h. Each node at global depth b with 2^h
   entries pays b+1 copies of the square of its size. -/
namespace TapeLayout

def price : Nat → Nat → Nat
  | 0, _ => 0
  | h + 1, b => (b + 1) * 4^(h+1) + 2 * price h (b+1)

theorem bound (h b : Nat) : price h b ≤ (2*b + 4) * 4^h := by
  induction h generalizing b with
  | zero => simp [price]
  | succ h ih =>
    rw [price]
    refine Nat.le_trans (Nat.add_le_add_left (Nat.mul_le_mul_left 2 (ih (b+1))) _) ?_
    simp only [Nat.pow_succ, Nat.mul_add, Nat.add_mul, Nat.one_mul, ← Nat.mul_assoc]
    simp only [Nat.mul_assoc 2 b, Nat.mul_assoc (2*2) b]
    omega

theorem total (j : Nat) : 10 * price j 0 ≤ 40 * 4^j := by
  simpa [← Nat.mul_assoc] using Nat.mul_le_mul_left 10 (bound j 0)

#print axioms bound
#print axioms total

end TapeLayout
