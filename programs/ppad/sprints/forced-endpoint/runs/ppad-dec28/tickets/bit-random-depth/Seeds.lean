import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace RandomClock
open Finset

/-- Any set containing a strict mass of more than twice the permitted
    error has a correct weighted majority at any fixed input. -/
theorem majority {I : Type} (s bad : Finset I) (w : I → ℝ) (eps : ℝ)
    (pos : ∀ i, 0 ≤ w i)
    (error : ∑ i ∈ bad, w i ≤ eps)
    (mass : 2*eps < ∑ i ∈ s, w i) :
    ∃ v ⊆ s, (∀ i ∈ v, i ∉ bad) ∧ (∑ i ∈ s, w i) < 2*∑ i ∈ v, w i := by
  classical
  have h : ∑ i ∈ s ∩ bad, w i ≤ eps :=
    le_trans (sum_le_sum_of_subset_of_nonneg inter_subset_right
      (by intro i hi _; exact pos i)) error
  have part := sum_sdiff (show s ∩ bad ⊆ s from inter_subset_left) (f := w)
  have diff : s \ (s ∩ bad) = s \ bad := by ext; simp
  rw [diff] at part
  refine ⟨s \ bad,sdiff_subset,fun i hi => (mem_sdiff.mp hi).2,?_⟩
  linarith

theorem heavy {I : Type} [DecidableEq I] (o s : Finset I) (w : I → ℝ) (eps : ℝ)
    (sub : s ⊆ o) (norm : ∑ i ∈ o, w i = 1)
    (top : ∀ i ∈ s, ∀ j ∈ o \ s, w j ≤ w i)
    (size : 2*eps*o.card < s.card) :
    2*eps < ∑ i ∈ s, w i := by
  have h : (∑ _i ∈ s, ∑ j ∈ o \ s, w j) ≤ ∑ i ∈ s, ∑ _j ∈ o \ s, w i :=
    sum_le_sum (fun i hi => sum_le_sum (fun j hj => top i hi j hj))
  rw [sum_const,nsmul_eq_mul] at h
  simp_rw [sum_const,nsmul_eq_mul,← mul_sum] at h
  have decomp := sum_sdiff sub (f := w)
  have card : ((o \ s).card : ℝ)+(s.card : ℝ) = (o.card : ℝ) := by
    exact_mod_cast card_sdiff_add_card_eq_card sub
  apply lt_of_mul_lt_mul_right _ (show (0:ℝ) ≤ (o.card : ℝ) by positivity)
  have step := congrArg (fun x => (s.card : ℝ)*x) decomp
  have more := congrArg (fun x => x*(∑ i ∈ s, w i)) card
  rw [norm] at step
  dsimp only at step more
  nlinarith

/-- Union bound on the finite set of entire lists of trial tapes.
    An event can index both an input and a subset of seed positions. -/
theorem goodList {A I : Type} [DecidableEq A]
    (lists : Finset A) (events : Finset I) (bad : I → Finset A) (K : Nat)
    (small : ∀ i ∈ events, (bad i).card ≤ K)
    (room : events.card*K < lists.card) :
    ∃ a ∈ lists, ∀ i ∈ events, a ∉ bad i := by
  have h : (events.biUnion bad).card < lists.card := calc
    _ ≤ ∑ i ∈ events, (bad i).card := card_biUnion_le
    _ ≤ ∑ _i ∈ events, K := sum_le_sum small
    _ = events.card*K := by simp
    _ < _ := room
  obtain ⟨a,ha,miss⟩ := Finset.not_subset.mp (show ¬ lists ⊆ events.biUnion bad from
    fun sub => (Nat.not_le_of_lt h) (card_le_card sub))
  exact ⟨a,ha,fun i hi e => miss (mem_biUnion.mpr ⟨i,hi,e⟩)⟩

#print axioms majority
#print axioms heavy
#print axioms goodList
end RandomClock
