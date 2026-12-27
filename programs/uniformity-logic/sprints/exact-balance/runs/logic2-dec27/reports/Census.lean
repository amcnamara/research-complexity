import Std

/- Arithmetic used in the two directions of the mixed census comparison.
   Clock semantics, time bounds and limits are separate hand arguments. -/
namespace BalanceCensus

/-- Error of one observed difference, without monotonicity of estimates. -/
theorem pair_loss (u v a b t : Int) (h : v - u = t) :
    (b - a - t).natAbs ≤ (b - v).natAbs + (a - u).natAbs := by
  omega

/-- A known part and a bound on the residual allow safe clipping. -/
theorem clip_loss (z t l w : Int) (hl : l ≤ t) (hu : t ≤ l + w) :
    (min (l + w) (max l z) - t).natAbs ≤ min w.natAbs (z - t).natAbs := by
  omega

/-- Delaying an event to a common endpoint only changes the intervening entries. -/
def area (u v : Nat) : Nat → Nat
  | 0 => 0
  | x + 1 => area u v x + if u ≤ x ∧ x < v then 1 else 0

theorem clipped_area (u v x : Nat) :
    area u v x = min x v - min x u := by
  induction x with
  | zero => simp [area]
  | succ x ih =>
    rw [area, ih]
    split <;> omega

/-- The bound remains valid if the endpoint lies beyond the horizon. -/
theorem band_loss (u v x r D : Nat) (h : 2^r * (v - u) ≤ D) :
    2^r * area u v x ≤ D := by
  rw [clipped_area]
  exact Nat.le_trans (Nat.mul_le_mul_left _ (show min x v - min x u ≤ v - u by omega)) h

/-- At the true census a single correct table suffices. False tables may
    contribute any verified smaller census, including zero. -/
theorem verified_max (xs : List Nat) (t : Nat)
    (safe : ∀ x ∈ xs, x ≤ t) (hit : t = 0 ∨ t ∈ xs) :
    xs.foldr max 0 = t := by
  have bounds (ys : List Nat) (hy : ∀ y ∈ ys, y ≤ t) :
      ys.foldr max 0 ≤ t ∧ (∀ y ∈ ys, y ≤ ys.foldr max 0) := by
    induction ys with
    | nil => simp
    | cons a ys ih =>
      simp only [List.mem_cons, forall_eq_or_imp, List.foldr_cons] at *
      obtain ⟨l, u⟩ := ih hy.2
      refine ⟨?_, ?_, ?_⟩
      · have := hy.1
        omega
      · omega
      · intro y h
        have := u y h
        omega
  obtain ⟨l,u⟩ := bounds xs safe
  rcases hit with h | h
  · omega
  · exact Nat.le_antisymm l (u t h)

end BalanceCensus
