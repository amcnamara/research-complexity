import Mathlib.Data.Nat.Basic

namespace BothTails
/-- One test correct on the interior level, arbitrary away from it. -/
def upper (l w t e H : ℕ) (B : ℕ → Prop) : Prop :=
  ∃ i, 1 ≤ i ∧ i ≤ H ∧ i ≤ t ∧ l ≤ e + w*i ∧ B i

def lower (h w t e H : ℕ) (B : ℕ → Prop) : Prop :=
  ∀ i, 1 ≤ i → i ≤ H → i < t ∨ h < e + w*i ∨ B i

theorem posSide (l h w t e H : ℕ) (width : h < l+w)
    (B : ℕ → Prop) (tie : 1 ≤ t → t ≤ H → B t) :
    (1 ≤ t → t ≤ H → l ≤ e+w*t → upper l w t e H B) ∧
    (l ≤ e+w*t → lower h w t e H B) := by
  constructor
  · exact fun ht ht' hr => ⟨t, ht, ht', le_rfl, hr, tie ht ht'⟩
  · intro hr i lo hi
    rcases lt_trichotomy i t with lt|eq|gt
    · exact Or.inl lt
    · subst i
      exact Or.inr (Or.inr (tie lo hi))
    · have ht : w*t + w ≤ w*i := by
        rw [← Nat.mul_succ]
        exact Nat.mul_le_mul_left _ gt
      exact Or.inr (Or.inl (by omega))

theorem negSide (l h w t e H : ℕ) (width : h < l+w)
    (B : ℕ → Prop) (tie : 1 ≤ t → t ≤ H → ¬ B t) :
    (e+w*t ≤ h → ¬ upper l w t e H B) ∧
    (1 ≤ t → t ≤ H → e+w*t ≤ h → ¬ lower h w t e H B) := by
  constructor
  · intro hr a
    obtain ⟨i, lo, hi, le, hl, hit⟩ := a
    rcases Nat.eq_or_lt_of_le le with e'|lt
    · subst i
      exact tie lo hi hit
    · have ht : w*i + w ≤ w*t := by
        rw [← Nat.mul_succ]
        exact Nat.mul_le_mul_left _ lt
      omega
  · intro lo hi hr a
    rcases a t lo hi with lt|gt|hit
    · omega
    · omega
    · exact tie lo hi hit

/-- Combining a certificate on either covered side with a comparison on
    the two uncovered tails. No off-domain hypothesis on the latter. -/
theorem join (P N X Y A B C : Prop)
    (pa : P → X → A) (pc : P → C) (pb : P → ¬ X → B)
    (na : N → ¬ A) (nc : N → Y → ¬ C) (nb : N → ¬ Y → ¬ B) :
    (P → A ∨ (C ∧ B)) ∧ (N → ¬ (A ∨ (C ∧ B))) := by
  constructor
  · intro hp
    by_cases hx : X
    · exact Or.inl (pa hp hx)
    · exact Or.inr ⟨pc hp, pb hp hx⟩
  · rintro hn (a|⟨c, b⟩)
    · exact na hn a
    · exact nb hn (fun y => nc hn y c) b

#print axioms posSide
#print axioms negSide
#print axioms join
end BothTails
