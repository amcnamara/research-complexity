import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.EquivFin

/-! Pointwise rules for one block in an oracle prefix.
A pick is a set of addresses whose membership answer is one. -/
namespace JointBlocks
open Finset
variable {W I : Type}

def Legal (active pick : Finset W) : Prop :=
  pick ⊆ active ∧ (active.card ≤ 3 → pick.card ≤ 1) ∧
  (active.card = 3 → pick.card = 1)

-- Old active addresses keep their answers. Off the small layers legality
-- needs only the inclusion of the pick in the active set.
theorem extend {a p b : Finset W} (law : Legal a p) (sub : a ⊆ b) :
    ∃ r, Legal b r ∧ ∀ x ∈ a, (x ∈ r ↔ x ∈ p) := by
  classical
  obtain ⟨hp, hs, ht⟩ := law
  by_cases h : b.card = 3 ∧ p.card = 0
  · have ne : ¬ b ⊆ a := by
      intro hba
      have ae := Subset.antisymm sub hba
      have := ht (ae ▸ h.1)
      omega
    obtain ⟨x, hx, out⟩ := exists_of_ssubset (show a ⊂ b from ⟨sub, ne⟩)
    refine ⟨{x}, ⟨singleton_subset_iff.mpr hx, by simp, by simp⟩, ?_⟩
    intro y hy
    have yne : y ≠ x := fun e => out (e ▸ hy)
    simp [yne, card_eq_zero.mp h.2]
  · have cab := card_le_card sub
    refine ⟨p, ⟨Subset.trans hp sub, fun e => hs (cab.trans e), ?_⟩, fun _ _ => Iff.rfl⟩
    intro eq
    have small := hs (by omega)
    omega

-- In a shared block, one participant may have active requests outside
-- the common base. Other participants agree with it on the base.
theorem merge {b total : Finset W} (part pick ask : I → Finset W) (owner : I)
    (valid : Legal (part owner) (pick owner))
    (base : b ⊆ part owner) (live : part owner ⊆ total)
    (fixed : ∀ i x, x ∈ ask i → (x ∈ total ↔ x ∈ part i))
    (law : ∀ i, pick i ⊆ part i)
    (shared : ∀ i x, x ∈ b → (x ∈ pick owner ↔ x ∈ pick i))
    (exclusive : ∀ i x, x ∈ ask i → x ∈ total → x ∉ b → i = owner) :
    ∃ r, Legal total r ∧ ∀ i x, x ∈ ask i → (x ∈ r ↔ x ∈ pick i) := by
  obtain ⟨r, hr, keep⟩ := extend valid live
  refine ⟨r, hr, ?_⟩
  intro i x hx
  by_cases xt : x ∈ total
  · by_cases xb : x ∈ b
    · exact (keep x (base xb)).trans (shared i x xb)
    · have ei := exclusive i x hx xt xb
      subst i
      exact keep x ((fixed owner x hx).mp xt)
  · exact ⟨fun xr => (xt (hr.1 xr)).elim,
           fun xp => (xt ((fixed i x hx).mpr (law i xp))).elim⟩

-- The active nonbase requests have disjoint owners. Charge each such
-- participant to one of those addresses before discarding conflicts.
theorem private_count (people : Finset I) (active : Finset W) (privateReq : I → W → Prop)
    (witness : ∀ i ∈ people, ∃ x ∈ active, privateReq i x)
    (unique : ∀ i ∈ people, ∀ j ∈ people, ∀ x, privateReq i x → privateReq j x → i = j)
    (small : active.card ≤ 3) : people.card ≤ 3 := by
  classical
  by_cases h : Nonempty W
  · letI := Classical.inhabited_of_nonempty h
    have ex (i : I) : ∃ x : W, i ∈ people → x ∈ active ∧ privateReq i x := by
      by_cases hi : i ∈ people
      · obtain ⟨x, hx, hp⟩ := witness i hi
        exact ⟨x, fun _ => ⟨hx, hp⟩⟩
      · exact ⟨default, fun he => (hi he).elim⟩
    choose addr ha using ex
    apply le_trans _ small
    apply card_le_card_of_injOn addr (fun i hi => (ha i hi).1)
    intro i hi j hj eq
    apply unique i hi j hj (addr i) (ha i hi).2
    rw [eq]
    exact (ha j hj).2
  · have nz : ¬ people.Nonempty := by
      rintro ⟨i, hi⟩
      obtain ⟨x, _⟩ := witness i hi
      exact h ⟨x⟩
    simp [not_nonempty_iff_eq_empty.mp nz]

-- Fill three labelled slots once for the union of disjoint local lists.
-- Each local word is picked for exactly one of three draws. When all
-- slots are occupied every draw must pick one word.
theorem slots (s : Finset W) (small : s.card ≤ 3) :
    ∃ pick : Fin 3 → Finset W, (∀ k, Legal s (pick k)) ∧
       ∀ x ∈ s, ∃! k, x ∈ pick k := by
  classical
  let f : ↥s ↪ Fin 3 :=
    (Fintype.equivFin ↥s).toEmbedding.trans
      (Fin.castLEEmb (by simpa using small : Fintype.card ↥s ≤ 3))
  let g : W → Fin 3 := fun x => if h : x ∈ s then f ⟨x, h⟩ else 0
  have inj : Set.InjOn g (↑s : Set W) := by
    intro x hx y hy eq
    have e : f ⟨x, hx⟩ = f ⟨y, hy⟩ := by simpa [g, show x ∈ s from hx, show y ∈ s from hy] using eq
    exact congrArg Subtype.val (f.injective e)
  let t := fun k => s.filter (fun x => g x = k)
  refine ⟨t, ?_, ?_⟩
  · intro k
    have one : (t k).card ≤ 1 := by
      rw [card_le_one]
      intro x hx y hy
      obtain ⟨xs, xk⟩ := mem_filter.mp hx
      obtain ⟨ys, yk⟩ := mem_filter.mp hy
      exact inj xs ys (xk.trans yk.symm)
    refine ⟨filter_subset _ _, fun _ => one, ?_⟩
    intro eq
    have full : s.image g = (univ : Finset (Fin 3)) := by
      apply eq_of_subset_of_card_le (subset_univ _)
      rw [card_image_of_injOn inj, eq]
      simp
    obtain ⟨x, hx, he⟩ := mem_image.mp (show k ∈ s.image g by rw [full]; simp)
    have nz : 0 < (t k).card := card_pos.mpr ⟨x, mem_filter.mpr ⟨hx, he⟩⟩
    omega
  · intro x hx
    exact ⟨g x, mem_filter.mpr ⟨hx, rfl⟩, fun k hk => (mem_filter.mp hk).2.symm⟩

#print axioms extend
#print axioms merge
#print axioms private_count
#print axioms slots
end JointBlocks
