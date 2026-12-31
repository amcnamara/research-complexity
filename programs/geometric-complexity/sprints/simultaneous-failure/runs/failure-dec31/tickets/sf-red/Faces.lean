import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.Data.Finset.Card

namespace FailureRed

/-- Each touched coordinate and each column omitted from a basis
    costs at most one plane, including when the two sets overlap. -/
theorem planes {ι κ : Type*} [DecidableEq κ]
    (plane : ι → κ) (allPlanes : Finset κ) (touched omitted : Finset ι)
    (loss : 2 * (touched.card + omitted.card) ≤ allPlanes.card) :
    allPlanes.card ≤
      2 * (allPlanes \ (touched.image plane ∪ omitted.image plane)).card := by
  have h₁ := Finset.card_image_le (s := touched) (f := plane)
  have h₂ := Finset.card_image_le (s := omitted) (f := plane)
  have h₃ := Finset.card_union_le (touched.image plane) (omitted.image plane)
  have h₄ := Finset.le_card_sdiff (t := allPlanes)
    (s := touched.image plane ∪ omitted.image plane)
  omega

/-- It is the independence of the entire retained collection of
    coordinate images that protects the product. -/
theorem noCollapse {ι K V : Type*} [Fintype ι] [Field K] [AddCommGroup V] [Module K V]
    (col : ι → V) (ind : LinearIndependent K col) (a b : ι → K)
    (eq : ∑ i, a i • col i = ∑ i, b i • col i) : a = b :=
  funext ((Fintype.linearIndependent_iffₛ.mp ind) a b eq)

/-- Translate two face counts into a bound on the net number removed. -/
theorem noNetGain (m kept h s v e t a b : ℕ)
    (half : m ≤ 2 * kept) (size : 2 * s ≤ m * h)
    (left : 2 ^ (kept * h) ≤ (2 : ℕ) ^ a) (right : 2 ^ (kept * h) ≤ (2 : ℕ) ^ b)
    (book : a + b + t ≤ v + e) (minimum : v ≤ s) :
    s + t ≤ e := by
  have hh := Nat.mul_le_mul_right h half
  rw [mul_assoc] at hh
  have hl : kept * h ≤ a := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp left
  have hr : kept * h ≤ b := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp right
  omega

#print axioms planes
#print axioms noCollapse
#print axioms noNetGain

end FailureRed
