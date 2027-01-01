import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SwitchReuse

/-- A simultaneous maximum always splits into the separate maxima
    if a positive amount of the smaller price is present. -/
theorem product_face {A B C a b c t : ℝ} (ht : 0 < t)
    (ha : a ≤ A) (hb : b ≤ B) (hc : c ≤ C) :
    a + b + t * c = A + B + t * C ↔ a = A ∧ b = B ∧ c = C := by
  constructor
  · intro h
    have htc := mul_le_mul_of_nonneg_left hc ht.le
    refine ⟨by linarith, by linarith, ?_⟩
    by_contra hne
    have hl := mul_lt_mul_of_pos_left (lt_of_le_of_ne hc hne) ht
    linarith
  · rintro ⟨rfl,rfl,rfl⟩
    rfl

/-- With a fixed choice of components of each column, concatenate
    the two nonnegative dictionaries and a constant row. -/
theorem dictionary {I X Q P R : Type} {m b : ℕ}
    (p : Q → P) (r : Q → R) (u v : I → ℝ)
    (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, 0 ≤ v i)
    (outer : I → P → ℝ) (inner : I → X → R → ℝ)
    (a : I → Fin m → ℝ) (f : Fin m → P → ℝ)
    (c : I → Fin b → ℝ) (g : Fin b → X → R → ℝ)
    (ha : ∀ i k, 0 ≤ a i k) (hf : ∀ k y, 0 ≤ f k y)
    (hc : ∀ i k, 0 ≤ c i k) (hg : ∀ k x z, 0 ≤ g k x z)
    (ho : ∀ i y, outer i y = ∑ k, a i k * f k y)
    (hi : ∀ i x z, inner i x z = ∑ k, c i k * g k x z) :
    ∃ (d : I → Fin m ⊕ Fin b ⊕ Unit → ℝ) (h : Fin m ⊕ Fin b ⊕ Unit → X → Q → ℝ),
      (∀ i k, 0 ≤ d i k) ∧ (∀ k x q, 0 ≤ h k x q) ∧
      ∀ i x q, outer i (p q) + u i * inner i x (r q) + v i =
        ∑ k, d i k * h k x q := by
  let d : I → Fin m ⊕ Fin b ⊕ Unit → ℝ :=
    fun i => Sum.elim (a i) (Sum.elim (fun k => u i * c i k) (fun _ => v i))
  let h : Fin m ⊕ Fin b ⊕ Unit → X → Q → ℝ :=
    Sum.elim (fun k _ q => f k (p q))
      (Sum.elim (fun k x q => g k x (r q)) (fun _ _ _ => 1))
  refine ⟨d, h, ?_, ?_, ?_⟩
  · rintro i (k | k | k)
    · exact ha i k
    · exact mul_nonneg (hu i) (hc i k)
    · exact hv i
  · rintro (k | k | k) x q
    · exact hf k (p q)
    · exact hg k x (r q)
    · exact zero_le_one
  · intro i x q
    simp [Fintype.sum_sum_type, d, h, ho, hi, Finset.mul_sum, mul_assoc, add_assoc]

#print axioms product_face
#print axioms dictionary
end SwitchReuse
