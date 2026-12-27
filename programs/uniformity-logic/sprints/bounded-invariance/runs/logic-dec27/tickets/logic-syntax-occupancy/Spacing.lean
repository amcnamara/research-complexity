import Std

namespace RowSpacing

theorem last {D : Nat → Prop} {s p u : Nat}
    (room : p ≤ s) (trailer : D s) (noneT : ∀ t, t < s → ¬D t)
    (reader : D (p+u)) (noneP : ∀ t, t < u → ¬D (p+t)) :
    p+u = s := by
  have lo : s ≤ p+u := Nat.le_of_not_gt (fun h => noneT _ h reader)
  have hi : u ≤ s-p := by
    apply Nat.le_of_not_gt
    intro h
    apply noneP _ h
    rwa [Nat.add_sub_of_le room]
  omega

theorem headers {H : Nat → Prop} {p s u : Nat}
    (pos : 0 < p) (stop : p+u = s)
    (shift : ∀ i, i < u → (H i ↔ H (i+p)))
    (start : H u) (suffix : ∀ i, u < i → i < s → ¬H i)
    (i : Nat) (inRow : i < s) :
    H i ↔ ∃ n : Nat, i + (n+1)*p = s := by
  suffices ∀ d a : Nat, a+d = s → a < s →
      (H a ↔ ∃ n : Nat, a + (n+1)*p = s) from
    this (s-i) i (by omega) inRow
  intro d
  induction d using Nat.strongRecOn with
  | ind d ih =>
    intro a eq lt
    by_cases before : a < u
    · rw [shift a before, ih (d-p) (by omega) (a+p) (by omega) (by omega)]
      constructor
      · rintro ⟨n, hn⟩
        exact ⟨n+1, by rw [Nat.succ_mul]; omega⟩
      · rintro ⟨_|n, hn⟩
        · simp only [Nat.zero_add, Nat.one_mul] at hn
          omega
        · rw [Nat.succ_mul] at hn
          exact ⟨n, by omega⟩
    · by_cases atLast : a = u
      · subst a
        exact ⟨fun _ => ⟨0, by simp; omega⟩, fun _ => start⟩
      · constructor
        · intro h
          exact (suffix a (by omega) lt h).elim
        · rintro ⟨n, hn⟩
          rw [Nat.succ_mul] at hn
          omega

#print axioms last
#print axioms headers

end RowSpacing
