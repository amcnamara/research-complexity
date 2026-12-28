import Mathlib.Tactic.Linarith

namespace EntryWeights

-- Heap descent by the smaller count with ties left.
def move (f : ℕ → ℕ) (u : ℕ) :=
  if f (2*u) ≤ f (2*u+1) then 2*u else 2*u+1

def follow (f : ℕ → ℕ) : ℕ → ℕ → ℕ
  | 0,u => u
  | k+1,u => follow f k (move f u)

theorem mean (f : ℕ → ℕ) (k u : ℕ) (pos : 0 < u)
    (splits : ∀ i, 0 < i → 2*(i+1) ≤ 2^k*(u+1) →
      f (2*i) + f (2*i+1) = f i) :
    2^k * f (follow f k u) ≤ f u := by
  induction k generalizing u with
  | zero => simp [follow]
  | succ k ih =>
    have enough : 2*(u+1) ≤ 2^(k+1)*(u+1) := by
      rw [pow_succ]
      have : 0 < (2:ℕ)^k := by positivity
      exact Nat.mul_le_mul_right _ (by omega)
    have m := splits u pos enough
    have half : 2*f (move f u) ≤ f u := by
      unfold move
      split <;> omega
    have good : 0 < move f u := by unfold move; split <;> omega
    rw [follow, pow_succ', Nat.mul_assoc]
    apply le_trans _ half
    apply Nat.mul_le_mul_left
    apply ih _ good
    intro i hi hp
    apply splits i hi
    rw [pow_succ]
    unfold move at hp
    split at hp <;> nlinarith

-- The difference of a scaled comparison and its exact scaled counterpart
-- is bounded by lambda, including the extra factor of two in (20).
theorem oriented (h c ideal l : ℤ)
    (lo : -l ≤ 4*(c-l*ideal)) (hi : 4*(c-l*ideal) ≤ l) :
    let a := 2*((2*h-1)*l-2*c)
    let b := 2*l*(2*h-1-2*ideal)
    (-l ≤ a-b ∧ a-b ≤ l) ∧ (-l ≤ -a- -b ∧ -a- -b ≤ l) := by
  dsimp
  constructor <;> constructor <;> linarith

theorem grid (N x y l : ℤ) (pos : 0 < l)
    (lo : 1 ≤ y) (hi : y ≤ 2*N-1)
    (a : -l ≤ x-2*l*y) (b : x-2*l*y ≤ l) :
    l ≤ x ∧ x ≤ (4*N-1)*l := by
  constructor <;> nlinarith

-- For any sign and zero scale, at most one orientation can be positive.
theorem fork (x : ℤ) : ¬ (0 < x ∧ 0 < -x) := by omega

#print axioms mean
#print axioms oriented
#print axioms grid
#print axioms fork
end EntryWeights
