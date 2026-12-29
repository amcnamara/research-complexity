import Mathlib.Data.Set.Basic

namespace Bands

/- Abstract clipping on a descending state space.  At a state s,
L is the vector of negative literals.  Holding s fixed, the
remaining circuit C is monotone in their proposed values. -/
variable {S I : Type} (rank : S → ℕ) (clear : S → I → S)
  (L : S → I → Prop) (C : S → (I → Prop) → Prop) (a : ℕ)

def clip : ℕ → S → Prop
  | 0, s => a ≤ rank s
  | n+1, s => a ≤ rank s ∧
      (a+n+1 ≤ rank s ∨ C s (fun i => clip n (clear s i)))

theorem good (mono : ∀ s, Monotone (C s))
    (same : ∀ s i, L s i → clear s i = s)
    (s : S) (ha : a ≤ rank s) (ok : C s (L s)) (n : ℕ) :
    clip rank clear C a n s := by
  induction n with
  | zero => exact ha
  | succ n ih =>
    rw [clip]
    refine ⟨ha,Or.inr (mono s ?_ ok)⟩
    intro i hi
    rw [same s i hi]
    exact ih

theorem bad (mono : ∀ s, Monotone (C s))
    (less : ∀ s i, ¬ L s i → rank (clear s i) < rank s)
    (D : S → Prop) (closed : ∀ s i, D s → D (clear s i))
    (fails : ∀ s, D s → ¬ C s (L s)) (n : ℕ) (s : S)
    (low : rank s < a+n) (ds : D s) : ¬ clip rank clear C a n s := by
  induction n generalizing s with
  | zero =>
    rw [clip]
    omega
  | succ n ih =>
    rw [clip]
    rintro ⟨_,jump|win⟩
    · omega
    · apply fails s ds
      refine mono s ?_ win
      intro i value
      by_contra neg
      have h := less s i neg
      exact ih _ (by omega) (closed _ i ds) value

/-- Shift by any positive count with the true answer enabled on
the upper tail and a sound lower-tail bound on every proposal. -/
theorem shift (e d h : ℕ) (B : ℕ → Prop)
    (rej : ∀ i, e+i ≤ h → ¬ B i)
    (lo : e+d ≤ h) : ¬ ∃ i, i ≤ d ∧ B i := by
  rintro ⟨i,b,u⟩
  exact rej i (by omega) u

theorem remainder (r s w d l j : ℕ)
    (sum : r+s < d*l + d*w) (test : d*l ≤ s+j) :
    r < j+d*w := by omega

theorem uncovered (a c b : Prop) (positive : c ∧ (¬ a → b)) :
    a ∨ (c ∧ b) := by tauto

#print axioms good
#print axioms bad
#print axioms shift
#print axioms remainder
#print axioms uncovered
end Bands
