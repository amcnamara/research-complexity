import Mathlib.Data.Finset.Basic
import Mathlib.Data.Fintype.Basic

/-! Positive tests for an input-dependent choice of disjoint regions. -/
namespace Guard
open Classical

variable {V E A : Type}

structure Network (V E A : Type) where
  ref : E → A
  adj : V → V → E → Prop
  near : V → V → Prop
  allow : V → (E → A) → Prop

variable (g : Network V E A)

def idle (u : V) : Prop := g.allow u g.ref

def agree (f : V → E → A) : Prop :=
  ∀ u v e, g.adj u v e → f u e = f v e

/-- Exterior sites carry reference symbols, even if their local test fails. -/
def works (s : Finset V) : Prop :=
  ∃ f, agree g f ∧ (∀ u ∈ s, g.allow u (f u)) ∧ ∀ u ∉ s, f u = g.ref

def ready (s : Finset V) : Prop :=
  works g s ∧ ∀ u ∈ s, ∀ v ∉ s, g.near u v → idle g v

theorem empty : ready g ∅ := by
  refine ⟨⟨fun _ => g.ref, fun _ _ _ _ => rfl, ?_, fun _ _ => rfl⟩, ?_⟩ <;> simp

/-- Every crossing has the reference symbol on both sides. -/
theorem merge {s t : Finset V} (hs : ready g s) (ht : ready g t)
    (hd : Disjoint s t) : ready g (s ∪ t) := by
  obtain ⟨⟨x, ax, bx, cx⟩, gs⟩ := hs
  obtain ⟨⟨y, ay, bys, cy⟩, gt⟩ := ht
  have outside : ∀ u ∈ s, y u = g.ref :=
    fun u hu => cy u (Finset.disjoint_left.mp hd hu)
  let z : V → E → A := fun u => if u ∈ s then x u else y u
  refine ⟨⟨z, ?_, ?_, ?_⟩, ?_⟩
  · intro u v e h
    have p := ax u v e h
    have q := ay u v e h
    by_cases hu : u ∈ s <;> by_cases hv : v ∈ s
    · simpa [z, hu, hv] using p
    · rw [cx v hv] at p
      rw [outside u hu] at q
      simpa [z, hu, hv] using p.trans q
    · rw [cx u hu] at p
      rw [outside v hv] at q
      simpa [z, hu, hv] using q.trans p
    · simpa [z, hu, hv] using q
  · intro u hu
    by_cases h : u ∈ s
    · simpa [z, h] using bx u h
    · simpa [z, h] using bys u ((Finset.mem_union.mp hu).resolve_left h)
  · intro u hu
    have a : u ∉ s := fun h => hu (Finset.mem_union_left _ h)
    have b : u ∉ t := fun h => hu (Finset.mem_union_right _ h)
    simpa [z, a] using cy u b
  · intro u hu v hv hn
    rcases Finset.mem_union.mp hu with h | h
    · exact gs u h v (fun a => hv (Finset.mem_union_left _ a)) hn
    · exact gt u h v (fun a => hv (Finset.mem_union_right _ a)) hn

def small (v : V) : Prop :=
  ∃ s : Finset V, v ∈ s ∧ ready g s ∧ ∀ u ∈ s, g.near u v

/-- Large chosen components are already merged into b. A fresh nonidle
center can take any small certificate. Its entire support avoids the past. -/
theorem extend {b : Finset V} (hb : ready g b)
    (supply : ∀ v ∉ b, ¬ idle g v → small g v) (want : Finset V) :
    ∃ t : Finset V, b ⊆ t ∧ ready g t ∧ ∀ v ∈ want, v ∉ t → idle g v := by
  induction want using Finset.induction_on with
  | empty => exact ⟨b, Finset.Subset.refl _, hb, by simp⟩
  | @insert v s _ ih =>
    obtain ⟨t, sub, ht, rest⟩ := ih
    by_cases can : v ∉ t ∧ ¬ idle g v
    · obtain ⟨u, hv, hu, hn⟩ :=
        supply v (fun h => can.1 (sub h)) can.2
      have hd : Disjoint t u := Finset.disjoint_left.mpr fun i a c =>
        can.2 (ht.2 i a v can.1 (hn i c))
      refine ⟨t ∪ u, fun _ h => Finset.mem_union_left _ (sub h), merge g ht hu hd, ?_⟩
      intro i hi miss
      rcases Finset.mem_insert.mp hi with rfl | h
      · exact False.elim (miss (Finset.mem_union_right _ hv))
      · exact rest i h (fun a => miss (Finset.mem_union_left _ a))
    · refine ⟨t, sub, ht, ?_⟩
      intro i hi miss
      rcases Finset.mem_insert.mp hi with rfl | h
      · exact by_contra fun bad => can ⟨miss, bad⟩
      · exact rest i h miss

theorem sound [Fintype V] {b : Finset V} (hb : ready g b)
    (supply : ∀ v ∉ b, ¬ idle g v → small g v) :
    ∃ f, agree g f ∧ ∀ u, g.allow u (f u) := by
  obtain ⟨t, _, ⟨⟨f, a, ok, outside⟩, _⟩, rest⟩ := extend g hb supply Finset.univ
  refine ⟨f, a, fun u => ?_⟩
  by_cases hu : u ∈ t
  · exact ok u hu
  · rw [outside u hu]
    exact rest u (Finset.mem_univ _) hu

#print axioms merge
#print axioms extend
#print axioms sound
end Guard
