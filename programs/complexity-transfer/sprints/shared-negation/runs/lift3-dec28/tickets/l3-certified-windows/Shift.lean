import Mathlib.Data.Nat.Basic

namespace CertifiedShift

/-- Integer padding can be negative before saturation. -/
def shift (N d a x c : ℕ) := min N (d + x - (a + c))

theorem threshold (N d a x c i : ℕ) (pos : 1 ≤ i) (fits : i ≤ N) :
    i ≤ shift N d a x c ↔ i + a + c ≤ d + x := by
  unfold shift
  omega

theorem translate (N r d F a z x : ℕ) (small : r ≤ F) (lo : F ≤ x)
    (span : a ≤ z) (hi : x + (z-a) ≤ N) :
    (a ≤ r+d → x ≤ r + shift N d a x 0) ∧
    (r+d ≤ z → r + shift N d a x 0 ≤ x + (z-a)) := by
  unfold shift
  omega

/-- The fixed exterior imposes at most one equation on task activations.
    The mask can lose rank. Neither branch of the formula assumes it
    always loses rank. -/
theorem isolate (N r d F a z x c u : ℕ) (small : u+c ≤ F) (lo : F ≤ x)
    (rank : r ≤ u) (loss : u ≤ r+1) (hi : x + (z-a) ≤ N)
    (left : a ≤ r+d) (right : r+d ≤ z) :
    let y := u + c + shift N d a x c
    x ≤ y ∧ y ≤ x + (z-a) + 1 ∧ y + a + r = r + d + x + u := by
  dsimp [shift]
  omega

#print axioms threshold
#print axioms translate
#print axioms isolate
end CertifiedShift
