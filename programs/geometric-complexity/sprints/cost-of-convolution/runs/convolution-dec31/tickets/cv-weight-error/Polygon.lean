import Threshold

namespace WeightError

/-- Each block has 2h vertices. Reflect a block consisting of one
    middle edge into the second half of a doubled prefix. -/
theorem middle (h b j : ℤ) :
    let a := j * (2*h) + h - 1
    let a' := (2*b - 1 - j) * (2*h) + h - 1
    2*b*(2*h) - 1 - (a+1) = a' ∧ 2*b*(2*h) - 1 - a = a'+1 := by
  dsimp only
  constructor <;> ring

/-- Old and reflected blocks give precisely the doubled index list. -/
theorem double (b k : ℤ) (pos : 0 < b) :
    (0 ≤ k ∧ k < 2*b) ↔
      ∃ j : ℤ, 0 ≤ j ∧ j < b ∧ (k = j ∨ k = 2*b-1-j) := by
  constructor
  · intro bounds
    by_cases h : k < b
    · exact ⟨k, bounds.1, h, Or.inl rfl⟩
    · exact ⟨2*b-1-k, by omega, by omega, Or.inr (by omega)⟩
  · rintro ⟨j, a, c, d⟩
    omega

/-- At most one pair can put both normals on the boundary. -/
theorem even {I : Type} [Fintype I] (hits : I → ℝ)
    (one : ∀ i, 1 ≤ hits i) (two : ∀ i, hits i ≤ 2)
    (apart : ∀ i j, hits i > 1 → hits j > 1 → i = j) :
    0 ≤ 2 * (∑ i, hits i) - 2 * (Fintype.card I : ℝ) ∧
      2 * (∑ i, hits i) - 2 * (Fintype.card I : ℝ) ≤ 2 := by
  classical
  have lower : (Fintype.card I : ℝ) ≤ ∑ i, hits i := by
    simpa using (Finset.sum_le_sum (s := Finset.univ)
      (fun i _ => one i) : (∑ _i : I, (1:ℝ)) ≤ ∑ i, hits i)
  by_cases h : ∃ i, hits i > 1
  · obtain ⟨i, hi⟩ := h
    have hle (j : I) : hits j ≤ 1 + (if i = j then (1 : ℝ) else 0) := by
      split
      · linarith [two j]
      · have := not_lt.mp (fun hj => ‹i ≠ j› (apart i j hi hj))
        linarith
    have upper := Finset.sum_le_sum (s := Finset.univ) (fun j _ => hle j)
    simp [Finset.sum_add_distrib] at upper
    constructor <;> linarith
  · push_neg at h
    have upper := Finset.sum_le_sum (s := Finset.univ) (fun j _ => h j)
    simp at upper
    constructor <;> linarith

end WeightError

#print axioms WeightError.middle
#print axioms WeightError.double
#print axioms WeightError.even
