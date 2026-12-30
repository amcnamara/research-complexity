import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BinaryPacking

/-- Pointwise bound for the two error vectors and the low rank part. -/
theorem split (u v e f : ℝ) :
    (u+e-(v+f))^2 ≤ 2*(u-v)^2 + 4*e^2 + 4*f^2 := by
  nlinarith [sq_nonneg (u-v-(e-f)), sq_nonneg (e+f)]

/-- Equality on a sampled coordinate transfers the squared error. -/
theorem transfer (u v e f w : ℝ) (hw : 0 ≤ w) (he : u+e=v+f) :
    w*(u-v)^2 ≤ 2*(w*e^2)+2*(w*f^2) := by
  have h : u-v = f-e := by linarith
  rw [h]
  nlinarith [mul_nonneg hw (sq_nonneg (e+f))]

/-- If two observed words agree on S, the recovered squared distance
    obeys the numerical bound used in the packing argument. -/
theorem collision {ι : Type*} (T S : Finset ι)
    (u v e f w : ι → ℝ) (b : ℝ)
    (hw : ∀ i ∈ S, 0 ≤ w i)
    (he : ∀ i ∈ S, u i + e i = v i + f i)
    (spectral : (∑ i ∈ T, (u i-v i)^2) ≤ 4 * ∑ i ∈ S, w i*(u i-v i)^2)
    (ha : (∑ i ∈ T, e i ^ 2) ≤ 8*b)
    (hb : (∑ i ∈ T, f i ^ 2) ≤ 8*b)
    (hc : (∑ i ∈ S, w i * e i ^ 2) ≤ 16*b)
    (hd : (∑ i ∈ S, w i * f i ^ 2) ≤ 16*b) :
    (∑ i ∈ T, (u i + e i - (v i + f i))^2) ≤ 576*b := by
  have h₁ := Finset.sum_le_sum (s := S)
    (fun i hi => transfer (u i) (v i) (e i) (f i) (w i) (hw i hi) (he i hi))
  have h₂ := Finset.sum_le_sum (s := T)
    (fun i _ => split (u i) (v i) (e i) (f i))
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum] at h₁ h₂
  linarith

/-- Agreement on the selected coordinates would violate separation. -/
theorem pattern_count {α ι : Type*} [Fintype α] (S : Finset ι)
    (pattern : α → ι → Prop) (dist : α → α → ℝ) (N : ℝ) (hN : 0 < N)
    (sep : ∀ u v, u ≠ v → N/64 ≤ dist u v)
    (same : ∀ u v, (∀ i ∈ S, pattern u i ↔ pattern v i) →
      dist u v ≤ 576*(N/65536)) : Fintype.card α ≤ 2^S.card := by
  classical
  let bits : α → Set (↥S) := fun u => {i | pattern u i.val}
  have hi : Function.Injective bits := by
    intro u v h
    by_contra huv
    have ha : ∀ i ∈ S, pattern u i ↔ pattern v i := by
      intro i hmem
      change (⟨i, hmem⟩ : ↥S) ∈ bits u ↔ (⟨i, hmem⟩ : ↥S) ∈ bits v
      rw [h]
    linarith [sep u v huv, same u v ha]
  simpa using Fintype.card_le_of_injective bits hi

#print axioms split
#print axioms transfer
#print axioms collision
#print axioms pattern_count
end BinaryPacking
