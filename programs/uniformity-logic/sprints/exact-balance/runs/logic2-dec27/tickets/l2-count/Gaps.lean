import Std

namespace RootGaps

-- After the finitely many exceptions, a homogeneous recurrence with
-- nonzero leading coefficient supplies Step at its width.
def Step (a : Nat → Int) (N w : Nat) : Prop :=
  ∀ n, N ≤ n → (∀ j, j < w → a (n + j) = 0) → a (n + w) = 0

theorem propagate {a : Nat → Int} {N w s : Nat}
    (h : Step a N w) (start : N ≤ s) (gap : ∀ j, j < w → a (s + j) = 0) :
    ∀ n, s ≤ n → a n = 0 := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn
    by_cases near : n < s + w
    · have e := gap (n - s) (by omega)
      rwa [show s + (n - s) = n by omega] at e
    · have e := h (n - w) (by omega) (fun j hj => ih _ (by omega) (by omega))
      rwa [show n - w + w = n by omega] at e

def tick (c k : Nat) := c * (k+1) * (k+1)

theorem tick_mono (c : Nat) {i j : Nat} (le : i ≤ j) : tick c i ≤ tick c j :=
  Nat.mul_le_mul (Nat.mul_le_mul_left c (by omega)) (by omega)

theorem square_tail (a : Nat → Int) (N w c : Nat) (hc : 1 ≤ c)
    (h : Step a N w) (hs : ∀ n, a n ≠ 0 → ∃ k, n = tick c k) :
    ∃ s, ∀ n, s ≤ n → a n = 0 := by
  let k := N+w
  have base : k + 1 ≤ c * (k+1) := by
    simpa using Nat.mul_le_mul_right (k+1) hc
  have floor : c * (k+1) ≤ tick c k := by
    unfold tick
    simpa using Nat.mul_le_mul_left (c*(k+1)) (show 1 ≤ k+1 by omega)
  have jump : tick c k + w < tick c (k+1) := by
    calc
      tick c k + w < tick c k + c*(k+1) := by omega
      _ = c*(k+1)*(k+1+1) := (Nat.mul_succ _ _).symm
      _ ≤ tick c (k+1) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left c (by omega))
  refine ⟨tick c k + 1, propagate h (by omega) ?_⟩
  intro j hj
  by_cases hn : a (tick c k + 1 + j) = 0
  · exact hn
  obtain ⟨i, e⟩ := hs _ hn
  by_cases test : i ≤ k
  · have := tick_mono c test
    omega
  · have := tick_mono c (show k+1 ≤ i by omega)
    omega

#print axioms propagate
#print axioms square_tail
end RootGaps
