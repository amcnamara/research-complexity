import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Coordinate and conditional identities for conditional.md and parity.md. -/
namespace ContactCondition

theorem strictCell {I : Type*} (s : Finset I) (a : I → ℝ) (i : I)
    (h : ∀ j ∈ s, a j ≤ 0) (hi : i ∈ s) (ha : a i < 0) :
    ∑ j ∈ s, a j < 0 :=
  Finset.sum_neg' h ⟨i,hi,ha⟩

theorem sameZero {a b δ : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hd : 0 < δ) (h : δ * a ≤ b) (hr : b ≤ 0) :
    a = 0 ∧ b = 0 := by
  have ht : δ*a ≤ 0 := h.trans hr
  exact ⟨le_antisymm (le_of_not_gt fun h1 => (not_lt_of_ge ht)
    (mul_pos hd h1)) ha,le_antisymm hr hb⟩

/-- The signed coefficients need only have positive total and
    nonnegative aggregate for the affine slack in question. -/
theorem actual {I : Type*} (s : Finset I) (a x : I → ℝ) (b : ℝ)
    (ht : 0 < ∑ i ∈ s, a i)
    (hs : 0 ≤ ∑ i ∈ s, a i * (b - x i)) :
    (∑ i ∈ s, a i * x i) / (∑ i ∈ s, a i) ≤ b := by
  rw [div_le_iff₀ ht, mul_comm b]
  simp only [mul_sub,Finset.sum_sub_distrib, ← Finset.sum_mul] at hs
  exact sub_nonneg.mp hs

theorem fixedSupport {I : Type*} (s : Finset I) (u v : I → ℝ)
    (hu : ∀ i ∈ s, 0 ≤ u i)
    (hv : ∀ i ∈ s, 0 < u i → 0 ≤ v i) :
    0 ≤ ∑ i ∈ s, u i * v i := by
  refine Finset.sum_nonneg fun i hi => ?_
  rcases (hu i hi).eq_or_lt with he|hp
  · rw [← he, zero_mul]
  · exact mul_nonneg hp.le (hv i hi hp)

theorem fold {x y n : ℝ} (h : y = x ∨ y = n-x) :
    n*(y-x) = y^2-x^2 := by
  rcases h with h | h <;> rw [h] <;> ring

theorem signal {a x y bit : ℝ}
    (h : (bit = 0 ∧ y = x) ∨ (bit = 1 ∧ y = a-x)) :
    a-2*y = (1-2*bit)*(a-2*x) := by
  rcases h with ⟨hb,hy⟩ | ⟨hb,hy⟩ <;> rw [hb,hy] <;> ring

/-- A chosen signed pair of inequalities in (3). -/
theorem signedTerm {e P Q : ℝ} (h : Q*e = P) (a x y r : ℝ) :
    2*(r-Q*(y-e*x-(1-e)*a/2)) = 2*r + (Q*(a-2*y) - P*(a-2*x)) := by
  rw [← h]
  ring

theorem sumWitness (gap change slack final sign : ℝ) :
    (gap-2*change)+(2*change + sign*final - slack) - sign*final = gap-slack := by
  ring

theorem vanishing {I : Type*} (s : Finset I) (a f χ : I → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i)
    (hv : ∀ i ∈ s, χ i*f i = a i)
    (hc : (∑ i ∈ s, χ i*f i) = 0) :
    ∀ i ∈ s, a i = 0 := by
  rw [Finset.sum_congr rfl hv] at hc
  exact (Finset.sum_eq_zero_iff_of_nonneg ha).mp hc

#print axioms strictCell
#print axioms sameZero
#print axioms actual
#print axioms fixedSupport
#print axioms fold
#print axioms signal
#print axioms signedTerm
#print axioms sumWitness
#print axioms vanishing
end ContactCondition
