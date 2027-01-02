import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlapCylinders
open Finset

/-- Any pair reading is quadratic in three disjoint switches. -/
theorem vanish (c x y z xy xz yz : ℝ) :
    c - (c+x) - (c+y) - (c+z) + (c+x+y+xy) + (c+x+z+xz) + (c+y+z+yz)
      - (c+x+y+z+xy+xz+yz) = 0 := by ring

/-- Second-order reconstruction of a quadratic averaged over a swap count. -/
theorem shell (a b c j : ℝ) :
    (1-j+j*(j-1)/2)*a + (j-j*(j-1))*(a+b) +
      j*(j-1)/2*(a+2*b+c) = a+j*b+j*(j-1)/2*c := by ring

/-- Non-uniform excess over the positive uniform reserve on any pattern.
    One agreeing partner suffices whenever the exceptional mask is present. -/
theorem patch {ι : Type*} [DecidableEq ι] (D : ι) (s : Finset ι) (w : ι → ℝ)
    (hn : ∀ i ∈ s, i ≠ D → 0 ≤ w i)
    (hp : D ∈ s → ∃ A ∈ s, A ≠ D ∧ 0 ≤ w A + w D) : 0 ≤ ∑ i ∈ s, w i := by
  by_cases hd : D ∈ s
  · obtain ⟨a, ha, hne, hsum⟩ := hp hd
    have ha' : a ∈ s.erase D := mem_erase.mpr ⟨hne, ha⟩
    have h : 0 ≤ ∑ i ∈ (s.erase D).erase a, w i := by
      refine sum_nonneg fun i hi => ?_
      exact hn i (mem_of_mem_erase (mem_of_mem_erase hi))
        (mem_erase.mp (mem_of_mem_erase hi)).1
    rw [← add_sum_erase s _ hd, ← add_sum_erase (s.erase D) _ ha']
    linarith
  · exact sum_nonneg fun i hi => hn i hi (by intro e; exact hd (e ▸ hi))

#print axioms vanish
#print axioms shell
#print axioms patch
end OverlapCylinders
