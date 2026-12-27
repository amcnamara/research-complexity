import Std

namespace AcrossTurns

-- Same timestamps on two hits and local continuation through empty
-- lists at turns. The spatial ranks need not yet be monotone here.
theorem tied (pass : Nat → Nat) (l r i j : Nat)
    (a : l ≤ i ∧ i ≤ r) (b : l ≤ j ∧ j ≤ r)
    (stay : ∀ k, l ≤ k → k < r → pass k = pass (k+1)) :
    pass i = pass j := by
  have same : ∀ t, l ≤ t → t ≤ r → pass t = pass l := by
    intro t
    induction t with
    | zero =>
      intro lo _
      rw [show l = 0 by omega]
    | succ t ih =>
      intro lo hi
      by_cases h : l = t+1
      · rw [h]
      rw [← stay t (by omega) (by omega)]
      exact ih (by omega) (by omega)
  exact (same i a.1 a.2).trans (same j b.1 b.2).symm

-- Hit times follow the witness path, in a completely arbitrary order.
theorem one (pass time l r : Nat → Nat) (n : Nat)
    (a : ∀ k, k < n → l k ≤ time k ∧ time k ≤ r k)
    (b : ∀ k, k < n → l k ≤ time (k+1) ∧ time (k+1) ≤ r k)
    (stay : ∀ k, k < n → ∀ h, l k ≤ h → h < r k → pass h = pass (h+1)) :
    ∀ k, k ≤ n → pass (time k) = pass (time 0) := by
  intro k
  induction k with
  | zero => exact fun _ => rfl
  | succ k ih =>
    intro le
    have e := tied pass _ _ _ _ (a k le) (b k le) (stay k le)
    exact e.symm.trans (ih (by omega))

theorem maxTime (p : Nat → Prop) (T : Nat) (bound : ∀ t, p t → t ≤ T)
    (existsHit : ∃ i, p i) : ∃ c, p c ∧ ∀ i, p i → i ≤ c := by
  induction T with
  | zero =>
    obtain ⟨i, h⟩ := existsHit
    exact ⟨i, h, fun j hj => Nat.le_trans (bound j hj) (Nat.zero_le i)⟩
  | succ T ih =>
    by_cases h : p (T+1)
    · exact ⟨_, h, bound⟩
    apply ih
    intro t ht
    have e : t ≠ T+1 := fun eq => h (eq ▸ ht)
    have := bound t ht
    omega

-- Early is the prefix color in spatial order. Times are chronological.
-- On a forward sweep Early is downward closed, on a reverse one its
-- complement is downward closed. The cut can lie inside a single visit.
theorem cut (hit early : Nat → Prop) (T : Nat)
    (bound : ∀ t, hit t → t ≤ T)
    (both : (∃ i, hit i ∧ early i) ∧ (∃ j, hit j ∧ ¬early j))
    (order : (∀ i j, hit i → hit j → i ≤ j → early j → early i) ∨
             (∀ i j, hit i → hit j → i ≤ j → early i → early j)) :
    ∃ c, (∀ i, hit i → (early i ↔ i ≤ c)) ∨ (∀ i, hit i → (early i ↔ c < i)) := by
  rcases order with forward | backward
  · obtain ⟨c, ⟨hc, ec⟩, greatest⟩ :=
      maxTime (fun i => hit i ∧ early i) T (fun i h => bound i h.1) both.1
    exact ⟨c, .inl fun i hi =>
      ⟨fun e => greatest i ⟨hi,e⟩, fun le => forward i c hi hc le ec⟩⟩
  · obtain ⟨c, ⟨hc, lc⟩, greatest⟩ :=
      maxTime (fun i => hit i ∧ ¬early i) T (fun i h => bound i h.1) both.2
    refine ⟨c, .inr ?_⟩
    intro i hi
    constructor
    · exact fun e => Nat.lt_of_not_ge (fun le => lc (backward i c hi hc le e))
    · intro lt
      exact Classical.byContradiction (fun no => Nat.not_le.mpr lt (greatest i ⟨hi,no⟩))

#print axioms tied
#print axioms one
#print axioms cut
end AcrossTurns
