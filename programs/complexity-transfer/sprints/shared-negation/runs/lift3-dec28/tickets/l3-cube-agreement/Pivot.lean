import Mathlib.Data.Nat.Basic

/-! Last positive traversal when histories may coincide inside a sign segment. -/
namespace CubeAgreement

def tag (r : ℕ) (g c : ℕ → ℕ) (x : ℕ) (tail : Prop) : Prop :=
  r < g x ∨ (r ≤ g x ∧ (c x < x ∨ (c x = x ∧ tail)))

/-- A constant-history interval must have just one pivot. This makes the
top tag at a word no larger than the bottom tag at every later word. -/
theorem between (r : ℕ) (g c : ℕ → ℕ) (x y : ℕ)
    (xy : x < y) (order : g x ≤ g y) (same : g x = g y → c x = c y)
    (p q : Prop) (yes : tag r g c x p) : tag r g c y q := by
  unfold tag at *
  rcases lt_or_eq_of_le order with lt|eq
  · exact Or.inl (by rcases yes with h|⟨h, _⟩ <;> omega)
  · have := same eq
    rcases yes with h|⟨h, s⟩
    · exact Or.inl (by omega)
    · refine Or.inr ⟨by omega, Or.inl ?_⟩
      rcases s with h|⟨h, _⟩ <;> omega

/-- One step of the comparison. The final flag, suffix and lower bits
need to be right only in the case of complementary current rails. -/
theorem taggedFold (T : ℕ → Prop → Prop)
    (order : ∀ x y, x < y → ∀ p q, T x p → T y q)
    (upper : ∀ x p, T x p → T x True)
    (z x : ℕ) (out tail : Prop)
    (later : (x < z ↔ ¬ T x True) → (tail ↔ T z out)) :
    ((x < z ∧ T x True) ∨ ((x < z ∨ T x True) ∧ tail)) ↔ T z out := by
  by_cases h : x < z
  · by_cases k : T x True
    · simp [h, k, order x z h True out k]
    · simp [h, k, later (by simp [h, k])]
  · by_cases k : T x True
    · simp [h, k, later (by simp [h, k])]
    · have absent : ¬ T z out := by
        intro yes
        apply k
        rcases lt_or_eq_of_le (Nat.le_of_not_gt h) with hz|hz
        · exact order z x hz out True yes
        · subst z
          exact upper x out yes
      simp [h, k, absent]

#print axioms between
#print axioms taggedFold
end CubeAgreement
