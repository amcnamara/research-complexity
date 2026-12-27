import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset

/-! Extracting a large minimal rejecting support inside a prescribed
address block and using it with simultaneous flags. Both counting and
sparse synthesis are separate premises, supplied in support.md. -/
namespace Reverse
open Finset
variable {A I : Type}

theorem minimal (easy : Finset A → Prop) (block : Finset A) (h : ℕ)
    (existsHard : ∃ H ⊆ block, ¬ easy H)
    (radius : ∀ H ⊆ block, H.card ≤ h → easy H) :
    ∃ H ⊆ block, h < H.card ∧ ¬ easy H ∧ ∀ Z ⊂ H, easy Z := by
  classical
  let B := block.powerset.filter fun T => ¬ easy T
  obtain ⟨X, hx, bad⟩ := existsHard
  have live : B.Nonempty := ⟨X, mem_filter.mpr ⟨mem_powerset.mpr hx, bad⟩⟩
  obtain ⟨H, mem, low⟩ := exists_min_image B Finset.card live
  obtain ⟨sub, hard⟩ := mem_filter.mp mem
  have inside := mem_powerset.mp sub
  refine ⟨H, inside, lt_of_not_ge fun le => hard (radius H inside le), hard, ?_⟩
  intro Z proper
  by_contra hn
  have hs : Z ⊆ block := Subset.trans proper.1 inside
  exact (not_le.mpr (card_lt_card proper))
    (low Z (mem_filter.mpr ⟨mem_powerset.mpr hs, hn⟩))

open Classical in
/-- A flag deletes its assigned one. Any nonempty pattern of flags
works with the same hard table. The separate tree for each address
uses the injectivity of its assignment. -/
theorem remove_flags (easy : Finset A → Prop) (H : Finset A)
    (hard : ¬ easy H) (proper : ∀ Z ⊂ H, easy Z)
    (loc : I ↪ A) (placed : ∀ i, loc i ∈ H) (fires : I → Prop) :
    easy (H.filter (fun a => ¬ ∃ i, loc i = a ∧ fires i)) ↔ ∃ i, fires i := by
  constructor
  · intro yes
    by_contra hn
    have same : H.filter (fun a => ¬ ∃ i, loc i = a ∧ fires i) = H := by
      ext a
      exact ⟨fun ha => (mem_filter.mp ha).1, fun ha =>
        mem_filter.mpr ⟨ha, fun ⟨i, _, hi⟩ => hn ⟨i, hi⟩⟩⟩
    exact hard (same ▸ yes)
  · rintro ⟨i, hi⟩
    apply proper
    refine ⟨filter_subset _ _, fun contain => ?_⟩
    exact (mem_filter.mp (contain (placed i))).2 ⟨i, rfl, hi⟩

end Reverse
#print axioms Reverse.minimal
#print axioms Reverse.remove_flags
