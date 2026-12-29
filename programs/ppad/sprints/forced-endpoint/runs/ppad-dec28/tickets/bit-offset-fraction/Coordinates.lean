import Mathlib.LinearAlgebra.Dual.Lemmas

/-! Reading a pattern of coordinates leaves every output equally frequent
if every nontrivial output functional uses more coordinates than were read. -/

namespace PrintCoordinates

open Finset LinearMap
variable {ι K W : Type} [Fintype ι] [DecidableEq ι] [Field K]
  [AddCommGroup W] [Module K W] [DecidableEq K]

def invisible (S : Finset ι) : Submodule K (ι → K) where
  carrier := {x | ∀ i ∈ S, x i = 0}
  add_mem' := by
    intro x y hx hy i hi
    exact (show x i + y i = 0 by rw [hx i hi, hy i hi, add_zero])
  zero_mem' := by intro i _; rfl
  smul_mem' := by
    intro a x hx i hi
    exact (show a • x i = 0 by rw [hx i hi, smul_zero])

def spread (D : (ι → K) →ₗ[K] W) (d : ℕ) : Prop :=
  ∀ f : W →ₗ[K] K, f ≠ 0 →
    d ≤ (univ.filter fun i => f (D (Pi.single i 1)) ≠ 0).card

theorem free_outputs (D : (ι → K) →ₗ[K] W) (S : Finset ι) (d : ℕ)
    (hd : spread D d) (small : S.card < d) :
    Function.Surjective (D.comp (invisible S).subtype) := by
  let T := D.comp (invisible S).subtype
  change Function.Surjective T
  by_contra h
  rw [← range_eq_top, ← Ne, ← lt_top_iff_ne_top] at h
  obtain ⟨f, hn, hf⟩ := (range T).exists_le_ker_of_lt_top h
  apply (Nat.not_le_of_gt small)
  refine (hd f hn).trans (card_le_card ?_)
  intro i hi
  by_contra hmiss
  have hmem : Pi.single i (1 : K) ∈ invisible S := by
    intro j hj
    exact Pi.single_eq_of_ne (show j ≠ i by rintro rfl; contradiction) _
  have hzero := hf (show D (Pi.single i 1) ∈ range T from ⟨⟨_, hmem⟩, rfl⟩)
  exact (mem_filter.mp hi).2 hzero

def slice (D : (ι → K) →ₗ[K] W) (S : Finset ι) (p : ι → K) (w : W) :=
  {x : ι → K // D x = w ∧ ∀ i ∈ S, x i = p i}

theorem same_fiber (D : (ι → K) →ₗ[K] W) (S : Finset ι) (d : ℕ)
    (hd : spread D d) (small : S.card < d) (p : ι → K) (u v : W) :
    Nonempty (slice D S p u ≃ slice D S p v) := by
  obtain ⟨z, hz⟩ := free_outputs D S d hd small (v - u)
  have h : D z.val = v - u := hz
  have hs : ∀ i ∈ S, z.val i = 0 := z.property
  refine ⟨{
    toFun := fun x => ⟨x.val + z.val, ?_, ?_⟩
    invFun := fun y => ⟨y.val - z.val, ?_, ?_⟩
    left_inv := fun x => Subtype.ext (add_sub_cancel_right x.val z.val)
    right_inv := fun y => Subtype.ext (sub_add_cancel y.val z.val)
  }⟩
  · rw [map_add, x.property.1, h, add_comm, sub_add_cancel]
  · intro i hi; rw [Pi.add_apply, hs i hi, add_zero, x.property.2 i hi]
  · rw [map_sub, y.property.1, h, sub_sub_cancel]
  · intro i hi; rw [Pi.sub_apply, hs i hi, sub_zero, y.property.2 i hi]

#print axioms free_outputs
#print axioms same_fiber
end PrintCoordinates
