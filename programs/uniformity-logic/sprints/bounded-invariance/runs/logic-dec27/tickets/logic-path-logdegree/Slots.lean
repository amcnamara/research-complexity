import Std

namespace SlotCount

/-- Readings are letters of type α for successful candidates, or none
    when all readings are failed candidates. The initial slot must
    agree at the places where the requested word wants none. -/
theorem cover {α W : Type} {h : Nat} (read : W → Nat → Option α)
    (edit : ∀ x : W, ∀ j, j < h → ∀ a : α, ∃ y,
        read y j = some a ∧ ∀ i, i < h → i ≠ j → read y i = read x i)
    (want : Nat → Option α) (start : W)
    (star : ∀ i, i < h → want i = none → read start i = none) :
    ∃ y, ∀ i, i < h → read y i = want i := by
  have step : ∀ d, d ≤ h → ∃ x,
      (∀ i, i < d → read x i = want i) ∧
      (∀ i, d ≤ i → i < h → read x i = read start i) := by
    intro d
    induction d with
    | zero => exact fun _ => ⟨start,fun i hi => by omega,fun _ _ _ => rfl⟩
    | succ d ih =>
      intro hd
      obtain ⟨x,lo,hi⟩ := ih (by omega)
      cases eq : want d with
      | none =>
        refine ⟨x,?_,fun i h1 h2 => hi i (by omega) h2⟩
        intro i lt
        by_cases e : i = d
        · subst i
          rw [hi d (by omega) (by omega), star d (by omega) eq, eq]
        exact lo i (by omega)
      | some a =>
        obtain ⟨y,v,stay⟩ := edit x d hd a
        refine ⟨y,?_,?_⟩
        · intro i lt
          by_cases e : i = d
          · subst i
            exact v.trans eq.symm
          exact (stay i (by omega) e).trans (lo i (by omega))
        · intro i h1 h2
          exact (stay i h2 (by omega)).trans (hi i (by omega) h2)
  obtain ⟨x,ok,_⟩ := step h (by omega)
  exact ⟨x,ok⟩

/-- f is 1 if some candidate failed, otherwise 0. The extra symbol
    from cover consumes the allowance even if several failures merge. -/
theorem ceilVotes (u k b bonus f slots capacity : Nat)
    (votes : k ≤ b + bonus) (one : bonus ≤ 1)
    (words : (b+f)^u ≤ slots) (size : slots ≤ capacity)
    (strict : capacity < k^u) :
    b + 1 = k ∧ bonus = 1 ∧ f = 0 := by
  have lt : b+f < k := by
    apply Nat.lt_of_not_le
    intro rev
    have le := Nat.pow_le_pow_left rev u
    omega
  omega

theorem floorVotes (h k b f slots : Nat) (pos : h ≠ 0)
    (votes : k ≤ b) (words : (b+f)^h ≤ slots) (size : slots ≤ k^h) :
    b = k ∧ f = 0 ∧ slots = k^h := by
  have le : b+f ≤ k := by
    apply Nat.le_of_not_gt
    intro rev
    exact (Nat.not_le_of_lt (Nat.pow_lt_pow_left rev pos)) (Nat.le_trans words size)
  have eq : b+f = k := by omega
  rw [eq] at words
  omega

#print axioms cover
#print axioms ceilVotes
#print axioms floorVotes
end SlotCount
