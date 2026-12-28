import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Module.NatInt
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Post-disclosure check of the polynomial profile bound by a minimal cover.
The questions are common to all rows, and rows are distinct as functions. -/
namespace UnitProfiles

open Finset
open scoped Classical
variable {Q : Type*}

def side (S : Finset (Q → Bool)) (z : Q) (b : Bool) : Finset (Q → Bool) :=
  S.filter fun f => f z = b

/-- Existence of a complete test tree, with adaptive questions. -/
def reaches (S : Finset (Q → Bool)) : ℕ → Prop
  | 0 => S.Nonempty
  | d+1 => ∃ z, reaches (side S z false) d ∧ reaches (side S z true) d

/-- A choice of one column orientation per question. Each selected column
has a row with its preferred value exactly there among the selected columns.
No center row is required. -/
def StarBound (S : Finset (Q → Bool)) (M : ℕ) : Prop :=
  ∀ (b : Q → Bool) (T : Finset Q),
    (∀ z ∈ T, ∃ f ∈ S, ∀ w ∈ T, (f w = b w ↔ w = z)) → T.card ≤ M

theorem restrict_star {S U : Finset (Q → Bool)} {M : ℕ}
    (sm : StarBound S M) (h : U ⊆ S) : StarBound U M := by
  intro b T rows
  apply sm b T
  intro z hz
  obtain ⟨f, hf, e⟩ := rows z hz
  exact ⟨f, h hf, e⟩

theorem zero_depth {S : Finset (Q → Bool)} (h : ¬reaches S 1) : S.card ≤ 1 := by
  apply card_le_one.mpr
  intro f hf g hg
  funext z
  by_contra hn
  apply h
  rw [reaches]
  refine ⟨z, ?_⟩
  have x : reaches (side S z (f z)) 0 := ⟨f, mem_filter.mpr ⟨hf, rfl⟩⟩
  have y : reaches (side S z (g z)) 0 := ⟨g, mem_filter.mpr ⟨hg, rfl⟩⟩
  rw [Bool.eq_not_of_ne hn] at x
  cases he : g z
  · rw [he] at x y
    exact ⟨y, x⟩
  · rw [he] at x y
    exact ⟨x, y⟩

variable [Fintype Q]

/-- The small sides cover all but at most the complementary function.
A minimum subcover gives distinct witnesses for the flipped identity. -/
theorem cover_bound {S : Finset (Q → Bool)} {M B : ℕ}
    (sm : StarBound S M) (b : Q → Bool) (small : ∀ z, (side S z (b z)).card ≤ B) :
    S.card ≤ M*B + 1 := by
  let block := fun z => side S z (b z)
  let other := fun z => !(b z)
  let covers := fun T : Finset Q => S ⊆ insert other (T.biUnion block)
  have hu : covers univ := by
    intro f hf
    apply mem_insert.mpr
    by_cases he : ∃ z, f z = b z
    · obtain ⟨z, hz⟩ := he
      exact Or.inr (mem_biUnion.mpr ⟨z, mem_univ z, mem_filter.mpr ⟨hf, hz⟩⟩)
    left
    funext z
    exact Bool.eq_not_of_ne fun hz => he ⟨z, hz⟩
  let pool := univ.powerset.filter covers
  have full : (univ : Finset Q) ∈ pool :=
    mem_filter.mpr ⟨mem_powerset.mpr (Subset.refl _), hu⟩
  obtain ⟨T, hT, best⟩ := exists_min_image pool Finset.card ⟨univ, full⟩
  have cov : covers T := (mem_filter.mp hT).2
  have bound : T.card ≤ M := by
    apply sm b T
    intro z hz
    have need : ¬covers (T.erase z) := by
      intro he
      have he' : T.erase z ∈ pool :=
        mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _), he⟩
      exact (Nat.not_le_of_lt (card_erase_lt_of_mem hz)) (best _ he')
    obtain ⟨f, hf, miss⟩ := not_subset.mp need
    have neq : f ≠ other := fun he => miss (mem_insert.mpr (Or.inl he))
    obtain ⟨u, hu', hfu⟩ := mem_biUnion.mp ((mem_insert.mp (cov hf)).resolve_left neq)
    have only : ∀ w ∈ T, f w = b w → w = z := by
      intro w hw hwf
      by_contra hne
      exact miss (mem_insert.mpr (Or.inr (mem_biUnion.mpr
        ⟨w, mem_erase.mpr ⟨hne, hw⟩, mem_filter.mpr ⟨hf, hwf⟩⟩)))
    have hit : f u = b u := (mem_filter.mp hfu).2
    have eq := only u hu' hit
    subst u
    exact ⟨f, hf, fun w hw => ⟨only w hw, fun h => h.symm ▸ hit⟩⟩
  have vol : (T.biUnion block).card ≤ M*B := by
    refine card_biUnion_le.trans ?_
    have bysum := sum_le_card_nsmul T (fun z => (block z).card) B (fun z _ => small z)
    rw [smul_eq_mul] at bysum
    exact bysum.trans (Nat.mul_le_mul_right B bound)
  exact (card_le_card cov).trans ((card_insert_le _ _).trans (Nat.add_le_add_right vol 1))

/-- Apply with d = 8 and the star size bound obtained from one-bit equality. -/
theorem profile_bound (d M : ℕ) (hm : 1 ≤ M) (S : Finset (Q → Bool))
    (sm : StarBound S M) (depth : ¬reaches S (d+1)) :
    S.card ≤ (2*M)^d := by
  induction d generalizing S with
  | zero => simpa using zero_depth depth
  | succ d ih =>
    have small : ∀ z : Q, ∃ b : Bool, ¬reaches (side S z b) (d+1) := by
      intro z
      by_cases h : reaches (side S z false) (d+1)
      · exact ⟨true, fun h' => depth ⟨z, h, h'⟩⟩
      exact ⟨false, h⟩
    let b := fun z => Classical.choose (small z)
    have hs : ∀ z, (side S z (b z)).card ≤ (2*M)^d := by
      intro z
      apply ih _ (restrict_star sm (filter_subset _ _))
      exact Classical.choose_spec (small z)
    refine (cover_bound sm b hs).trans ?_
    have hp : 0 < M * (2*M)^d :=
      Nat.mul_pos hm (Nat.pow_pos (Nat.mul_pos (by decide) hm))
    rw [pow_succ, Nat.mul_comm _ (2*M), Nat.mul_assoc]
    omega

#print axioms zero_depth
#print axioms cover_bound
#print axioms profile_bound
end UnitProfiles
