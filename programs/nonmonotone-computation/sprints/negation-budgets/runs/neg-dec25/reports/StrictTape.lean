import Std

namespace StrictTape

/-- A walk with unit steps must hit every integer between its endpoints. -/
theorem cross (a : Nat → Nat) (n k : Nat)
    (step : ∀ i < n, a (i+1) ≤ a i + 1 ∧ a i ≤ a (i+1) + 1)
    (ends : (a 0 ≤ k ∧ k ≤ a n) ∨ (a n ≤ k ∧ k ≤ a 0)) :
    ∃ i ≤ n, a i = k := by
  induction n with
  | zero => exact ⟨0, Nat.le_refl _, by omega⟩
  | succ n ih =>
    by_cases h : a (n + 1) = k
    · exact ⟨n + 1, Nat.le_refl _, h⟩
    have adj := step n (by omega)
    obtain ⟨i, hi, eq⟩ := ih (fun j hj => step j (by omega)) (by omega)
    exact ⟨i, by omega, eq⟩

/-- Prefix flips end at the complementary word. -/
theorem balance (a : Nat → Nat) (k : Nat)
    (step : ∀ i < 2*k, a (i+1) ≤ a i + 1 ∧ a i ≤ a (i+1) + 1)
    (ends : a 0 + a (2*k) = 2*k) :
    ∃ i ≤ 2*k, a i = k := by
  apply cross a (2*k) k step
  omega

/-- Fold a strict majority of 2t frozen trials into one odd score cut. -/
theorem fold (t u y f j : Nat)
    (votes : (f = 0 ∧ y < t) ∨ (f = 1 ∧ t < y)) :
    2 * (u / 2) + f ≥ 2*j+1 ↔
    (u ≥ 2*j+2 ∨ (u ≥ 2*j ∧ u+y ≥ 2*j+t+1)) := by
  omega

/-- The last NOT suffices to distinguish the two intervals of the raw sum. -/
theorem switch (t v z f : Nat) (hv : v ≤ t) (hz : z < 2*t) :
    ((2*v+z) % (2*t) + 2*f ≥ t + 1) ↔
    (2*(v+f)+z ≥ 3*t+1 ∨ (2*(v+f)+z ≥ t+1 ∧ ¬(2*v+z ≥ 2*t))) := by
  by_cases a : 2*v+z < 2*t
  · rw [Nat.mod_eq_of_lt a]
    omega
  · rw [Nat.mod_eq_sub_mod (show 2*v+z ≥ 2*t by omega),
        Nat.mod_eq_of_lt (show 2*v+z-2*t < 2*t by omega)]
    omega

#print axioms balance
#print axioms fold
#print axioms switch

end StrictTape
