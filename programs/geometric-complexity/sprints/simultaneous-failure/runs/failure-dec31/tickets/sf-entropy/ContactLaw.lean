import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Local obstructions to inferring support from simultaneous contact laws. -/

namespace ContactLaw

variable {I K E : Type} [Fintype K] [Fintype E]

/-- Two positive readings of one product force the crossed entry to be positive. -/
theorem cross (u v : I → ℝ) (a b : I) (hu : 0 ≤ u a) (hv : 0 ≤ v b)
    (h₁ : 0 < u a * v a) (h₂ : 0 < u b * v b) :
    0 < u a * v b := by
  have hu' : 0 < u a := hu.lt_of_ne (fun eq => by rw [← eq, zero_mul] at h₁; exact lt_irrefl _ h₁)
  have hv' : 0 < v b := hv.lt_of_ne (fun eq => by rw [← eq, mul_zero] at h₂; exact lt_irrefl _ h₂)
  exact mul_pos hu' hv'

/-- At most one diagonal observation can pay any given label. -/
theorem one [Fintype I] (p : I → ℝ) (hp : ∀ i, 0 ≤ p i) (hi : ∀ i, p i ≤ 1)
    (unique : ∀ i j, 0 < p i → 0 < p j → i = j) : ∑ i, p i ≤ 1 := by
  by_cases ex : ∃ i, 0 < p i
  · obtain ⟨i, h⟩ := ex
    rw [Finset.sum_eq_single i]
    · exact hi i
    · intro j _ hj
      exact le_antisymm (le_of_not_gt fun pos => hj (unique j i pos h)) (hp j)
    · simp
  · have hz : ∀ i, p i = 0 := fun i =>
      le_antisymm (le_of_not_gt fun pos => ex ⟨i, pos⟩) (hp i)
    simp [hz]

/-- Marking a color isolates its unique incident row in a contact column.
    Values at other colors do not enter. -/
theorem isolate [DecidableEq K] (color : I → K) (incident : I → Prop)
    (rep : K → I) (h : I → ℝ) (atColor : ∀ i, incident i → rep (color i) = i)
    (i : I) (hit : incident i) :
    (∑ k, (if color i = k then (1:ℝ) else 0) * h (rep k)) = h i := by
  simp [ite_mul, atColor i hit]

/-- The order interval for the unobserved mass survives all mixtures.
    b already includes the dilation, m is the marked part and h the target. -/
theorem residual (w b m h : E → ℝ) (s : ℝ) (hw : ∀ e, 0 ≤ w e)
    (lo : ∀ e, h e - m e ≤ s * b e) (hi : ∀ e, m e - h e ≤ s * b e) :
    let r := ∑ e, w e * (s * b e + h e - m e)
    0 ≤ r ∧ r ≤ 2 * s * ∑ e, w e * b e := by
  dsimp only
  constructor
  · exact Finset.sum_nonneg fun e _ =>
      mul_nonneg (hw e) (by linarith only [hi e])
  · rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro e _
    rw [mul_left_comm (2 * s)]
    apply mul_le_mul_of_nonneg_left _ (hw e)
    linarith only [lo e]

/-- A simultaneous cap on individual label probabilities limits the target
    share under any joint input law, even one chosen after the full list. -/
theorem target (p h : E → ℝ) (z : E → K → ℝ) (s u : ℝ)
    (hp : ∀ e, 0 ≤ p e) (prob : ∑ e, p e = 1)
    (cell : ∀ e, (1+s) * h e ≤ (∑ k, z e k) + s)
    (cap : ∀ k, ∑ e, p e * z e k ≤ u) :
    (1+s) * ∑ e, p e * h e ≤ (Fintype.card K : ℝ) * u + s := by
  have avg : (1+s) * ∑ e, p e * h e ≤ ∑ e, p e * ((∑ k, z e k) + s) := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro e _
    rw [mul_left_comm (1+s)]
    exact mul_le_mul_of_nonneg_left (cell e) (hp e)
  apply avg.trans
  simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, prob, one_mul]
  apply add_le_add_right
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  have bound := Finset.sum_le_sum (s := Finset.univ) (fun k _ => cap k)
  simpa using bound

end ContactLaw

#print axioms ContactLaw.cross
#print axioms ContactLaw.one
#print axioms ContactLaw.isolate
#print axioms ContactLaw.residual
#print axioms ContactLaw.target
