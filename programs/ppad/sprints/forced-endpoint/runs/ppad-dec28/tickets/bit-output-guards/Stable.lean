import Mathlib.Data.Finset.Card

namespace StableRoot

/-- The exact suffix is a common one-bit function of the sole carrier.
    Requiring stability across its local flip equates the two answers. -/
theorem sole (suffix : Bool → Bool) (a b : Bool)
    (stable : suffix a = suffix (!a)) : suffix a = suffix b := by
  cases a <;> cases b <;> simp_all

open Finset
variable {V P : Type} [DecidableEq V] [DecidableEq P]

/-- Each marked plain gate has a reserved port. Marked guards either
    reserve an exit or take a constant input. On top of this baseline,
    singles entering guards require one constant port. A controlled
    plain single requires the opposite input and an extra port. -/
theorem count (ports : Finset P) (src : P → V) (inputs : Finset V)
    (base direct opposite extra : Finset P)
    (marked guards controls repeated touched : ℕ)
    (within : base ∪ direct ∪ opposite ∪ extra ⊆ ports)
    (other : ∀ e ∈ base ∪ direct ∪ opposite ∪ extra, src e ∉ inputs)
    (d₁ : Disjoint base direct)
    (d₂ : Disjoint (base ∪ direct) opposite)
    (d₃ : Disjoint (base ∪ direct ∪ opposite) extra)
    (b : marked ≤ base.card) (g : guards ≤ direct.card)
    (c : controls ≤ opposite.card) (x : controls ≤ extra.card)
    (raw : inputs.card + repeated ≤ (ports.filter (fun e => src e ∈ inputs)).card)
    (balance : ports.card = touched + marked) :
    inputs.card + repeated + guards + 2 * controls ≤ touched := by
  have bounded : (base ∪ direct ∪ opposite ∪ extra).card ≤
      (ports.filter (fun e => src e ∉ inputs)).card :=
    card_le_card (fun _ h => mem_filter.mpr ⟨within h, other _ h⟩)
  rw [card_union_of_disjoint d₃, card_union_of_disjoint d₂, card_union_of_disjoint d₁]
    at bounded
  have parts := filter_card_add_filter_neg_card_eq_card
    (s := ports) (fun e => src e ∈ inputs)
  omega

/-- Take a matched pair of identity and complemented low names.
    Both matchings use their own inverses. -/
theorem pair_price (f repeated direct a b x y : ℕ)
    (complement : repeated + direct + a + b = f)
    (ha : f + repeated + direct + 2*a ≤ x)
    (hb : f + repeated + direct + 2*b ≤ y) :
    2*f ≤ max x y := by omega

#print axioms sole
#print axioms count
#print axioms pair_price
end StableRoot
