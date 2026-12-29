import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Score rule for a collection of bins that can be omitted, plus rank b of all
   retained bins. Compare SharedWindow.tokens at the pinned WINDOW revision. -/
namespace ProtectedBin
open Finset

variable {I : Type}

def score (t w : ℕ) (child : ℕ → Bool) : ℕ :=
  (range (t+1)).sup fun j => if j ≤ w ∧ child (t-j) then j+1 else 0

/-- The token sum includes b unchanged. No omitted bin contains a modified list. -/
theorem combines (bins : Finset I) (w : I → ℕ) (child : I → ℕ → Bool)
    (b t g : ℕ) (arity : g < bins.card)
    (good : Prop) (lo : good → b + ∑ i ∈ bins, w i = t)
    (hi : ¬ good → b + ∑ i ∈ bins, w i ≤ t + g)
    (matched : ∀ i ∈ bins, w i ≤ t → (child i (t-w i) = true ↔ good)) :
    t + bins.card ≤ b + ∑ i ∈ bins, score t (w i) (child i) ↔ good := by
  constructor
  · intro enough
    by_contra bad
    have upper : ∑ i ∈ bins, score t (w i) (child i) ≤ ∑ i ∈ bins, w i := by
      refine sum_le_sum fun i hi' => Finset.sup_le fun j hj => ?_
      have h := mem_range.mp hj
      split
      · next h' =>
        by_cases eq : j = w i
        · subst j
          exact (bad ((matched i hi' (by omega)).mp h'.2)).elim
        · have := h'.1
          omega
      · exact Nat.zero_le _
    have := hi bad
    omega
  · intro ok
    have bot := lo ok
    have lower : ∑ i ∈ bins, (w i + 1) ≤ ∑ i ∈ bins, score t (w i) (child i) := by
      refine sum_le_sum fun i hi' => ?_
      have h : w i ≤ ∑ j ∈ bins, w j := single_le_sum (f := w) (fun _ _ => Nat.zero_le _) hi'
      have le : w i ≤ t := by omega
      have idx : w i ∈ range (t+1) := mem_range.mpr (by omega)
      have yes := (matched i hi' le).mpr ok
      unfold score
      apply le_trans _ (le_sup (f := fun j => if j ≤ w i ∧ child i (t-j) then j+1 else 0) idx)
      simp [yes]
    simp [sum_add_distrib] at lower
    omega

/-- For a subspace S in characteristic two, a usable column u in S can
    be removed from the target without changing membership. -/
theorem shift {V : Type} [AddCommGroup V] (two : ∀ v : V, v + v = 0)
    (S : AddSubgroup V) (u target : V) (live : u ∈ S) :
    target + u ∈ S ↔ target ∈ S := by
  constructor
  · intro h
    have h' := S.add_mem h live
    rwa [add_assoc, two, add_zero] at h'
  · exact fun h => S.add_mem h live

#print axioms combines
#print axioms shift
end ProtectedBin
