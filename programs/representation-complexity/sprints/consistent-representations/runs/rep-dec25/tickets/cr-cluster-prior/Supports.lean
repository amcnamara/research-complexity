import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-! Pointwise real inclusion weights for a fixed string and vertex set.
    Multiplication of evaluated functions becomes union of supports. -/
namespace SupportPowers

open Finset
variable {α : Type*} [DecidableEq α]

def total (f : Finset α → ℝ) (S : Finset α) : ℝ :=
  ∑ U ∈ S.powerset, f U

def combine (f g : Finset α → ℝ) (S : Finset α) : ℝ :=
  ∑ U ∈ S.powerset, ∑ V ∈ S.powerset, if U ∪ V = S then f U * g V else 0

theorem enlarge (f g : Finset α → ℝ) {S T : Finset α} (h : S ⊆ T) :
    combine f g S =
      ∑ U ∈ T.powerset, ∑ V ∈ T.powerset, if U ∪ V = S then f U * g V else 0 := by
  unfold combine
  have inc := powerset_mono.mpr h
  calc
    _ = ∑ U ∈ S.powerset, ∑ V ∈ T.powerset, if U ∪ V = S then f U * g V else 0 := by
      refine sum_congr rfl fun U _ => sum_subset inc ?_
      intro V _ hn
      refine if_neg fun hv => hn (mem_powerset.mpr ?_)
      rw [← hv]
      exact subset_union_right
    _ = _ := by
      refine sum_subset inc fun U _ hn => sum_eq_zero fun V _ => ?_
      refine if_neg fun hu => hn (mem_powerset.mpr ?_)
      rw [← hu]
      exact subset_union_left

theorem total_combine (f g : Finset α → ℝ) (T : Finset α) :
    total (combine f g) T = total f T * total g T := by
  unfold total
  rw [sum_mul_sum]
  calc
    _ = ∑ S ∈ T.powerset, ∑ U ∈ T.powerset, ∑ V ∈ T.powerset,
        if U ∪ V = S then f U * g V else 0 :=
      sum_congr rfl fun S hS => enlarge f g (mem_powerset.mp hS)
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl fun U hU => ?_
      rw [sum_comm]
      refine sum_congr rfl fun V hV => ?_
      have h : U ∪ V ∈ T.powerset :=
        mem_powerset.mpr (union_subset (mem_powerset.mp hU) (mem_powerset.mp hV))
      rw [sum_ite_eq, if_pos h]

/-- A constant total on all restrictions forces every nonempty coefficient to vanish. -/
theorem cancel (f : Finset α → ℝ) (T : Finset α) (hne : T ≠ ∅)
    (h : ∀ S ⊆ T, total f S = 1) : f T = 0 := by
  induction T using Finset.strongInductionOn with
  | _ T ih =>
    have hzero : f ∅ = 1 := by simpa [total] using h ∅ (empty_subset T)
    have hm := mem_powerset_self T
    have he : (∅ : Finset α) ∈ T.powerset.erase T :=
      mem_erase.mpr ⟨Ne.symm hne, empty_mem_powerset T⟩
    have rest : ∑ S ∈ T.powerset.erase T, f S = 1 := by
      rw [sum_eq_single_of_mem ∅ he, hzero]
      intro S hs ns
      obtain ⟨st, hs⟩ := mem_erase.mp hs
      have sub := mem_powerset.mp hs
      exact ih S (Finset.ssubset_iff_subset_ne.mpr ⟨sub, st⟩) ns
        (fun U hu => h U (hu.trans sub))
    have eq := h T (Subset.refl T)
    unfold total at eq
    rwa [← add_sum_erase _ _ hm, rest, add_eq_right] at eq

theorem products (z a b : Finset α → ℝ) (T : Finset α) (hne : T ≠ ∅)
    (hz : ∀ S ⊆ T, total z S * (total b S)^2 = 1)
    (ha : ∀ S ⊆ T, total a S * total b S = 1) :
    combine z (combine b b) T = 0 ∧ combine a b T = 0 := by
  constructor
  · apply cancel _ T hne
    intro S hs
    rw [total_combine, total_combine, ← sq]
    exact hz S hs
  · apply cancel _ T hne
    intro S hs
    rw [total_combine]
    exact ha S hs

#print axioms total_combine
#print axioms cancel
#print axioms products

end SupportPowers
