import Mathlib.Data.Nat.Basic

namespace StrictTails

/-- The unused identity columns have no effect on the target.
This lemma checks the weight, for a start chosen independently of the end. -/
theorem middle {n z p g : ℕ} (hz : z ≤ n) (hl : z ≤ p) (hr : p < z + g) :
    n ≤ p + (n - z) ∧ p + (n - z) < n + g := by omega

theorem bucket {p b l r g : ℕ} (hb : 0 < b)
    (hl : l ≤ p / b) (hr : p / b ≤ r)
    (hw : (r + 1 - l) * b ≤ g) :
    l * b ≤ p ∧ p < l * b + g := by
  have h₁ := (Nat.le_div_iff_mul_le hb).mp hl
  have h₂ := (Nat.div_lt_iff_lt_mul hb).mp (show p / b < r + 1 by omega)
  rw [Nat.sub_mul] at hw
  omega

/-- One middle input supplies both full tails, with no assumption outside it. -/
theorem guard {p b l r g : ℕ} (hb : 0 < b)
    (hw : (r + 1 - l) * b ≤ g) (x yes : Prop)
    (h : l * b ≤ p → p < l * b + g → (x ↔ yes)) :
    (l ≤ p / b → yes → r < p / b ∨ (l ≤ p / b ∧ x)) ∧
    (p / b ≤ r → ¬yes → ¬(r < p / b ∨ (l ≤ p / b ∧ x))) := by
  constructor
  · intro hl hy
    by_cases hr : p / b ≤ r
    · obtain ⟨lo, hi⟩ := bucket hb hl hr hw
      exact Or.inr ⟨hl, (h lo hi).mpr hy⟩
    · exact Or.inl (by omega)
  · rintro hr hn (he | ⟨hl, hx⟩)
    · omega
    · obtain ⟨lo, hi⟩ := bucket hb hl hr hw
      exact hn ((h lo hi).mp hx)

/-- The raw grid meets a wide interval at the first multiple after its start. -/
theorem firstHit {p h g : ℕ} (hg : 0 < g) (width : p + g ≤ h) :
    p < (p / g + 1) * g ∧ (p / g + 1) * g ≤ h := by
  constructor
  · exact (Nat.div_lt_iff_lt_mul hg).mp (by omega)
  · rw [Nat.add_mul, Nat.one_mul]
    exact le_trans (Nat.add_le_add_right (Nat.div_mul_le_self p g) _) width

/-- The last comparison is forced by the order of the guessed and true labels. -/
theorem compareWord {q o m guessed vote : ℕ}
    (hc : guessed + o = m) (hv : vote ≤ 1) :
    (m + 1 ≤ q + vote + o ↔ guessed < q ∨ (guessed = q ∧ vote = 1)) := by omega

#print axioms middle
#print axioms bucket
#print axioms guard
#print axioms firstHit
#print axioms compareWord

end StrictTails
