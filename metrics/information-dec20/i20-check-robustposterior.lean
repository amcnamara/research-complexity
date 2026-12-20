import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AnchorReview

/-- From a common action load dominating all binary price tests, obtain
the exact mass lost by enforcing every capacity simultaneously. -/
theorem clip_load {ι : Type*} (s : Finset ι) (load : ι → ℝ) (cap t h : ℝ)
    (prices : ∀ w : ι → ℝ, (∀ j, 0 ≤ w j) → (∀ j, w j ≤ 1) →
      ∑ j ∈ s, w j * (load j - cap) ≤ t - h) :
    ∑ j ∈ s, (load j - min (load j) cap) ≤ t - h := by
  let w : ι → ℝ := fun j => if cap ≤ load j then 1 else 0
  have hw0 : ∀ j, 0 ≤ w j := by intro j; unfold w; split <;> simp
  have hw1 : ∀ j, w j ≤ 1 := by intro j; unfold w; split <;> simp
  refine le_trans (le_of_eq (Finset.sum_congr rfl ?_)) (prices w hw0 hw1)
  intro j _
  unfold w
  split
  · rename_i hh
    simp [min_eq_right hh]
  · rename_i hh
    simp [min_eq_left (le_of_not_ge hh)]

/-- Loss of one anchor charged after rescaling both signs together. -/
theorem rescale (v cap d : ℝ) (hc : 0 ≤ cap) (hv : cap < v) :
    let k := cap / v
    0 ≤ k ∧ k ≤ 1 ∧ 2*v*(1-k) + 2*v*k*d ≤ 2*(v-cap) + 2*cap*d := by
  have hp : 0 < v := lt_of_le_of_lt hc hv
  refine ⟨div_nonneg hc hp.le, (div_le_one hp).mpr hv.le, ?_⟩
  dsimp
  apply le_of_eq
  field_simp
  ring

/-- A single comparator works for all suffix tests and all realized prices. -/
theorem selection (m reused d avg t h loss dropped score best : ℝ)
    (m0 : 0 ≤ m) (h0 : 0 ≤ h)
    (sample : avg ≤ d+t) (removed : dropped ≤ t-h)
    (fixed : loss ≤ d+h+2*dropped+2*avg)
    (online : m+reused-2*avg ≤ loss+10*t)
    (detect : -score ≤ 2*m+3*d+3*reused+10*t)
    (validate : score-2*t ≤ best) :
    m+reused ≤ 5*d+16*t ∧ -best+t ≤ 18*d+61*t := by
  constructor <;> linarith

#print axioms clip_load
#print axioms rescale
#print axioms selection
end AnchorReview
