import Mathlib.Tactic.Linarith

namespace MixedClock

/-- Lift a run of consecutive residues through at most two copies
    of the sorted list. Empty residue buckets are harmless. -/
theorem twoPasses {R : ℕ} (p : 0 < R) (start : ℤ) :
    ∃ slot : ℕ → ℤ,
      (∀ t < R, 0 ≤ slot t ∧ slot t < 2*R ∧ slot t % R = (start+t) % R) ∧
      StrictMono slot := by
  refine ⟨fun t => start % R + t,?_,?_⟩
  · intro t ht
    have lo := Int.emod_nonneg start (show (R:ℤ) ≠ 0 by omega)
    have hi := Int.emod_lt_of_pos start (show (0:ℤ) < R by omega)
    dsimp
    refine ⟨by omega,by omega,?_⟩
    exact Int.emod_add_emod start R t
  intro a b lt
  dsimp
  omega

/-- The lower part of each group still supplies at least half a walk. -/
theorem retained {R w v a i : ℕ} (hv : v = min w (R/2)) (lo : a ≤ i)
    (hi : i < a+v) : i-a+1 ≤ w ∧ R/2 ≤ R-(i-a) := by
  omega

#print axioms twoPasses
#print axioms retained
end MixedClock
