import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MinorityErase

def pass (x c : ℝ) : ℝ := min (max x 0) c - min (max (-x) 0) c

/-- The two minima also work when a mixture makes the cap negative. -/
theorem collapse (x c : ℝ) (hc : c ≤ 0) : pass x c = 0 := by
  unfold pass
  rw [min_eq_right (hc.trans (le_max_right x 0)),
      min_eq_right (hc.trans (le_max_right (-x) 0)), sub_self]

/-- At the parent, each coordinate changes by at most the guard allowance. -/
theorem safe (x c h e : ℝ) (size : |x| ≤ h) (nn : 0 ≤ e) (cap : h-e ≤ c) :
    |pass x c - x| ≤ e := by
  obtain ⟨xl, xu⟩ := abs_le.mp size
  rcases le_total c 0 with hc | hc
  · rw [collapse x c hc, zero_sub, abs_neg]
    exact size.trans (by linarith)
  unfold pass
  rcases le_total 0 x with hx | hx
  · rw [max_eq_left hx, max_eq_right (by linarith : -x ≤ 0), min_eq_left hc, sub_zero]
    rcases le_total x c with hz | hz
    · rw [min_eq_left hz, sub_self, abs_zero]; exact nn
    · rw [min_eq_right hz, abs_of_nonpos (by linarith)]; linarith
  · rw [max_eq_right hx, max_eq_left (by linarith : 0 ≤ -x), min_eq_left hc]
    rcases le_total (-x) c with hz | hz
    · rw [min_eq_left hz, zero_sub, neg_neg, sub_self, abs_zero]; exact nn
    · rw [min_eq_right hz, abs_of_nonneg (by linarith)]; linarith

/-- Exactly one strict negative choice per selected interval.
The other capped contributions equal zero even though the cap is shared. -/
theorem hits {J : Type*} (S : Finset J) (J₀ : Finset J) (hits : J → ℝ)
    (h : ℝ) (hn : 0 ≤ h) (sum : ∑ i ∈ S, hits i = J₀.card) :
    (∑ i ∈ S, (h - (1 - hits i)*max h 0)) = J₀.card * h := by
  rw [max_eq_left hn, ← sum, Finset.sum_mul]
  exact Finset.sum_congr rfl fun i _ => by ring

/-- The erase threshold has slack for any mixture of at least two probes. -/
theorem erased (x h a e : ℝ) (hn : 0 ≤ h) (many : 2 ≤ a)
    (err : |e| ≤ h/2) : pass x (3*h-2*(a*h)-e) = 0 := by
  apply collapse
  nlinarith [(abs_le.mp err).1]

/-- On the full list including the base, some eliminated slot has
every given list member missing. Its complement has signed mass zero.
Thus the positive part of any individual weight is bounded by
the total negative mass in the full list. -/
theorem mass {J : Type*} [DecidableEq J] (S : Finset J) (w : J → ℝ)
    (total : ∑ j ∈ S, w j = 1)
    (miss : ∀ j ∈ S, ∃ T ⊆ S, j ∉ T ∧ ∑ k ∈ T, w k = 1) :
    1 ≤ S.card * ∑ j ∈ S, max (-w j) 0 := by
  have point : ∀ j ∈ S, w j ≤ ∑ k ∈ S, max (-w k) 0 := by
    intro j hj
    obtain ⟨T, sub, missing, wt⟩ := miss j hj
    have smaller : T ⊆ S.erase j := by
      intro k hk
      exact Finset.mem_erase.mpr ⟨by rintro rfl; exact missing hk, sub hk⟩
    have cut := Finset.sum_sdiff smaller (f := w)
    have part := Finset.sum_erase_add _ w hj
    calc
      w j = ∑ k ∈ S.erase j \ T, -w k := by rw [Finset.sum_neg_distrib]; linarith
      _ ≤ ∑ k ∈ S.erase j \ T, max (-w k) 0 :=
        Finset.sum_le_sum fun _ _ => le_max_left _ _
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg
        (Finset.sdiff_subset.trans (Finset.erase_subset j S)) fun _ _ _ => le_max_right _ _
  have h := Finset.sum_le_sum point
  rwa [total, Finset.sum_const, nsmul_eq_mul] at h

theorem signedErase (x h n v e : ℝ) (hn : 0 ≤ h) (f : 1 ≤ n*v)
    (e0 : 0 ≤ e) : pass x ((n+1)*h - n*((1+2*v)*h) - e) = 0 := by
  apply collapse
  linarith [mul_le_mul_of_nonneg_right f hn]

#print axioms collapse
#print axioms safe
#print axioms hits
#print axioms erased
#print axioms mass
#print axioms signedErase
end MinorityErase
