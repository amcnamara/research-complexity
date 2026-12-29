import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
A separate orientation for one endpoint. A crossing occupies one output
per accepted name. Zero has the input from the root. Internal steps are
independently checked against the two raw proposals.
-/
namespace PairedAgreement
open Finset

variable {Y : Type} [DecidableEq Y]

structure Fibre (Y : Type) where
  zero : Y
  cross : Finset Y
  f : Y → Y
  g : Y → Y
  enabled : Finset Y

namespace Fibre

variable (u : Fibre Y)

def dom : Finset Y :=
  u.enabled.filter fun y =>
    y ∉ u.cross ∧ u.f y ≠ u.zero ∧ u.g (u.f y) = y

def inc : Finset Y := insert u.zero (u.dom.image u.f)
def out : Finset Y := u.cross ∪ u.dom

def defect : ℕ := (u.out \ u.inc).card
def ends (i o : Finset Y) : Finset Y := (i \ o) ∪ (o \ i)

theorem swap (i o : Finset Y) : ends i o = ends o i := union_comm _ _

theorem kept (y : Y) (hy : y ∈ u.dom) :
    y ∉ u.cross ∧ u.f y ≠ u.zero ∧ u.g (u.f y) = y :=
  (mem_filter.mp hy).2

theorem incoming_card : u.inc.card = u.dom.card + 1 := by
  have hi : Set.InjOn u.f ↑u.dom := by
    intro y hy z hz h
    exact (u.kept y hy).2.2.symm.trans
      ((congrArg u.g h).trans (u.kept z hz).2.2)
  have h0 : u.zero ∉ u.dom.image u.f := by
    intro h
    obtain ⟨y, hy, eq⟩ := mem_image.mp h
    exact (u.kept y hy).2.1 eq
  rw [inc, card_insert_of_not_mem h0, card_image_iff.mpr hi]

theorem outgoing_card : u.out.card = u.cross.card + u.dom.card := by
  apply card_union_of_disjoint
  exact disjoint_left.mpr (fun {y} hc hd => (u.kept y hd).1 hc)

/-- Completing the unused labels by loops misses exactly the effective defects. -/
theorem missed [Fintype Y] :
    univ \ (u.inc ∪ (univ \ (u.inc ∪ u.out))) = u.out \ u.inc := by
  ext y
  simp only [mem_sdiff, mem_univ, mem_union]
  by_cases hi : y ∈ u.inc <;> by_cases ho : y ∈ u.out <;> simp [hi, ho]

theorem count :
    (ends u.inc u.out).card + u.cross.card = 1 + 2 * u.defect := by
  have h : Disjoint (u.inc \ u.out) (u.out \ u.inc) :=
    disjoint_left.mpr fun {_} hi ho => (mem_sdiff.mp hi).2 (mem_sdiff.mp ho).1
  have a := card_sdiff_add_card u.inc u.out
  have b := card_sdiff_add_card u.out u.inc
  rw [union_comm] at b
  rw [ends, card_union_of_disjoint h, defect]
  have hin := u.incoming_card
  have hout := u.outgoing_card
  omega

theorem survives (h : u.cross.card ≤ 1) :
    (ends u.inc u.out).Nonempty ↔ u.cross.card = 0 ∨ 0 < u.defect := by
  rw [← card_pos]
  have := u.count
  omega

theorem total {V : Type} (e : Finset V) (c : V → Fibre Y) (pairs : ℕ)
    (hd : (∑ v ∈ e, (c v).cross.card) = 2 * pairs) :
    (∑ v ∈ e, (ends (c v).inc (c v).out).card) + 2 * pairs =
      e.card + 2 * ∑ v ∈ e, (c v).defect := by
  have h := sum_congr (rfl : e = e) fun v _ => (c v).count
  rw [sum_add_distrib, sum_add_distrib, hd, ← mul_sum] at h
  simpa using h

#print axioms incoming_card
#print axioms outgoing_card
#print axioms swap
#print axioms missed
#print axioms count
#print axioms survives
#print axioms total

end Fibre
end PairedAgreement
