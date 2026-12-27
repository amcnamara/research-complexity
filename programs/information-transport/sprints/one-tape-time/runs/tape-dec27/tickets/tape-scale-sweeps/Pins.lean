import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

/-!
A shift is chosen once per length, before sampling any donor.
Each input bit pinned for replay has just one owner in a packet partition.
-/

namespace SweepPins

open Finset

/-- I indexes query types, C possible donor column descriptions, B positive
words, E allowed sparse offsets, and R the projected words. -/
theorem common_offset {I C B E R : Type*} [Fintype I] [Fintype C] [Fintype B] [Fintype E]
    (shifted : I → C → E → R) (project : I → B → R)
    (hinj : ∀ i c, Function.Injective (shifted i c))
    (h : Fintype.card I * (Fintype.card C * Fintype.card B) < Fintype.card E) :
    ∃ e, ∀ i c b, shifted i c e ≠ project i b := by
  classical
  by_contra! hx
  choose i c b he using hx
  have hi : Function.Injective (fun e => (i e, c e, b e)) := by
    intro e f heq
    obtain ⟨hi, hc, hb⟩ := Prod.mk.inj heq |>.imp_right Prod.mk.inj
    apply hinj (i f) (c f)
    have hh := he e
    rw [hi, hc, hb] at hh
    exact hh.trans (he f).symm
  have hcard := Fintype.card_le_of_injective _ hi
  simp only [Fintype.card_prod] at hcard
  exact (not_le_of_gt h) hcard

theorem pin_cost {P X : Type*} [Fintype P] [DecidableEq P]
    (pins : Finset X) (owner : X → P) :
    ∑ p : P, #{x ∈ pins | owner x = p} = #pins := by
  rw [sum_card_fiberwise_eq_card_filter]
  simp

/-- No relation between the packets' donors is needed. The agreement concerns
the pinned coordinates consumed by each packet, even across multiple visits. -/
theorem pinned_replay {P X A : Type*} (pins : Finset X) (owner : X → P)
    (reference hybrid : X → A) (donor : P → X → A)
    (hcopy : ∀ x, hybrid x = donor (owner x) x)
    (hpin : ∀ p x, x ∈ pins → owner x = p → donor p x = reference x) :
    ∀ x ∈ pins, hybrid x = reference x := by
  intro x hx
  exact (hcopy x).trans (hpin _ x hx rfl)

#print axioms common_offset
#print axioms pin_cost
#print axioms pinned_replay

end SweepPins
