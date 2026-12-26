import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

namespace Inactive.Boundaries

variable {I W C : Type} [Fintype I] [Fintype W] [Fintype C]

/-- Count clauses after arbitrary repetitions and constants have been substituted.
The only clause property needed is closure of the false set under union. -/
theorem clauses [Nonempty W] (cl : C → (I → W → Bool → Prop) → Prop)
    (closed : ∀ c x y, ¬ cl c x → ¬ cl c y →
      ¬ cl c (fun i w b => x i w b ∨ y i w b))
    (test : ∀ x, (∀ i, ∃ w, ∀ b, x i w b) ↔ ∀ c, cl c x) :
    Fintype.card I * 2 ^ Fintype.card W ≤ Fintype.card C := by
  classical
  let word (z : I × (W → Bool)) (i : I) (w : W) (b : Bool) :=
    i ≠ z.1 ∨ z.2 w = b
  have bad (z : I × (W → Bool)) : ∃ c, ¬ cl c (word z) := by
    by_contra! h
    obtain ⟨w, hw⟩ := (test _).mpr h z.1
    have e := (hw true).resolve_left (not_not.mpr rfl)
    have f := (hw false).resolve_left (not_not.mpr rfl)
    exact Bool.false_ne_true (f.symm.trans e)
  choose code failed using bad
  have inj : Function.Injective code := by
    intro z u same
    by_contra diff
    have joined : ∀ i, ∃ w, ∀ b, word z i w b ∨ word u i w b := by
      intro i
      obtain ⟨w₀⟩ := ‹Nonempty W›
      by_cases zi : i = z.1
      · by_cases ui : i = u.1
        · have ne : z.2 ≠ u.2 := fun eq => diff (Prod.ext (zi.symm.trans ui) eq)
          obtain ⟨w, hw⟩ := Function.ne_iff.mp ne
          refine ⟨w, fun b => ?_⟩
          have cover : z.2 w = b ∨ u.2 w = b := by
            revert hw
            cases z.2 w <;> cases u.2 w <;> cases b <;> decide
          exact cover.imp Or.inr Or.inr
        · exact ⟨w₀, fun _ => .inr (.inl ui)⟩
      · exact ⟨w₀, fun _ => .inl (.inl zi)⟩
    have fail : ¬ cl (code z) (word u) := same.symm ▸ failed u
    exact closed (code z) _ _ (failed z) fail ((test _).mp joined (code z))
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective code inj

/-- Dually, for the AND of independent pair disjunctions each term accepts
at most one choice of a single high bit per pair. -/
theorem terms (term : C → (W → Bool → Prop) → Prop)
    (closed : ∀ c x y, term c x → term c y →
      term c (fun w b => x w b ∧ y w b))
    (test : ∀ x, (∀ w, ∃ b, x w b) ↔ ∃ c, term c x) :
    2 ^ Fintype.card W ≤ Fintype.card C := by
  classical
  let word (u : W → Bool) (w : W) (b : Bool) := u w = b
  have good (u : W → Bool) : ∃ c, term c (word u) :=
    (test _).mp fun w => ⟨u w, rfl⟩
  choose code ok using good
  have inj : Function.Injective code := by
    intro u v eq
    have hv : term (code u) (word v) := eq.symm ▸ ok v
    have meet := (test _).mpr ⟨code u, closed _ _ _ (ok u) hv⟩
    funext w
    obtain ⟨b, left, right⟩ := meet w
    exact left.trans right.symm
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective code inj

/-- A local clause excludes all inputs below the upper test word.
An increasing local function that rejects the upper word cannot
accept a falsifying assignment. -/
theorem safe {S : Type} (f : (S → Prop) → Prop) (inc : Monotone f)
    (v : S → Prop) (bad : ¬ f v) (x : S → Prop) (ok : f x) :
    ∃ j, x j ∧ ¬ v j := by
  classical
  by_contra! h
  exact bad (inc (show x ≤ v from fun j => h j) ok)

#print axioms clauses
#print axioms terms
#print axioms safe

end Inactive.Boundaries
