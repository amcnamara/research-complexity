import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.Finset.Union

namespace OldRepairs
open Finset
variable {D P R I : Type} [DecidableEq D] [DecidableEq R] [DecidableEq I]

-- The base word is arbitrary. Complementing the source literal has
-- no effect on which positions are toggled.
def toggle (source : P → Option D) (word : P → Bool) (d : D) (p : P) :=
  if source p = some d then !(word p) else word p

theorem different {source : P → Option D} {word : P → Bool} {a b : D}
    (present : ∃ p, source p = some a)
    (agree : toggle source word a = toggle source word b) : a = b := by
  obtain ⟨p,hp⟩ := present
  by_contra h
  have atp := congrFun agree p
  cases hw : word p <;> simp [toggle, hp, h, hw] at atp

-- At any touched field, each forbidden word eliminates at most one
-- source digit that occurs in the field.
theorem forbidden [DecidableEq (P → Bool)] {source : P → Option D}
    (word : P → Bool) (bad : Finset (P → Bool)) (digits : Finset D)
    (hit : ∀ a ∈ digits, ∃ p, source p = some a) :
    (digits.filter (fun d => toggle source word d ∈ bad)).card ≤ bad.card := by
  refine card_le_card_of_injOn (toggle source word) ?_ ?_
  · intro a ha
    exact (mem_filter.mp ha).2
  · intro a ha b _ eq
    exact different (hit a (mem_filter.mp ha).1) eq

-- Each repair clears one dirty field. New hits are possible only
-- when spending a previously unspent difficult field.
def weight (bad dirty : Finset I) (Dmax : ℕ) :=
  dirty.card + bad.card*Dmax

theorem drop (bad dirty new : Finset I) (f : I) (Dmax : ℕ)
    (dirtyF : f ∈ dirty) (cost : new.card ≤ Dmax)
    (cheap : f ∉ bad → new = ∅) :
    weight (bad.erase f) (dirty.erase f ∪ new) Dmax <
      weight bad dirty Dmax := by
  unfold weight
  have leave := card_erase_add_one dirtyF
  have joined := card_union_le (dirty.erase f) new
  by_cases h : f ∈ bad
  · have budget := congrArg (fun n => n*Dmax) (card_erase_add_one h)
    simp only [Nat.succ_mul] at budget
    omega
  · rw [erase_eq_of_not_mem h, cheap h,union_empty]
    omega

-- A separate invariant, such as legality of all names and exclusion
-- of earlier hits, can be carried by the state type.
theorem terminate {S : Type} (dirty bad : S → Finset I) (spent : S → ℕ)
    (d cap : ℕ) (ok : S → Prop)
    (step : ∀ x, ok x → spent x < cap → ∀ i ∈ dirty x,
      ∃ y new, ok y ∧ spent y ≤ spent x + 1 ∧
        dirty y ⊆ (dirty x).erase i ∪ new ∧ bad y ⊆ (bad x).erase i ∧
        new.card ≤ d ∧ (i ∉ bad x → new = ∅)) :
    ∀ x, ok x → spent x + weight (bad x) (dirty x) d ≤ cap →
      ∃ z, ok z ∧ dirty z = ∅ ∧ spent z ≤ cap := by
  suffices ∀ n x, ok x → weight (bad x) (dirty x) d ≤ n → spent x + n ≤ cap →
      ∃ z, ok z ∧ dirty z = ∅ ∧ spent z ≤ cap from
    fun x a b => this _ x a le_rfl b
  intro n
  induction n with
  | zero =>
    intro x a h k
    have : (dirty x).card = 0 := by unfold weight at h; omega
    exact ⟨x,a,card_eq_zero.mp this,by omega⟩
  | succ n ih =>
    intro x a h k
    by_cases ne : (dirty x).Nonempty
    · obtain ⟨i,hi⟩ := ne
      obtain ⟨y,new,hy,sp,rest,budget,cost,cheap⟩ := step x a (by omega) i hi
      have less := drop (bad x) (dirty x) new i d hi cost cheap
      have keep := Nat.add_le_add (card_le_card rest)
        (Nat.mul_le_mul_right d (card_le_card budget))
      refine ih y hy ?_ (by omega)
      unfold weight at *
      omega
    · exact ⟨x,a,not_nonempty_iff_eq_empty.mp ne,by omega⟩

#print axioms different
#print axioms forbidden
#print axioms drop
#print axioms terminate
end OldRepairs
