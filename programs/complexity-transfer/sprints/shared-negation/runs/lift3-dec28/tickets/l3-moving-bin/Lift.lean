import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.Nat.Basic

namespace MovingBin

/-- For a bounded permission step one can place both endpoints in one
band using identical exterior switches. -/
theorem adjacent (R r a z N : ℕ) (up : r ≤ R) (unit : R ≤ r+1)
    (room : R ≤ a) (two : a < z) (ok : z ≤ N) :
    ∃ j ≤ N, a ≤ r+j ∧ r+j ≤ R+j ∧ R+j ≤ z := by
  exact ⟨a-r, by omega⟩

/-- A direct wire that never enters the paid circuit is still observed
somewhere whenever a change of that source bit changes a required sign. -/
theorem exposed {I O : Type}
    (uses : O → Option I) (i : I)
    (x y : O → Bool)
    (outside : ∀ u, uses u ≠ some i → x u = y u)
    (different : x ≠ y) :
    ∃ u, uses u = some i := by
  by_contra h
  exact different (funext fun u => outside u fun hu => h ⟨u,hu⟩)

theorem injectWire {I O : Type} (s : Finset I) [DecidableEq O]
    (uses : O → Option I) (port : I → O)
    (w : ∀ i ∈ s, uses (port i) = some i) :
    (s.image port).card = s.card := by
  apply Finset.card_image_of_injOn
  intro i hi j hj ij
  apply Option.some.inj
  rw [← w i hi, ← w j hj, ij]

/-- A short target puts the high representative of each success above
the entire receiving negative tail. -/
theorem highTest (p q : ℕ) (l h d : ℕ)
    (yes : Prop) (accept : yes → l ≤ p)
    (reject : ¬ yes → q ≤ h) (gain : p+d ≤ q)
    (short : h < l+d) :
    h < q ↔ yes := by
  constructor
  · intro hit
    by_contra bad
    exact Nat.not_lt_of_ge (reject bad) hit
  · intro win
    have lo := accept win
    omega

/-- One exceptional edge in a test suffices to charge the length. -/
theorem crossing (p q r l h d : ℕ) (lo : l ≤ p)
    (gain : p+d ≤ q) (ordered : q ≤ r) (hi : r ≤ h) :
    l+d ≤ h := by omega

#print axioms adjacent
#print axioms exposed
#print axioms injectWire
#print axioms highTest
#print axioms crossing
end MovingBin
