import Mathlib.Data.Finset.Card

/- Port identities include the receiving gate and the slot. The sets of
   vertices and of ports can be unrelated types. Edges with equal endpoints
   are still different ports. -/
namespace Feedback
open Finset
variable {V P : Type} [DecidableEq V]

/-- In a set of physical ports, distinct requested endpoints give
    distinct ports. No injection of paths into the gate list is assumed. -/
theorem cover (vertices : Finset V) (ports : Finset P) (endpoint : P → V)
    (hit : ∀ v ∈ vertices, ∃ e ∈ ports, endpoint e = v) :
    vertices.card ≤ ports.card := by
  apply le_trans _ (card_image_le (f := endpoint))
  exact card_le_card (fun v hv => mem_image.mpr (hit v hv))

variable [DecidableEq P]

/-- Marked gates M. A consists of marked gates with external ancestry
    and no permitted escape. C consists of controlling first gates.
    Reserve an outgoing port for every other marked gate. Charge A and C
    by incoming ports from external ancestors. -/
theorem escape (ports side : Finset P) (src dst : P → V)
    (F M A C external : Finset V)
    (fm : Disjoint F M) (fe : Disjoint F external)
    (am : A ⊆ M) (ac : Disjoint A C)
    (reserve : ∀ v ∈ M \ A, ∃ e ∈ ports, src e = v ∧
      (v ∈ external → dst e ∉ A ∧ e ∉ side))
    (enter : ∀ v ∈ A ∪ C, ∃ e ∈ ports, dst e = v ∧
      src e ∈ external ∧ (v ∈ A ∨ e ∈ side)) :
    (ports.filter (fun e => src e ∈ F)).card + M.card + C.card ≤ ports.card := by
  let avail := ports.filter (fun e => src e ∉ F)
  let paid := avail.filter (fun e => src e ∈ external ∧ (dst e ∈ A ∨ e ∈ side))
  have first : (M \ A).card ≤ (avail \ paid).card := by
    apply cover _ _ src
    intro v hv
    obtain ⟨e, he, h, opt⟩ := reserve v hv
    have notF : v ∉ F := fun bad => disjoint_left.mp fm bad (mem_sdiff.mp hv).1
    refine ⟨e, mem_sdiff.mpr ⟨mem_filter.mpr ⟨he, h.symm ▸ notF⟩, ?_⟩, h⟩
    intro hp
    obtain ⟨ext, ha | hs⟩ := (mem_filter.mp hp).2
    · exact (opt (h ▸ ext)).1 ha
    · exact (opt (h ▸ ext)).2 hs
  have second : (A ∪ C).card ≤ paid.card := by
    apply cover _ _ dst
    intro v hv
    obtain ⟨e, he, h, ext, hor⟩ := enter v hv
    have notF : src e ∉ F := fun bad => disjoint_left.mp fe bad ext
    refine ⟨e, mem_filter.mpr ⟨mem_filter.mpr ⟨he, notF⟩, ext, ?_⟩, h⟩
    rw [h]
    exact hor
  rw [card_union_of_disjoint ac] at second
  have parts := filter_card_add_filter_neg_card_eq_card (s := ports) (fun e => src e ∈ F)
  have cut := card_sdiff_add_card_eq_card (show paid ⊆ avail from filter_subset _ _)
  have split := card_sdiff_add_card_eq_card am
  change (ports.filter (fun e => src e ∈ F)).card + avail.card = ports.card at parts
  omega

/-- Each touched gate has one port in the budget and each marked gate
    has one more. The excess above the feedback and marked counts goes
    directly into the cost of the removed binary gates. -/
theorem price (ports feedbackUses marks controlling repeated fixed touched : ℕ)
    (balance : ports = touched + marks)
    (raw : fixed + repeated ≤ feedbackUses)
    (portBound : feedbackUses + marks + controlling ≤ ports) :
    fixed + repeated + controlling ≤ touched := by omega

#print axioms escape
#print axioms price
end Feedback
