import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! The partial AND projection for one-bit products. A tuple at a vertex
is represented by a global assignment restricted to the incident edges.
The local word is queried only at its zero-padded restriction.
No circuit, connectivity or expander assumption is needed here. -/
namespace ProductExterior
open Finset
abbrev Bit := ZMod 2

variable {V E I : Type} [DecidableEq V] [DecidableEq E] [DecidableEq I]

structure Packing (V E I : Type) where
  inc : V → Finset E
  region : V → Option I
  owner : E → Option I
  root : I → V
  incident : ∀ v e, e ∈ inc v → ∀ i, owner e = some i → region v = some i
  placed : ∀ i, region (root i) = some i

namespace Packing
variable (G : Packing V E I)
abbrev Words (V E I : Type) := I → V → (E → Bit) → Prop

def localRow (i : I) (v : V) (x : E → Bit) (e : E) : Bit :=
  if e ∈ G.inc v ∧ G.owner e = some i then x e else 0

def entry (v : V) (x y : E → Bit) : Bit := ∑ e ∈ G.inc v, x e * y e

def ext (m : E → Bit) (v : V) : Bit :=
  ∑ e ∈ G.inc v, if G.owner e = none then m e else 0

def unit (i : I) (v : V) : Bit := if v = G.root i then 1 else 0

def project (w : Words V E I) (v : V) (x : E → Bit) : Prop :=
  (∀ e ∈ G.inc v, G.owner e = none → x e = 1) ∧
  (∀ i, G.region v = some i → w i v (G.localRow i v x))

def positive (w : Words V E I) (i : I) : Prop :=
  ∃ x, ∀ v, G.region v = some i → w i v (G.localRow i v x)

def negative (w : Words V E I) (i : I) : Prop :=
  ∃ y, ∀ v, G.region v = some i → ∀ x, w i v (G.localRow i v x) →
    G.entry v (G.localRow i v x) y = G.unit i v

def acceptsNegative (σ : V → Bit) (i : I) : Prop :=
  ∀ w, G.negative w i → ∃ b, ∀ v x, G.project w v x → G.entry v x b = σ v

omit [DecidableEq V] in
/-- All blocks positive, with unrelated local witnesses, give a single
coherent row of the projected word. -/
theorem positive_all (w : Words V E I) (h : ∀ i, G.positive w i) :
    ∃ x, ∀ v, G.project w v x := by
  unfold positive at h
  obtain ⟨a, ha⟩ := Classical.axiomOfChoice h
  let x := fun e => (G.owner e).elim (1 : Bit) (fun j => a j e)
  refine ⟨x, fun v => ⟨?_, ?_⟩⟩
  · intro e _ he
    simp [x, he]
  · intro i hv
    have eq : G.localRow i v x = G.localRow i v (a i) := by
      funext e
      unfold localRow
      split
      · rename_i h
        simp [x, h.2]
      · rfl
    rw [eq]
    exact ha i v hv

def column (i : I) (m y : E → Bit) (e : E) : Bit :=
  if G.owner e = none then m e else if G.owner e = some i then y e else 0

omit [DecidableEq V] in
theorem split_column (i : I) (m y : E → Bit) (v : V) (x : E → Bit)
    (fixed : ∀ e ∈ G.inc v, G.owner e = none → x e = 1) :
    G.entry v x (G.column i m y) =
    G.ext m v + G.entry v (G.localRow i v x) y := by
  unfold entry ext
  rw [← sum_add_distrib]
  refine sum_congr rfl ?_
  intro e he
  by_cases h : G.owner e = none
  · simp [column, h, fixed e he h, localRow]
  · by_cases h' : G.owner e = some i <;> simp [column, h, h', he, localRow]

/-- One negative block suffices, even if all other words are arbitrary. -/
theorem negative_one (σ : V → Bit) (i : I)
    (mask : ∃ m, ∀ v, G.ext m v + G.unit i v = σ v) :
    G.acceptsNegative σ i := by
  obtain ⟨m, hm⟩ := mask
  intro w hw
  obtain ⟨y, hy⟩ := hw
  refine ⟨G.column i m y, ?_⟩
  intro v x hx
  rw [G.split_column i m y v x hx.1, ← hm v]
  apply congrArg (G.ext m v + ·)
  by_cases hv : G.region v = some i
  · exact hy v hv x (hx.2 i hv)
  · have off : v ≠ G.root i := by
      intro h
      exact hv (h ▸ G.placed i)
    rw [unit, if_neg off]
    apply sum_eq_zero
    intro e he
    have h : G.owner e ≠ some i := fun h => hv (G.incident v e he i h)
    simp [localRow, h]

/-- Necessity from the zero column. The only global facts are odd total
and cancellation of each exterior edge in the sum of incidence parities. -/
theorem exact_test [Fintype V] (σ : V → Bit) (i : I)
    (odd : ∑ v, σ v = 1) (even : ∀ m, ∑ v, G.ext m v = 0) :
    G.acceptsNegative σ i ↔ ∃ m, ∀ v, G.ext m v + G.unit i v = σ v := by
  refine ⟨?_, G.negative_one σ i⟩
  intro good
  let w : Words V E I := fun j v _ => j ≠ i ∨ v ≠ G.root i
  have hw : G.negative w i := by
    refine ⟨fun _ => 0, ?_⟩
    intro v _ x h
    have hne : v ≠ G.root i := Or.resolve_left h (by simp)
    simp [entry, unit, hne]
  obtain ⟨b, hb⟩ := good w hw
  let x : E → Bit := fun e => if G.owner e = none then 1 else 0
  have away : ∀ v, v ≠ G.root i → G.ext b v = σ v := by
    intro v hne
    have pos : G.project w v x :=
      ⟨fun e _ he => by simp [x, he], fun _ _ => Or.inr hne⟩
    rw [← hb v x pos]
    refine sum_congr rfl ?_
    intro e _
    by_cases he : G.owner e = none <;> simp [x, he]
  have atRoot : σ (G.root i) - G.ext b (G.root i) = 1 := by
    calc
      _ = ∑ v, (σ v - G.ext b v) := by
        symm
        apply sum_eq_single (G.root i)
        · intro v _ hne
          rw [away v hne, sub_self]
        · simp
      _ = 1 := by rw [sum_sub_distrib, odd, even b, sub_zero]
  refine ⟨b, ?_⟩
  intro v
  by_cases h : v = G.root i
  · subst v
    rw [unit, if_pos rfl, ← atRoot, add_sub_cancel]
  · simp [unit, h, away v h]

#print axioms positive_all
#print axioms split_column
#print axioms negative_one
#print axioms exact_test
end Packing
end ProductExterior
