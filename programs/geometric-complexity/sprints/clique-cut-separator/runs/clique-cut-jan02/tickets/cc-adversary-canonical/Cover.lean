import Mathlib.Data.Int.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CanonicalCover

/-- Twice the local mask reading and twice the penalty. -/
def G (x : ℤ) : ℤ := (x-1)*(x-2)
def q (x y z : ℤ) : ℤ :=
  x*y+(1-z)*(3-2*x-2*y)+4*z*(z-1)

theorem genuine (x y z : ℤ) (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) :
    2*q x y z = G (x+y+z) + G (x+z) + G (y+z) + 5*z*(z-1) ∧
    2*(q x y z+1-z-x*y) = 2*G (x+z)+2*G (y+z)+4*z*(z-1) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    constructor <;> unfold G q <;> ring

/-- The digits distinguishing a common zero and the test with both
    endpoints off. The last bound protects all signs. -/
theorem alphabet (x y z : ℤ) (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1)
    (hz : 0 ≤ z ∧ z ≤ 3) :
    (0 ≤ q x y z ∧ q x y z < 32) ∧
    (q x y z = 0 ↔ z = 1-x*y) ∧
    (q x y z = 3 ↔ x = 0 ∧ y = 0 ∧ z = 0) ∧
    -(q x y z) ≤ 1-z-x*y ∧ 1-z-x*y ≤ q x y z := by
  have h : z = 0 ∨ z = 1 ∨ z = 2 ∨ z = 3 := by omega
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases h with rfl | rfl | rfl | rfl <;> decide

/-- Signed low digits need not be nonnegative. -/
theorem radix (a b x y M : ℤ) (hm : 0 < M)
    (hx : -M < 2*x ∧ 2*x < M) (hy : -M < 2*y ∧ 2*y < M)
    (he : M*a+x = M*b+y) : a = b ∧ x = y := by
  have h : a = b := by
    by_contra hn
    rcases lt_or_gt_of_ne hn with ha | ha
    · have h := mul_le_mul_of_nonneg_left (show a+1 ≤ b by omega) hm.le
      nlinarith
    · have h := mul_le_mul_of_nonneg_left (show b+1 ≤ a by omega) hm.le
      nlinarith
  subst b
  exact ⟨rfl, by omega⟩

/-- Containment of a full set of readings in a second copy already
    recovers the additive offset. -/
theorem translate (I : Finset ℤ) (hne : I.Nonempty) (a b : ℤ)
    (h : ∀ i ∈ I, ∃ j ∈ I, i+a = j+b) : a = b := by
  obtain ⟨j,hj,ej⟩ := h _ (I.min'_mem hne)
  obtain ⟨k,hk,ek⟩ := h _ (I.max'_mem hne)
  have lo := I.min'_le j hj
  have hi := I.le_max' k hk
  omega

#print axioms genuine
#print axioms alphabet
#print axioms radix
#print axioms translate
end CanonicalCover
