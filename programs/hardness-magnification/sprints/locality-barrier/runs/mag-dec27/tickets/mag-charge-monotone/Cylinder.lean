import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Order.BoundedOrder.Lattice
import Mathlib.Order.Monotone.Basic

/-! Transport of a single increasing bit through all partial substitutions. -/
namespace IncreasingCharge
open Finset

variable {P A M : Type} [DecidableEq P] [PartialOrder A] [BoundedOrder A]

abbrev Outside (p : P) (V : Type) := {i : P // i ≠ p} → V

def exterior (p : P) (f : P → A) : Outside p A := fun i => f i.val

def edge (b : Bool) : A := if b then ⊤ else ⊥

/-- A copy permutation takes the anchor to the current site, preserves the
line in both directions and leaves acceptance invariant. No invariance
hypothesis is imposed on the exterior bit or message. -/
theorem separate (Y : Finset (P → A)) (D : Finset P) (p : P)
    (z : Outside p A → Bool) (mono : Monotone z)
    (msg : A → Bool → M)
    (sufficient : ∀ f g, f ∈ Y → exterior p f = exterior p g →
      msg (f p) (z (exterior p f)) = msg (g p) (z (exterior p f)) → g ∈ Y)
    (copies : ∀ i ∈ D, ∃ e : P ≃ P, e p = i ∧
      (∀ j, e j ∈ D ↔ j ∈ D) ∧ ∀ f, f ∘ e ∈ Y ↔ f ∈ Y)
    (small : Y.card < 2 ^ D.card)
    (y : Outside p A) (b : Bool) (setting : z y = b)
    (marked : ∀ j : {j : P // j ≠ p}, j.val ∈ D → y j = edge (!b))
    (x x' : A) (ne : x ≠ x')
    (seed : (fun j => if j ∈ D then x else edge b) ∈ Y) :
    msg x b ≠ msg x' b := by
  intro collision
  let w (U : Finset P) : P → A :=
    fun j => if j ∈ U then x' else if j ∈ D then x else edge b
  have step (U : Finset P) (hu : U ⊆ D) : w U ∈ Y := by
    induction U using Finset.induction_on with
    | empty => simpa [w] using seed
    | @insert i U hi ih =>
      obtain ⟨id, sub⟩ := insert_subset_iff.mp hu
      obtain ⟨e, ei, stable, inv⟩ := copies i id
      have outside (j : {j : P // j ≠ p}) (hj : j.val ∉ D) :
          exterior p (w U ∘ e) j = edge b := by
        have h : e j.val ∉ D := mt (stable _).mp hj
        have u : e j.val ∉ U := mt (@sub _) h
        simp [exterior, w, u, h]
      have actual : z (exterior p (w U ∘ e)) = b := by
        cases b with
        | false =>
          have le : exterior p (w U ∘ e) ≤ y := by
            intro j
            by_cases d : j.val ∈ D
            · rw [marked j d]
              simp [edge]
            · rw [outside j d]
              simp [edge]
          have bound := mono le
          rw [setting] at bound
          exact (by decide : ∀ v : Bool, v ≤ false → v = false) _ bound
        | true =>
          have le : y ≤ exterior p (w U ∘ e) := by
            intro j
            by_cases d : j.val ∈ D
            · rw [marked j d]
              simp [edge]
            · rw [outside j d]
              simp [edge]
          have bound := mono le
          rw [setting] at bound
          exact (by decide : ∀ v : Bool, true ≤ v → v = true) _ bound
      apply (inv _).mp
      apply sufficient (w U ∘ e) _ ((inv _).mpr (ih sub))
      · funext j
        have diff : e j.val ≠ i := fun h => j.property (e.injective (h.trans ei.symm))
        simp [exterior, w, diff]
      · rw [actual]
        simpa [Function.comp_apply, ei, w, hi, id] using collision
  have size : D.powerset.card ≤ Y.card := by
    apply card_le_card_of_injOn w (fun u hu => step u (mem_powerset.mp hu))
    intro u hu v hv h
    ext j
    by_cases d : j ∈ D
    · have e := congrFun h j
      by_cases a : j ∈ u <;> by_cases c : j ∈ v <;>
        simp_all only [w, a, c, d, ↓reduceIte, ne, Ne.symm ne, iff_self,
          not_false_eq_true, iff_false, iff_true]
    · have a : j ∉ u := fun h => d (mem_powerset.mp hu h)
      have c : j ∉ v := fun h => d (mem_powerset.mp hv h)
      simp [a, c]
  rw [card_powerset] at size
  exact (not_le.mpr small) size

#print axioms separate
end IncreasingCharge
