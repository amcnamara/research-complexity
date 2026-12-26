import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Local identities for the succinct-polynomial to PCR comparison,
    following Braulov, Filmus and Smal, Lemma 3.1. -/
namespace LiteralPivot
variable {R : Type*} [CommRing R] (a b c x y : R)

theorem free : a + y*b + x*c =
    -a*(x + y - 1) + y*(b+a) + x*(c+a) := by ring

theorem absent : a + y*b + x*c =
    b*(x + y - 1) + (a+b) + x*(c-b) := by ring

theorem present : a + y*b + x*c =
    c*(x + y - 1) + (a+c) + y*(b-c) := by ring

theorem cost {i j k : ℕ} (h : i ≤ j) (h' : i ≤ k) :
    i + (i+j)^2 + (i+k)^2 ≤ (i+j+k)^2 := by
  have h1 : i * i ≤ j * k := Nat.mul_le_mul h h'
  have h2 : i ≤ i * i := by
    cases i with
    | zero => simp
    | succ t => nlinarith
  nlinarith

#print axioms free
#print axioms absent
#print axioms present
#print axioms cost
end LiteralPivot
