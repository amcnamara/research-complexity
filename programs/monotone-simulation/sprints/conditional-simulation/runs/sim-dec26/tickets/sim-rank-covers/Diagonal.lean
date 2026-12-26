import Std

/-! Finite diagonal selection, suffix comparisons and removal of the weight tie. -/
namespace CoverDiagonal

def last (r : Nat → Nat) : Nat → Nat
  | 0 => 0
  | t + 1 => if t + 1 ≤ r (t + 1) then t + 1 else last r t

theorem greatest (r : Nat → Nat) (k : Nat) :
    last r k ≤ k ∧ last r k ≤ r (last r k) ∧
      (∀ i, i ≤ k → i ≤ r i → i ≤ last r k) := by
  induction k with
  | zero => simp [last]
  | succ k ih =>
    rw [last]
    split
    · exact ⟨Nat.le_refl _, by assumption, fun _ b _ => b⟩
    · obtain ⟨le, self, max⟩ := ih
      refine ⟨by omega, self, ?_⟩
      intro i lt ok
      by_cases he : i = k + 1
      · subst i
        contradiction
      · exact max i (by omega) ok

theorem plateau (r : Nat → Nat) (K : Nat) (bound : ∀ i, r i < K)
    (inc : ∀ i, r i ≤ r (i + 1)) :
    last r K < K ∧ r (last r K) = last r K ∧ r (last r K + 1) = last r K := by
  obtain ⟨_, ge, max⟩ := greatest r K
  have lt : last r K < K := Nat.lt_of_le_of_lt ge (bound _)
  have stop : r (last r K + 1) < last r K + 1 := by
    apply Nat.lt_of_not_le; intro bad
    have := max (last r K + 1) lt (by omega)
    omega
  have := inc (last r K)
  omega

theorem suffix (r : Nat → Nat) (K j : Nat) (bound : ∀ i, r i < K) :
    j ≤ last r K ↔ ∃ i, j ≤ i ∧ i < K ∧ i ≤ r i := by
  obtain ⟨_, ge, max⟩ := greatest r K
  constructor
  · exact fun le => ⟨_, le, Nat.lt_of_le_of_lt ge (bound _), ge⟩
  · rintro ⟨i, ji, ik, ok⟩
    exact Nat.le_trans ji (max i (Nat.le_of_lt ik) ok)

variable {T : Type}

/-- Guards can be arbitrary on the wrong rank. The gap is between two
consecutive images at the chosen diagonal index. -/
theorem read (F : Prop) (r w : Nat → Nat) (K : Nat)
    (bound : ∀ i, r i < K) (inc : ∀ i, r i ≤ r (i+1))
    (guard : Nat → T → Nat → Prop) (label : Nat → T → Nat)
    (persist : ∀ i t, guard i t i → guard i t (i+1))
    (yes : F → ∀ i, i < K → ∃ t, guard (r i) t i ∧ label (r i) t ≤ w i)
    (no : ¬F → ∀ i, i ≤ K → ∀ t, guard (r i) t i → w i ≤ label (r i) t)
    (c : Nat) (lo : w (last r K) ≤ c) (hi : c < w (last r K + 1)) :
    F ↔ ∃ t, guard (last r K) t (last r K) ∧ label (last r K) t ≤ c := by
  obtain ⟨lt, here, next⟩ := plateau r K bound inc
  constructor
  · intro h
    have pos := yes h _ lt
    rw [here] at pos
    obtain ⟨t, enabled, le⟩ := pos
    exact ⟨t, enabled, Nat.le_trans le lo⟩
  · rintro ⟨t, enabled, le⟩
    by_cases h : F
    · exact h
    have neg := no h (last r K + 1) lt t
    rw [next] at neg
    have := neg (persist _ _ enabled)
    omega

#print axioms greatest
#print axioms plateau
#print axioms suffix
#print axioms read
end CoverDiagonal
