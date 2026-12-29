import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Finset.Powerset

/- Sign +1 indicates equality to the one received bit in a column.
   Toggle two disagreeing rows, without selecting a reference word. -/
namespace Reciprocal
open Finset
variable {ι κ : Type} [DecidableEq ι]

def turn (i : ι) (s : Finset ι) := if i ∈ s then s.erase i else insert i s

theorem twice (i : ι) (s : Finset ι) : turn i (turn i s) = s := by
  by_cases h : i ∈ s <;> simp [turn, h]

theorem inside {U s : Finset ι} (sub : s ⊆ U) {i : ι} (h : i ∈ U) :
    turn i s ⊆ U := by
  unfold turn
  split
  · exact (erase_subset _ _).trans sub
  · exact insert_subset h sub

theorem turn_prod (s : Finset ι) (i : ι) (f : ι → ℤ) (e : f i * f i = 1) :
    (∏ a ∈ turn i s, f a) = f i * ∏ a ∈ s, f a := by
  by_cases h : i ∈ s
  · rw [turn, if_pos h, ← mul_prod_erase s f h, ← mul_assoc, e, one_mul]
  · rw [turn, if_neg h, prod_insert h]

def masks (U : Finset ι) := U.powerset.filter (fun s => (∏ _i ∈ s, (-1 : ℤ)) = -1)

theorem stays {U : Finset ι} {a b : ι} (ha : a ∈ U) (hb : b ∈ U) :
    ∀ s ∈ masks U, turn a (turn b s) ∈ masks U := by
  intro s h
  simp only [masks, mem_filter, mem_powerset] at h ⊢
  refine ⟨inside (inside h.1 hb) ha, ?_⟩
  rw [turn_prod _ a _ (by decide), turn_prod _ b _ (by decide), h.2]
  decide

/-- A mixed column contributes zero over odd masks, for either reply. -/
theorem mixed (U : Finset ι) (f : ι → ℤ) {a b : ι}
    (ha : a ∈ U) (hb : b ∈ U) (pa : f a = 1) (nb : f b = -1) :
    (∑ s ∈ masks U, ∏ i ∈ s, f i) = 0 := by
  have h : (∑ s ∈ masks U, ∏ i ∈ s, f i) =
      ∑ s ∈ masks U, -(∏ i ∈ s, f i) := by
    refine sum_nbij' (fun s => turn a (turn b s)) (fun s => turn b (turn a s))
      (stays ha hb) (stays hb ha) ?_ ?_ ?_
    · intro s _
      simp only [twice]
    · intro s _
      simp only [twice]
    · intro s _
      rw [turn_prod _ a f (by simp [pa]), turn_prod _ b f (by simp [nb])]
      simp [pa, nb]
  rw [sum_neg_distrib] at h
  omega

/-- Every column has a row realizing the reply. The row can vary arbitrarily.
    The number of rows can be even. One nonempty odd mask obtains a total
    sign score at least the number of unanimous columns. -/
theorem oneMask (U : Finset ι) (ne : U.Nonempty) (J : Finset κ) (f : κ → ι → ℤ)
    (choice : ∀ j ∈ J, ∃ i ∈ U, f j i = 1)
    (signs : ∀ j ∈ J, ∀ i ∈ U, f j i = 1 ∨ f j i = -1) :
    ∃ s ∈ masks U, s.Nonempty ∧
      (∑ j ∈ J, if ∀ i ∈ U, f j i = 1 then (1 : ℤ) else 0) ≤
      ∑ j ∈ J, ∏ i ∈ s, f j i := by
  have col (j : κ) (hj : j ∈ J) :
      (∑ s ∈ masks U, ∏ i ∈ s, f j i) =
      ∑ _s ∈ masks U, if ∀ i ∈ U, f j i = 1 then (1 : ℤ) else 0 := by
    by_cases all : ∀ i ∈ U, f j i = 1
    · refine sum_congr rfl fun s hs => ?_
      have sub := mem_powerset.mp (mem_filter.mp hs).1
      rw [if_pos all]
      exact prod_eq_one fun i hi => all i (sub hi)
    · obtain ⟨a, ha, pa⟩ := choice j hj
      rw [if_neg all, sum_const_zero]
      push_neg at all
      obtain ⟨b, hb, bad⟩ := all
      exact mixed U (f j) ha hb pa ((signs j hj b hb).resolve_left bad)
  have live : (masks U).Nonempty := by
    obtain ⟨a, ha⟩ := ne
    exact ⟨{a}, by simp [masks, ha]⟩
  by_contra none
  have bad : (∑ s ∈ masks U, ∑ j ∈ J, ∏ i ∈ s, f j i) <
      ∑ _s ∈ masks U, ∑ j ∈ J, if ∀ i ∈ U, f j i = 1 then (1 : ℤ) else 0 := by
    refine sum_lt_sum_of_nonempty live fun s hs => lt_of_not_ge fun h => ?_
    apply none
    refine ⟨s, hs, ?_, h⟩
    apply nonempty_iff_ne_empty.mpr
    intro e
    have := (mem_filter.mp hs).2
    simp [e] at this
  apply (ne_of_lt bad)
  rw [sum_comm, sum_comm (s := masks U)]
  exact sum_congr rfl col

#print axioms mixed
#print axioms oneMask
end Reciprocal
