import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max

/- In a nested pair relation, loss of a first label while the second
   projection is preserved forces strict loss in the zero fiber. -/
namespace LocalPrice

theorem kernel_loss {A B : Type} [AddGroup A] [AddGroup B]
    (large small : A → B → Prop)
    (diff : ∀ a b c d, large a b → large c d → large (a - c) (b - d))
    (plus : ∀ a b c d, small a b → small c d → small (a + c) (b + d))
    (nested : ∀ a b, small a b → large a b)
    (proj : ∀ a b, large a b → ∃ x, small x b)
    (loss : ∃ a b, large a b ∧ ∀ y, ¬small a y) :
    ∃ x, large x 0 ∧ ¬small x 0 := by
  obtain ⟨a,b,h,k⟩ := loss
  obtain ⟨c,hc⟩ := proj a b h
  have h0 := diff a b c b h (nested c b hc)
  rw [sub_self] at h0
  refine ⟨a - c,h0,?_⟩
  intro hsm
  have bad := plus (a - c) 0 c b hsm hc
  rw [sub_add_cancel, zero_add] at bad
  exact k b bad

/- The old minimizer is an order with arbitrary choices of an earlier
   parent per site, allowing also no parent. At least one term falls
   for every such choice. -/
theorem strict_sum {V I : Type} (sites : Finset V) (options : Finset I)
    (hn : options.Nonempty) (old new : I → V → ℕ)
    (mono : ∀ i ∈ options, ∀ u ∈ sites, new i u ≤ old i u)
    (strict : ∀ i ∈ options, ∃ u ∈ sites, new i u < old i u) :
    (options.image fun i => ∑ u ∈ sites, new i u).min' (hn.image _) <
      (options.image fun i => ∑ u ∈ sites, old i u).min' (hn.image _) := by
  have h := Finset.min'_mem (options.image fun i => ∑ u ∈ sites, old i u) (hn.image _)
  obtain ⟨i,hi,he⟩ := Finset.mem_image.mp h
  rw [← he]
  exact lt_of_le_of_lt (Finset.min'_le _ _ (Finset.mem_image_of_mem _ hi))
    (Finset.sum_lt_sum (mono i hi) (strict i hi))

#print axioms kernel_loss
#print axioms strict_sum
end LocalPrice
