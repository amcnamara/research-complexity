import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Linarith

namespace LastLabels

/-- A failed corner in the sorted table excludes the whole remaining rectangle. -/
theorem failedCorner {α : Type} [LinearOrder α] (u v a b : α) (row : u ≤ a) (col : b ≤ v)
    (corner : a < b) : ¬ u ≥ v := not_le.mpr (lt_of_le_of_lt row (lt_of_lt_of_le corner col))

theorem trueCorner {α : Type} [LinearOrder α] (u v a b : α) (row : a ≤ u) (col : v ≤ b)
    (corner : a ≥ b) : u ≥ v := le_trans col (le_trans corner row)

/-- The comparison list is extended by the default. If all preceding
corners failed, enough entries remain on either side for the default. -/
theorem remains (n q : ℕ) (a : ℕ → ℕ) (drop : ∀ i < n, a i ≤ a (i+1) + q)
    (size : (n+1)*q < a 0) : q < a n := by
  have hi : ∀ i ≤ n, a 0 ≤ a i + i*q := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro j
      have le := ih (by omega)
      have up := drop i (by omega)
      rw [Nat.succ_mul]
      omega
  have hn := hi n (le_refl n)
  rw [Nat.succ_mul] at size
  omega

/-- One chosen transcript gives a loss bound in both coordinates.
The denominator of the retained fraction multiplies across adaptive lists. -/
def loss (d : ℕ → ℕ) : ℕ → ℕ
  | 0 => 1
  | n+1 => loss d n * d n

theorem compose (n : ℕ) (s d : ℕ → ℕ)
    (localBound : ∀ i < n, s i ≤ d i * s (i+1)) :
    s 0 ≤ loss d n * s n := by
  induction n with
  | zero => simp [loss]
  | succ n ih =>
    have hn := ih (fun i h => localBound i (by omega))
    rw [loss, Nat.mul_assoc]
    exact le_trans hn (Nat.mul_le_mul_left (loss d n) (localBound n (by omega)))

theorem price (n N : ℕ) (x y d : ℕ → ℕ)
    (row : ∀ i < n, x i ≤ d i * x (i+1))
    (col : ∀ i < n, y i ≤ d i * y (i+1))
    (large : N * (loss d n * loss d n) < x 0 * y 0) :
    N < x n * y n := by
  by_contra! small
  have ub := Nat.mul_le_mul (compose n x d row) (compose n y d col)
  have hu : x 0 * y 0 ≤ N * (loss d n * loss d n) := by
    apply le_trans ub
    rw [Nat.mul_mul_mul_comm, Nat.mul_comm N]
    exact Nat.mul_le_mul_left _ small
  omega

#print axioms failedCorner
#print axioms trueCorner
#print axioms remains
#print axioms compose
#print axioms price
end LastLabels
