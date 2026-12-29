import Mathlib.Data.Nat.Basic

namespace ActiveBank

def grow (M : ℕ) : ℕ → ℕ
  | 0 => 0
  | n + 1 => grow M n + 1 + grow M n / M

theorem nextStep (M a b i : ℕ)
    (rank : grow M i ≤ b) (pay : b + 1 + b / M ≤ a) :
    grow M (i+1) ≤ a := by
  rw [grow]
  exact le_trans (Nat.add_le_add (Nat.add_le_add_right rank 1)
    (Nat.div_le_div_right rank)) pay

/-- A chain of charged positives, with a zero-hit negative between neighbors. -/
theorem forced (M n : ℕ) (a b : ℕ → ℕ)
    (pay : ∀ i < n, b i + 1 + b i / M ≤ a i)
    (rise : ∀ i, i+1 < n → a i ≤ b (i+1))
    (top : ℕ) (cap : ∀ i < n, a i ≤ top) : grow M n ≤ top := by
  suffices ∀ j ≤ n, ∀ i < j, grow M (i+1) ≤ a i by
    cases n with
    | zero => simp [grow]
    | succ n => exact le_trans (this (n+1) (by omega) n (by omega)) (cap n (by omega))
  intro j bound i hj
  induction i with
  | zero => exact nextStep M _ _ 0 (by simp [grow]) (pay 0 (by omega))
  | succ i ih =>
    apply nextStep M _ _ (i+1) _ (pay (i+1) (by omega))
    exact le_trans (ih (by omega)) (rise i (by omega))

theorem joinConflict (ax byy ay bx : ℕ)
    (separated : ax ≤ ay → bx < byy) (sorted : byy ≤ bx) : ay < ax := by
  omega

theorem intervalLength (ax bx ay byy d : ℕ)
    (cross : ax ≤ ay) (gap : bx + ay + d ≤ ax + byy) :
    bx + d ≤ byy := by
  omega

#print axioms nextStep
#print axioms forced
#print axioms joinConflict
#print axioms intervalLength
end ActiveBank
