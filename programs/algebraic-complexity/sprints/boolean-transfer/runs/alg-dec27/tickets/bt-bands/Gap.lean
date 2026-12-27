import Std

/-!
Height separator in (4) of gap.md. The list of heights of the
unfixed tables may be in any order and have repeated values.
-/

namespace BandGap

/-- One interval of width B is empty. Remove a point from the
    first interval when it is occupied and shift the lower end. -/
theorem emptyInterval (B : Nat) (xs : List Nat) (lo : Nat) :
    ∃ t, lo ≤ t ∧ t ≤ lo + B * xs.length ∧
      ∀ x ∈ xs, x ≤ t ∨ t + B < x := by
  generalize e : xs.length = n
  induction n generalizing xs lo with
  | zero =>
    have h : xs = [] := List.length_eq_zero_iff.mp e
    exact ⟨lo, by omega, by omega, by simp [h]⟩
  | succ n ih =>
    by_cases hit : ∃ x ∈ xs, lo < x ∧ x ≤ lo + B
    · obtain ⟨x, hx, _, upper⟩ := hit
      have len : (xs.erase x).length + 1 = xs.length := by
        have h := List.length_erase_of_mem hx
        have p := List.length_pos_of_mem hx
        omega
      obtain ⟨t, lower, bound, empty⟩ :=
        ih (xs.erase x) (lo + B) (by omega)
      refine ⟨t, by omega, ?_, ?_⟩
      · rw [Nat.mul_succ]
        omega
      · intro y hy
        by_cases eq : y = x
        · left; omega
        · exact empty y ((List.mem_erase_of_ne eq).mpr hy)
    · refine ⟨lo, Nat.le_refl _, by omega, ?_⟩
      intro x hx
      by_cases l : x ≤ lo
      · exact Or.inl l
      · right
        by_cases h : lo + B < x
        · exact h
        · exact False.elim (hit ⟨x, hx, by omega, by omega⟩)

/-- No band satisfying the height bound can meet both parts. -/
theorem separator (T B : Nat) (xs : List Nat)
    (short : B * (xs.length + 1) < T) :
    ∃ t, t + B < T ∧
      ∀ a ∈ 0 :: T :: xs, ∀ b ∈ 0 :: T :: xs,
        a ≤ b + B → b ≤ a + B → (a ≤ t ↔ b ≤ t) := by
  obtain ⟨t, _, bound, empty⟩ := emptyInterval B xs 0
  rw [Nat.mul_succ] at short
  have h : t + B < T := by omega
  have all : ∀ a ∈ 0 :: T :: xs, a ≤ t ∨ t + B < a := by
    intro a ha
    simp only [List.mem_cons] at ha
    rcases ha with rfl | rfl | e
    · left; omega
    · exact Or.inr h
    · exact empty a e
  refine ⟨t,h,?_⟩
  intro a ha b hb hab hba
  have p := all a ha
  have q := all b hb
  omega

/-- Lanes have column = row + offset, with offset ≤ W. -/
theorem mixed (x y i j W L : Nat) (hi : i ≤ W) (hj : j ≤ W)
    (band : (x ≤ y + L ∧ y ≤ x + L) ∨
            (x+i ≤ y+j+L ∧ y+j ≤ x+i+L)) :
    x ≤ y + (L+W) ∧ y ≤ x + (L+W) := by omega

#print axioms BandGap.separator
#print axioms BandGap.mixed
end BandGap
