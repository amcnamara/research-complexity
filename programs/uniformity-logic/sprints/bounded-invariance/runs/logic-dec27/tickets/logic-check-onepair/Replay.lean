import Std

/-! A finite sequence of interval records can be realized simultaneously.
Coordinates are absolute. The allowed symbols at each coordinate can fix
both end markers, and restrict all interior cells to the binary alphabet. -/
namespace IntervalReplay

variable {α : Type}

/-- Neither the initial fill nor the entries outside the recorded intervals
need to agree with a future trace. Only adjacent overlaps are checked. -/
theorem oneWord (n : Nat) (lo hi : Nat → Nat) (record : Nat → Nat → α)
    (allowed : Nat → α → Prop) (fill : Nat → α) (ok : ∀ j, allowed j (fill j))
    (lower : ∀ i < n, lo i ≤ lo (i+1))
    (upper : ∀ i < n, hi i ≤ hi (i+1))
    (valid : ∀ i ≤ n, ∀ j, lo i ≤ j → j ≤ hi i → allowed j (record i j))
    (agree : ∀ i < n, ∀ j, lo (i+1) ≤ j → j ≤ hi i →
      record i j = record (i+1) j) :
    ∃ a : Nat → α, (∀ j, allowed j (a j)) ∧
      ∀ i ≤ n, ∀ j, lo i ≤ j → j ≤ hi i → a j = record i j := by
  induction n with
  | zero =>
    refine ⟨fun j => if lo 0 ≤ j ∧ j ≤ hi 0 then record 0 j else fill j, ?_, ?_⟩
    · intro j
      dsimp only
      split
      · next h => exact valid 0 (Nat.le_refl _) j h.1 h.2
      · exact ok j
    · intro i hi0 j l r
      have : i = 0 := by omega
      subst i
      exact if_pos ⟨l,r⟩
  | succ n ih =>
    obtain ⟨old, legal, saved⟩ := ih
      (fun i lt => lower i (by omega))
      (fun i lt => upper i (by omega))
      (fun i le => valid i (by omega))
      (fun i lt => agree i (by omega))
    refine ⟨fun j => if lo (n+1) ≤ j ∧ j ≤ hi (n+1) then record (n+1) j else old j, ?_, ?_⟩
    · intro j
      dsimp only
      split
      · next h => exact valid _ (Nat.le_refl _) j h.1 h.2
      · exact legal j
    intro i le j l r
    rcases Nat.eq_or_lt_of_le le with e|lt
    · subst i
      exact if_pos ⟨l,r⟩
    dsimp only
    split
    · next h =>
      have chain (k : Nat) (ik : i ≤ k) (kn : k ≤ n) : hi i ≤ hi k := by
        induction k with
        | zero => have : i = 0 := by omega
                  rw [this]
                  exact Nat.le_refl _
        | succ k prev =>
          rcases Nat.eq_or_lt_of_le ik with eq|sm
          · rw [eq]
            exact Nat.le_refl _
          · exact Nat.le_trans (prev (by omega) (by omega)) (upper k (by omega))
      have atLo := Nat.le_trans (lower n (by omega)) h.1
      have atHi := Nat.le_trans r (chain n (by omega) (Nat.le_refl _))
      rw [← agree n (by omega) j h.1 atHi,
          ← saved n (Nat.le_refl _) j atLo atHi]
      exact saved i (by omega) j l r
    · exact saved i (by omega) j l r

#print axioms oneWord
end IntervalReplay
