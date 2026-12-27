import Mathlib.Data.Finset.Card

/-! The level-and-address variant. c is the first color bit and U the
address on the bank. A proof is split into data and bank supports. -/
namespace SupportAddress

variable {D Y R : Type}

def goal (P : Finset Y → Prop) (B f : Finset D → Prop) (k : ℕ)
    (c : Finset Y → Prop) (U : Finset Y → Finset D)
    (x : Finset D) (y : Finset Y) : Prop :=
  P y ∧ (f x ∨ (B x ∧ (k < y.card ∨ (y.card = k ∧ c y ∧ U y ⊆ x))))

variable {P : Finset Y → Prop} {B f : Finset D → Prop}
    {k : ℕ} {c : Finset Y → Prop} {U : Finset Y → Finset D}
    {T : Finset D} {y : Finset Y}

/-- A true subinput of a splice with at most k bank labels forces
the full bank and the first bit. If the address is T it forces all data. -/
theorem needed (off : ∀ x ⊆ T, ¬f x) (weight : y.card ≤ k)
    {x : Finset D} {u : Finset Y} (data : x ⊆ T) (bank : u ⊆ y)
    (hit : goal P B f k c U x u) :
    y.card = k ∧ c y ∧ u = y ∧ (U y = T → x = T) := by
  have small := Finset.card_le_card bank
  obtain ⟨_, h | ⟨_, over | ⟨sz,bit,inc⟩⟩⟩ := hit
  · exact (off x data h).elim
  · exact (Nat.not_lt_of_ge (small.trans weight) over).elim
  · have eq := Finset.eq_of_subset_of_card_le bank (weight.trans sz.ge)
    subst u
    refine ⟨sz, bit, rfl, ?_⟩
    intro addr
    rw [addr] at inc
    exact Finset.Subset.antisymm data inc

/-- Exact realization gives a proof on the identical support.
This conclusion still holds if tags are allowed. -/
theorem compulsory (off : ∀ x ⊆ T, ¬f x)
    (b : B T) (p : P y) (weight : y.card = k) (bit : c y) (addr : U y = T)
    (X : R → Finset D) (Y' : R → Finset Y) (L : R → Prop)
    (exactness : ∀ x u, (∃ r, L r ∧ X r ⊆ x ∧ Y' r ⊆ u) ↔ goal P B f k c U x u) :
    ∃ r, L r ∧ X r = T ∧ Y' r = y := by
  have truth : goal P B f k c U T y :=
    ⟨p, Or.inr ⟨b, Or.inr ⟨weight,bit,addr.le⟩⟩⟩
  obtain ⟨r,h,sub,inc⟩ := (exactness _ _).mpr truth
  have own := (exactness (X r) (Y' r)).mp
    ⟨r,h,Finset.Subset.refl _,Finset.Subset.refl _⟩
  obtain ⟨_,_,eq,sat⟩ := needed off weight.le sub inc own
  exact ⟨r,h,sat addr,eq⟩

/-- Old support reconstructs a surviving proof's entire bank when pinned. -/
theorem pin (S : R → Finset D) (V : R → Finset Y) (L live : R → Prop)
    (allBank : ∀ r, live r → V r = y)
    (same : ∀ r s, S r = S s → V r = V s → L r → L s)
    (r s : R) (hr : live r) (hs : live s) (eq : S r = S s) :
    L r → L s :=
  same r s eq ((allBank r hr).trans (allBank s hs).symm)

/-- The finite area charge (11) suffices even if some proofs use tags. -/
theorem conflicts (t r h : ℕ) (pos : 3 ≤ t) (cap : r ≤ 2^t)
    (area : 2^(447*t-2) ≤ r*(2^256)^t + 2^t*h) :
    2^(446*t-3) ≤ h := by
  have first : r*(2^256)^t ≤ 2^(447*t-3) := by
    refine (Nat.mul_le_mul_right _ cap).trans ?_
    rw [←Nat.pow_mul, ←Nat.pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  apply Nat.le_of_not_lt
  intro small
  have second : 2^t*h < 2^(447*t-3) := by
    refine (Nat.mul_lt_mul_of_pos_left small (Nat.pow_pos (by decide) : 0 < 2^t)).trans_le ?_
    rw [←Nat.pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have twice : (2:ℕ)^(447*t-2) = 2^(447*t-3) + 2^(447*t-3) := by
    conv => lhs; arg 2; rw [show 447*t-2 = (447*t-3)+1 by omega]
    rw [Nat.pow_succ, Nat.mul_two]
  omega

#print axioms needed
#print axioms compulsory
#print axioms pin
#print axioms conflicts
end SupportAddress
