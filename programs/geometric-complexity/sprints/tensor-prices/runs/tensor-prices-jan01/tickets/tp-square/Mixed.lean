import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MixedRows
variable {K I : Type} [Field K]

/-- If a first vector has both selector parts, both parts of every other
vector are determined by a single scalar. -/
theorem split {a b c d : I → K} {i j : I} (ha : a i ≠ 0) (hb : b j ≠ 0)
    (h : ∀ l k, a l * d k + c l * b k = 0) :
    ∃ t : K, (∀ l, c l = t * a l) ∧ (∀ k, d k = -t * b k) := by
  refine ⟨c i / a i, ?_, ?_⟩
  · intro l
    field_simp
    apply mul_left_cancel₀ hb
    linear_combination a i * h l j - a l * h i j
  · intro k
    field_simp
    linear_combination h i k

/-- Polarizing the homogeneous gate relation with arbitrary choice of
reference index kills both residuals whenever the two references are independent. -/
theorem gate (u v p q : I → K)
    (ind : ∀ a b : K, (∀ i, a * v i + b * u i = 0) → a = 0 ∧ b = 0)
    (h : ∀ i j, p i * v j + q i * u j = 0) :
    ∀ i, p i = 0 ∧ q i = 0 := by
  exact fun i => ind _ _ (h i)

/-- The last ratio comparison kills a vector with one chosen coordinate zero. -/
theorem ratio (u v w : I → K) (i : I) (hu : u i = 0) (hv : v i ≠ 0) (hw : w i ≠ 0)
    (h : ∀ j, 2 * u i * v i * w j = (u i * v j + v i * u j) * w i) :
    ∀ j, u j = 0 := by
  intro j
  have e := h j
  simp only [hu, mul_zero, zero_mul, zero_add] at e
  exact (mul_eq_zero.mp ((mul_eq_zero.mp e.symm).resolve_right hw)).resolve_left hv

#print axioms split
#print axioms gate
#print axioms ratio
end MixedRows
