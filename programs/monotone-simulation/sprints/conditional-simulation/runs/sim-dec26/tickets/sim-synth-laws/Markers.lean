import Std

namespace Markers

/- A positive threshold on all other positions is an exclusion test
   when the total count is known. This applies twice to the markers. -/
theorem excludeOne (bit : Bool) (others total : Nat)
    (count : others + bit.toNat = total) :
    total ≤ others ↔ bit = false := by
  cases bit <;> simp at * <;> omega

/-- Adjacent weights in the same message and separation between branches. -/
theorem withinPair (z y offset : Nat) (order : y ≤ z) :
    offset+y < offset+z+1 ∧ offset+z+1 < offset+z+2+y := by omega

theorem branch (W h q span first last firstNext : Nat)
    (count : span ≤ q)
    (width : last ≤ first + (3*h+2)*span)
    (gap : first + W + (3*h+2)*q ≤ firstNext) :
    last + W ≤ firstNext := by
  have := Nat.mul_le_mul_left (3*h+2) count
  omega

/- T i w is the scaled upper tail at position i. If it is positive,
   the least support weight at or above w has exactly this upper tail.
   An e-loss per link allows a strict path through the occupied weights
   because opposite signs cannot occupy the same weight. -/
theorem path (T : Nat → Nat → Nat) (occupied : Nat → Nat → Prop)
    (e m : Nat) (budget : m*e < T 0 0)
    (attained : ∀ i, i ≤ m → ∀ w, 0 < T i w →
      ∃ k, w ≤ k ∧ occupied i k ∧ T i k = T i w)
    (tails : ∀ i, i < m → ∀ w, T i w ≤ T (i+1) w + e)
    (opp : ∀ i, i < m → ∀ w, occupied i w → ¬ occupied (i+1) w) :
    ∃ a : Nat → Nat, (∀ i, i ≤ m → occupied i (a i)) ∧
      (∀ i, i < m → a i < a (i+1)) ∧ T 0 0 ≤ T m (a m) + m*e := by
  induction m with
  | zero =>
    have pos : 0 < T 0 0 := by omega
    obtain ⟨a, _, ha, he⟩ := attained 0 (by omega) 0 pos
    refine ⟨fun _ => a, ?_, ?_, ?_⟩
    · intro i hi
      have : i = 0 := by omega
      rwa [this]
    · intro i hi
      omega
    · simp [he]
  | succ m ih =>
    rw [Nat.succ_mul] at budget
    obtain ⟨a, ha, hs, he⟩ := ih (by omega)
      (fun i hi => attained i (by omega))
      (fun i hi => tails i (by omega))
      (fun i hi => opp i (by omega))
    have t := tails m (by omega) (a m)
    have pos : 0 < T (m+1) (a m) := by omega
    obtain ⟨b, lo, hb, be⟩ := attained (m+1) (by omega) (a m) pos
    have ne : a m ≠ b := by
      intro eq
      exact opp m (by omega) b (eq ▸ ha m (by omega)) hb
    refine ⟨fun i => if i ≤ m then a i else b, ?_, ?_, ?_⟩
    · intro i hi
      dsimp only
      split
      · exact ha i (by omega)
      · have : i = m+1 := by omega
        rwa [this]
    · intro i hi
      dsimp only
      rw [if_pos (show i ≤ m by omega)]
      split
      · exact hs i (by omega)
      · have : i = m := by omega
        rw [this]
        omega
    · dsimp only
      rw [if_neg (show ¬ m+1 ≤ m by omega), Nat.succ_mul]
      omega

/-- On each chosen block the opposite bit has final mass zero.
    Bound its initial mass by the sum of all allowable directed losses. -/
theorem pull (u : Nat → Nat) (k e : Nat) (h : ∀ i, i < k → u i ≤ u (i+1) + e) :
    u 0 ≤ u k + k * e := by
  induction k with
  | zero => simp
  | succ k ih =>
    have := ih (fun i hi => h i (by omega))
    have := h k (by omega)
    rw [Nat.succ_mul]
    omega

#print axioms excludeOne
#print axioms withinPair
#print axioms branch
#print axioms path
#print axioms pull
end Markers
