import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The centered error of all affine samples. The vectors given to the
lemma already repeat a projected bucket over its equal-size fiber.
-/
namespace PerimeterSampling
open Finset
noncomputable section

variable {K : Type} [Field K] [Fintype K]

def readAt (s : K × K) (x : K) := s.1 * x + s.2

omit [Fintype K] in
theorem distinctPair {x y : K} (hne : x ≠ y) :
    Function.Injective (fun s : K × K => (readAt s x, readAt s y)) := by
  rintro ⟨a,b⟩ ⟨c,d⟩ eq
  change (a*x+b,a*y+b) = (c*x+d,c*y+d) at eq
  obtain ⟨hx,hy⟩ := Prod.mk.inj eq
  have z : (a-c)*(x-y) = 0 := by
    calc
      _ = (a*x+b-(c*x+d)) - (a*y+b-(c*y+d)) := by ring
      _ = 0 := by rw [hx,hy,sub_self,sub_self,sub_self]
  have ac := sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_right (sub_ne_zero.mpr hne))
  subst c
  exact Prod.ext rfl (add_left_cancel hx)

theorem cross (w : K → K → ℝ) (cent : ∀ x, ∑ y, w x y = 0)
    {x y : K} (hne : x ≠ y) :
    ∑ s : K × K, w x (readAt s x) * w y (readAt s y) = 0 := by
  let f (s : K × K) := (readAt s x, readAt s y)
  let e := Equiv.ofBijective f (Finite.injective_iff_bijective.mp (distinctPair hne))
  calc
    _ = ∑ s : K × K, w x s.1 * w y s.2 :=
      Equiv.sum_comp e (fun s => w x s.1 * w y s.2)
    _ = 0 := by simp [Fintype.sum_prod_type, ← mul_sum, cent]

theorem variance (w : K → K → ℝ) (cent : ∀ x, ∑ y, w x y = 0)
    {u : ℝ} (small : ∀ x y, |w x y| ≤ u) :
    ∑ s : K × K, (∑ x, w x (readAt s x))^2 ≤ (Fintype.card K : ℝ)^3*u^2 := by
  classical
  simp only [sq, sum_mul, mul_sum]
  rw [sum_comm]
  calc
    _ = ∑ x, ∑ s : K × K, w x (readAt s x) * w x (readAt s x) := by
      apply sum_congr rfl
      intro x _
      rw [sum_comm, sum_eq_single x]
      · intro y _ h
        exact cross w cent h
      · simp
    _ ≤ ∑ _x : K, ∑ _s : K × K, u^2 := by
      apply sum_le_sum
      intro x _
      apply sum_le_sum
      intro s _
      rw [← sq, ← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) (small _ _) _
    _ = _ := by simp [Fintype.card_prod]; ring

/-- This is for unnormalised sums and all field intercepts. -/
theorem allSamples (w : K → K → ℝ) (cent : ∀ x, ∑ y, w x y = 0)
    {u : ℝ} (small : ∀ x y, |w x y| ≤ u) :
    (∑ s : K × K, |∑ x, w x (readAt s x)|)^2 ≤ (Fintype.card K : ℝ)^5*u^2 := by
  have c := sum_mul_sq_le_sq_mul_sq (univ : Finset (K × K))
    (fun _ => (1 : ℝ)) (fun s => |∑ x, w x (readAt s x)|)
  simp only [one_mul, one_pow, sq_abs] at c
  refine c.trans ?_
  apply le_trans (mul_le_mul_of_nonneg_left (variance w cent small)
    (sum_nonneg fun _ _ => zero_le_one))
  exact le_of_eq (by simp [Fintype.card_prod]; ring)

#print axioms distinctPair
#print axioms cross
#print axioms variance
#print axioms allSamples
end
end PerimeterSampling
