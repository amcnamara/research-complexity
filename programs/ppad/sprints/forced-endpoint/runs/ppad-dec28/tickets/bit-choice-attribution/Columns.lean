import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Image
import Mathlib.Data.Finset.Card

/- Finite incidence accounting. The small-set list guarantee is an
assumption. No numerical encoding, list routine or graph is implemented. -/
namespace ChoiceColumns
open Finset

variable {W K C : Type} [DecidableEq K] [AddCommMonoid C]
variable {key : W → K} {S : Finset W} {R : ℕ}
variable {code : K → C} {names : C → Finset K}

/-- On an injective set, every packed binary column uses the very same
short-set identity, including a column with no contributors. -/
theorem column (identify : ∀ U : Finset K, U.card ≤ R →
      names (∑ u ∈ U, code u) = U)
    (small : S.card ≤ R) (separate : Set.InjOn key (↑S : Set W))
    (b : W → Bool) :
    names (∑ x ∈ S, if b x then code (key x) else 0) =
      (S.filter (fun x => b x)).image key := by
  have sub := filter_subset (fun x => b x = true) S
  have narrow : ((S.filter (fun x => b x)).image key).card ≤ R :=
    card_image_le.trans ((card_le_card sub).trans small)
  have inj : Set.InjOn key (↑(S.filter (fun x => b x)) : Set W) :=
    fun _ hx _ hy => separate (sub hx) (sub hy)
  have h := identify _ narrow
  rw [sum_image inj, sum_filter] at h
  exact h

/-- A single key reports the bits of one and the same contributor. -/
theorem same_member (identify : ∀ U : Finset K, U.card ≤ R →
      names (∑ u ∈ U, code u) = U)
    (small : S.card ≤ R) (separate : Set.InjOn key (↑S : Set W))
    (b : W → Bool) {x : W} (hx : x ∈ S) :
    key x ∈ names (∑ y ∈ S, if b y then code (key y) else 0) ↔ b x = true := by
  rw [column identify small separate b]
  constructor
  · intro h
    obtain ⟨y, hy, eq⟩ := mem_image.mp h
    obtain ⟨ys, by'⟩ := mem_filter.mp hy
    have yx := separate ys hx eq
    exact yx ▸ by'
  · intro h
    exact mem_image_of_mem _ (mem_filter.mpr ⟨hx, h⟩)

#print axioms column
#print axioms same_member
end ChoiceColumns
