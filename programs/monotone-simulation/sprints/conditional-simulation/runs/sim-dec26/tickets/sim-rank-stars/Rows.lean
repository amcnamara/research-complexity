import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Prod

/-! Deterministic parts of the star replacement argument. -/
namespace RankStars
open Finset

variable {V I L : Type} [DecidableEq V] [LinearOrder L]

def losses (f : Finset V → L) (old now : Finset V) : Finset V :=
  now.filter fun e => f (now.erase e) < f old

/-- A local decrease is strictly earlier than any fresh neighbor
in a zero-based order of deletion values at the larger row. -/
theorem beforeFresh (f : Finset V → L) (hf : Monotone f)
    (old now : Finset V) (sub : old ⊆ now)
    (idx : V → ℕ) (inj : Set.InjOn idx ↑now)
    (sorted : ∀ x ∈ now, ∀ y ∈ now,
      f (now.erase x) < f (now.erase y) → idx x < idx y)
    (z : V) (hz : z ∈ now) (new : z ∉ old) :
    (losses f old now).card ≤ idx z := by
  have h : old ⊆ now.erase z := by
    intro e he
    exact mem_erase.mpr ⟨fun eq => new (eq ▸ he), sub he⟩
  have into : ∀ e ∈ losses f old now, idx e ∈ range (idx z) := by
    intro e he
    obtain ⟨hem, hlt⟩ := mem_filter.mp he
    exact mem_range.mpr (sorted e hem z hz (lt_of_lt_of_le hlt (hf h)))
  have small : Set.InjOn idx ↑(losses f old now) :=
    inj.mono (show (↑(losses f old now) : Set V) ⊆ ↑now from
      fun _ hx => (mem_filter.mp hx).1)
  simpa using card_le_card_of_injOn idx into small

/-- Every certificate has a common acceptable edge in an arbitrary offered
set. Both endpoints must keep their own values for every selected test. -/
theorem selectPair (core offered : Finset V) (sub : offered ⊆ core)
    (chosen : Finset I) (score : I → V → Finset V → L)
    (old now : V → Finset V) (q : ℕ)
    (rows : ∀ a ∈ core, ∀ e ∈ core, a ≠ e → e ∈ now a)
    (budget : ∀ i ∈ chosen,
      (∑ a ∈ core, (losses (score i a) (old a) (now a)).card) ≤ q)
    (room : 2 * (chosen.card * q) < offered.card * offered.card - offered.card) :
    ∃ a ∈ offered, ∃ e ∈ offered, a ≠ e ∧ ∀ i ∈ chosen,
      score i a (old a) ≤ score i a ((now a).erase e) ∧
      score i e (old e) ≤ score i e ((now e).erase a) := by
  let bad := fun i => core.biUnion fun a =>
    (losses (score i a) (old a) (now a)).image (Prod.mk a)
  have each : ∀ i ∈ chosen, (bad i).card ≤ q := by
    intro i hi
    apply card_biUnion_le.trans
    exact (sum_le_sum (fun _ _ => card_image_le)).trans (budget i hi)
  let hits := chosen.biUnion bad
  have bound : hits.card ≤ chosen.card * q :=
    card_biUnion_le_card_mul chosen bad q each
  have enough : (hits ∪ hits.image Prod.swap).card < offered.offDiag.card := by
    rw [offDiag_card]
    have aux : (hits.image Prod.swap).card ≤ hits.card := card_image_le
    have sum := card_union_le hits (hits.image Prod.swap)
    omega
  obtain ⟨⟨a, e⟩, pair, safe⟩ :=
    exists_mem_not_mem_of_card_lt_card enough
  obtain ⟨ha, he, hne⟩ := mem_offDiag.mp pair
  obtain ⟨fst, snd⟩ := not_or.mp (mt mem_union.mpr safe)
  have one (x : V) (hx : x ∈ core) (y : V) (hy : y ∈ core) (ne : x ≠ y)
      (ok : (x, y) ∉ hits) (i : I) (hi : i ∈ chosen) :
      score i x (old x) ≤ score i x ((now x).erase y) := by
    apply le_of_not_gt
    intro lt
    exact ok (mem_biUnion.mpr ⟨i, hi, mem_biUnion.mpr ⟨x, hx,
      mem_image.mpr ⟨y, mem_filter.mpr ⟨rows x hx y hy ne, lt⟩, rfl⟩⟩⟩)
  refine ⟨a, ha, e, he, hne, fun i hi =>
    ⟨one a (sub ha) e (sub he) hne fst i hi,
     one e (sub he) a (sub ha) (Ne.symm hne) ?_ i hi⟩⟩
  exact fun h => snd (mem_image.mpr ⟨(e, a), h, rfl⟩)

#print axioms beforeFresh
#print axioms selectPair
end RankStars
