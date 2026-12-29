import Mathlib.Data.Nat.Basic

namespace Padding

/-- The two one-sided tests outside the bin do not require a
promise about any inadmissible mask. -/
theorem tails (P n j g : ℕ) (size : n ≤ P) (width : 0 < g)
    (f : ℕ → Prop) (increase : ∀ a b, a ≤ b → f a → f b) :
    ((∀ u, u ≤ P → P ≤ n+u → n+u < P+g → f u) →
        P ≤ n+j → f j) ∧
    ((∀ u, u ≤ P → P ≤ n+u → n+u < P+g → ¬f u) →
        j ≤ P → n+j < P+g → ¬f j) := by
  constructor
  · intro ok lo
    exact increase (P-n) j (by omega) (ok _ (by omega) (by omega) (by omega))
  · intro ok cap low val
    exact ok (max j (P-n)) (by omega) (by omega) (by omega)
      (increase _ _ (le_max_left j (P-n)) val)

theorem shift (P n b a g : ℕ) (size : n ≤ P) :
    (a ≤ n+b ↔ a+(P-n) ≤ P+b) ∧
    (a+g ≤ n+b ↔ a+(P+g-n) ≤ P+b) := by omega

variable {I : Type}

/-- If a profile still passes at the adverse weight, its live
entry certifies a contradictory protected comparison. -/
theorem profiles (v : I → ℕ) (A : Type) (a : A → I → ℕ)
    (gate : A → Prop) (g : ℕ)
    (stop : ∀ b, (∀ i, a b i + g ≤ v i) → ¬gate b) :
    ¬∃ b, gate b ∧ ∀ i, a b i + g ≤ v i := by
  rintro ⟨b,h,k⟩
  exact stop b k h

theorem window (d l h g s u t e : ℕ)
    (high : s+u ≤ d*h+e)
    (width : d*(h-l)+e < g) (asc : l ≤ h) :
    s + u + t < d*l+g+t := by
  have step : d*(h-l)+d*l = d*h := by rw [← Nat.mul_add, Nat.sub_add_cancel asc]
  omega

#print axioms tails
#print axioms shift
#print axioms profiles
#print axioms window
end Padding
