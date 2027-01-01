import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The hypotheses below are evaluations on explicit ties in the conflict
   face. The passage from a facet there to an ambient facet is separate. -/
namespace AnchorFacets

/-- Empty word, singleton and allowed pair tests without a selector.
    The pair of anchors is omitted from E. -/
theorem clear {V E : Type} (left right : E → V) (a : ℝ) (v : V → ℝ) (w : E → ℝ)
    (empty : a = 0) (single : ∀ i, a + v i = 0)
    (pair : ∀ e, a + v (left e) + v (right e) + w e = 0) :
    (∀ i, v i = 0) ∧ ∀ e, w e = 0 := by
  have h (i) : v i = 0 := by linarith [single i]
  exact ⟨h, fun e => by linarith [h (left e), h (right e), pair e]⟩

variable {I J V : Type} [Fintype V]

def value (w x : V → ℝ) := ∑ v, w v * x v

/-- Tight columns of a normalized facet linearly span their block.
    Only this implication is used from the local facet hypothesis. -/
def Spans (T : Set (V → ℝ)) : Prop :=
  ∀ w, (∀ x ∈ T, value w x = 0) → ∀ v, w v = 0

/-- After eliminating the coefficients in clear, three anchor ties
    force one common scale. Local facet ties then fix all mixed terms. -/
theorem rigid (T : I → J → Set (V → ℝ)) (c : I → J → V → ℝ)
    (span : ∀ i j, Spans (T i j)) (level : ∀ i j, ∀ x ∈ T i j, value (c i j) x = 1)
    (α : ℝ) (a d e : J → ℝ) (w : I → J → V → ℝ)
    (z : ∀ j, a j + d j = 0) (u : ∀ j, a j + e j = 0)
    (zu : ∀ j, α + a j + d j + e j = 0)
    (localTie : ∀ i j, ∀ x ∈ T i j, a j + value (w i j) x = 0) :
    (∀ j, a j = α ∧ d j = -α ∧ e j = -α) ∧
    ∀ i j v, w i j v = -α * c i j v := by
  have common (j) : a j = α := by linarith [z j, u j, zu j]
  refine ⟨fun j => ⟨common j, by linarith [common j, z j], by linarith [common j, u j]⟩, ?_⟩
  intro i j v
  let h := fun l => w i j l + α * c i j l
  have hv (x) (hx : x ∈ T i j) : value h x = 0 := by
    calc
      _ = value (w i j) x + α * value (c i j) x := by
        unfold value h
        simp_rw [add_mul, mul_assoc]
        rw [Finset.sum_add_distrib, Finset.mul_sum]
      _ = 0 := by rw [level i j x hx]; linarith [common j, localTie i j x hx]
  have hzero := span i j h hv v
  unfold h at hzero
  linarith

/-- At a shared optimizer the common columns and one nonnegative row
    factor per price give a factorization after undoing facet scaling. -/
theorem restrict {R S L : Type} [Fintype L]
    (cost support target qPrice : R → ℝ) (dotC : R → S → ℝ)
    (m : R → S → ℝ) (f : R → L → ℝ) (g : L → S → ℝ)
    (pos : ∀ r, 0 < cost r) (nf : ∀ r l, 0 ≤ f r l) (ng : ∀ l s, 0 ≤ g l s)
    (win : ∀ r, support r = target r + qPrice r)
    (cut : ∀ r s, target r - dotC r s = cost r * m r s)
    (slack : ∀ r s, support r - (dotC r s + qPrice r) = ∑ l, f r l * g l s) :
    ∃ F : R → L → ℝ, (∀ r l, 0 ≤ F r l) ∧ (∀ l s, 0 ≤ g l s) ∧
      ∀ r s, m r s = ∑ l, F r l * g l s := by
  refine ⟨fun r l => (cost r)⁻¹ * f r l,
    fun r l => mul_nonneg (inv_nonneg.mpr (pos r).le) (nf r l), ng, ?_⟩
  intro r s
  simp_rw [mul_assoc]
  rw [← Finset.mul_sum, ← slack, win, add_sub_add_right_eq_sub, cut,
      inv_mul_cancel_left₀ (ne_of_gt (pos r))]

#print axioms clear
#print axioms rigid
#print axioms restrict

end AnchorFacets
