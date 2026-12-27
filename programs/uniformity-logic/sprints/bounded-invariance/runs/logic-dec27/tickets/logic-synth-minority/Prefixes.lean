import Std

namespace Minority

/-- Levels start at one. Appending the new high bit gives either w or w + 2^j. -/
theorem covers (A B : Nat → Nat → Prop) (levels : Nat)
    (first : 1 ≤ levels → ∀ w, w < 2 → B 1 w)
    (branches : ∀ j, 1 ≤ j → j < levels → ∀ w, w < 2^j → A j w →
      B (j+1) w ∧ B (j+1) (w + 2^j))
    (back : ∀ j, 1 ≤ j → j ≤ levels → ∀ w, B j w → A j w) :
    ∀ j, 1 ≤ j → j ≤ levels → ∀ w, w < 2^j → A j w ∧ B j w := by
  intro j
  induction j with
  | zero => omega
  | succ j ih =>
    intro lo hi w hw
    suffices h : B (j+1) w from ⟨back (j+1) lo hi w h, h⟩
    by_cases hz : j = 0
    · subst j
      exact first hi w (by simpa using hw)
    have step := branches j (by omega) hi
    by_cases low : w < 2^j
    · exact (step w low (ih (by omega) (by omega) w low).1).1
    · rw [Nat.pow_succ] at hw
      have rest : w - 2^j < 2^j := by omega
      have h := (step _ rest (ih (by omega) (by omega) _ rest).1).2
      rw [Nat.sub_add_cancel (by omega : 2^j ≤ w)] at h
      exact h

/-- All word roles together omit exactly three zeros at every level. -/
def words (C : Nat) : Nat → Nat
  | 0 => 0
  | m+1 => words C m + (C * 2^(m+1) - 3)

theorem population (C m : Nat) (hc : 3 ≤ C) :
    (2*C-1) + 3*m + words C m + 1 = C * 2^(m+1) := by
  induction m with
  | zero =>
    simp only [words, Nat.pow_one]
    omega
  | succ m ih =>
    have h : 3 ≤ C * 2^(m+1) := by omega
    rw [words, Nat.pow_succ 2 (m+1), ← Nat.mul_assoc]
    omega

/-- The surplus includes failed selectors or any other excess over the level bounds. -/
theorem saturation (D m n surplus : Nat) (hc : 3 ≤ 2^D)
    (floor : (2*2^D-1) + 3*m + words (2^D) m + surplus ≤ n)
    (qualifies : n+1 ≤ 2^((D+1)+m)) :
    surplus = 0 ∧ n+1 = 2^((D+1)+m) := by
  have h := population (2^D) m hc
  rw [← Nat.pow_add, show D+(m+1) = D+1+m by omega] at h
  omega

#print axioms covers
#print axioms population
#print axioms saturation

end Minority
