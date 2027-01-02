import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedSlice
open Finset

/-- On positive atoms, a saturated pair or singleton total forces containment.
    Use a for a containing event and b for its intersection with another event. -/
theorem saturated {I : Type*} [Fintype I] (w a b : I → ℝ)
    (hw : ∀ i, 0 < w i) (hle : ∀ i, b i ≤ a i)
    (heq : ∑ i, w i * a i = ∑ i, w i * b i) (i : I) : a i = b i := by
  have hz : ∑ j, w j * (a j - b j) = 0 := by
    simp only [mul_sub, sum_sub_distrib, heq, sub_self]
  have hn : ∀ j ∈ (univ : Finset I), 0 ≤ w j * (a j - b j) :=
    fun j _ => mul_nonneg (hw j).le (sub_nonneg.mpr (hle j))
  have h := (sum_eq_zero_iff_of_nonneg hn).mp hz i (mem_univ i)
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (hw i).ne')

/-- A cut using c pads, after collecting the three kinds of pairs. -/
noncomputable def loss (c m h e : ℝ) :=
  m - (h + c*m) + (e + c*h + c*(c-1)*m/2)

theorem allCuts (c : ℕ) (m h e : ℝ) (hm : 0 ≤ m) (hh : 0 ≤ h)
    (he : 0 ≤ e) (hzero : 0 ≤ m - h + e) : 0 ≤ loss c m h e := by
  cases c with
  | zero => simpa [loss] using hzero
  | succ c =>
    cases c with
    | zero => unfold loss; norm_num; linarith
    | succ c =>
      have eq : loss (↑(c + 1 + 1 : ℕ)) m h e =
          e + (↑c + 1)*h + (↑c + 1)*↑c*m/2 := by
        unfold loss
        push_cast
        ring
      rw [eq]
      positivity

/-- Two distinguished pads read all four word modes. -/
theorem fourModes (s t m h e : ℝ) (hs : s = 0 ∨ s = 1)
    (ht : t = 0 ∨ t = 1) :
    loss (s+1-t) m h e = t*(1-s)*m + (s-t)*h + e := by
  rcases hs with rfl | rfl <;> rcases ht with rfl | rfl <;> unfold loss <;> ring

#print axioms saturated
#print axioms allCuts
#print axioms fourModes
end FixedSlice
