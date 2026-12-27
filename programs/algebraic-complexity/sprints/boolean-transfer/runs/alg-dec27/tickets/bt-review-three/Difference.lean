import Mathlib.Data.Finset.Interval
import Mathlib.Algebra.CharP.Two
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Powerset

/-!
For fixed ordinary tuples vary each vertex between its tuple and a dummy.
An index t represents any one term in the resulting finite expansion,
including its coefficient. At a 0/1 parameter vector only support matters.
-/

namespace GridReview
open Finset
open scoped Classical

variable {V Λ K T : Type} [Fintype V] [DecidableEq V] [Field K] [CharP K 2]

private theorem maskSum (s : Finset V) (c : K) :
    (∑ u : Finset V, if s ⊆ u then c else 0) = if s = univ then c else 0 := by
  have eq : (univ.filter fun u : Finset V => s ⊆ u) = (Icc s univ : Finset (Finset V)) := by
    ext u
    simp [Finset.le_eq_subset]
  rw [← sum_filter, eq, sum_const, card_Icc_finset (subset_univ s),
      nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat, CharTwo.two_eq_zero]
  by_cases hs : s = univ
  · simp [hs]
  have smaller := card_lt_card (ssubset_univ_iff.mpr hs)
  rw [if_neg hs, zero_pow (Nat.sub_pos_of_lt smaller).ne', zero_mul]

def agrees (edge : V → V → Prop) (label : V → V → Λ) : Prop :=
  ∀ v w, edge v w → label v w = label w v

def fill (ordinary : V → V → Λ) (dummy : V → Λ) (u : Finset V) (v w : V) : Λ :=
  if v ∈ u then ordinary v w else dummy v

/-- A proper coloring by reserved labels and an incident edge per vertex
suffice. The hypothesis on the expansion holds only on the padded inputs. -/
theorem recoverEntry [Fintype T] (edge : V → V → Prop)
    (ordinary : V → V → Λ) (dummy : V → Λ)
    (incident : ∀ v, ∃ w, edge v w)
    (colors : ∀ v w, edge v w → dummy v ≠ dummy w)
    (reserved : ∀ v w, edge v w → dummy v ≠ ordinary w v)
    (supp : T → Finset V) (coeff : T → K)
    (correct : ∀ u : Finset V,
      (∑ t, if supp t ⊆ u then coeff t else 0) =
      if agrees edge (fill ordinary dummy u) then 1 else 0) :
    (∑ t, if supp t = univ then coeff t else 0) =
    if agrees edge ordinary then 1 else 0 := by
  have only : ∀ u, agrees edge (fill ordinary dummy u) ↔ u = univ ∧ agrees edge ordinary := by
    intro u
    by_cases hu : u = univ
    · simp [hu, agrees, fill]
    obtain ⟨v, hv⟩ := not_forall.mp (mt eq_univ_of_forall hu)
    obtain ⟨w, hw⟩ := incident v
    have bad : ¬ agrees edge (fill ordinary dummy u) := by
      intro h
      have same := h v w hw
      by_cases inside : w ∈ u
      · exact reserved v w hw (by simpa [fill, hv, inside] using same)
      · exact colors v w hw (by simpa [fill, hv, inside] using same)
    simp [hu, bad]
  simp_rw [← maskSum]
  rw [sum_comm]
  simp_rw [correct, only, ite_and]
  simp

#print axioms recoverEntry
end GridReview
