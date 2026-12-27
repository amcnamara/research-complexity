import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.LinearAlgebra.Span.Defs
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset

/- A direction A acts by T, changing each affine factor by a scalar.
   Over the Boolean cube, take the coordinate flips. -/
namespace LayerDifferences
open Finset

/- At an assignment to the other names, a port c*y + b is the
   pair (c,b). Clearing y by the pivot y + a amounts to using y = 1 + a.
   The tail can contain arbitrarily many further copies of y. -/
def tailAt (fs : List (Bool × Bool)) (y : Bool) : Bool :=
  fs.all fun f => xor (f.1 && y) f.2

theorem pivot (fs : List (Bool × Bool)) (a l r : Bool) :
    (xor (l && r) a && tailAt fs (l && r)) =
      xor (a && tailAt fs (!a)) ((l && r) && tailAt fs (!a)) := by
  cases a <;> cases l <;> cases r <;> simp

#print axioms LayerDifferences.pivot

variable {X A ι K : Type*} [CommRing K]

def part (f : ι → X → K) (u : Finset ι) : X → K :=
  fun x => ∏ j ∈ u, f j x

def delta (t : X → X) : (X → K) →ₗ[K] (X → K) where
  toFun p x := p (t x) - p x
  map_add' _ _ := by funext x; exact add_sub_add_comm _ _ _ _
  map_smul' a p := by
    funext x
    exact (mul_sub a (p (t x)) (p x)).symm

def diffs (T : A → X → X) : List A → ((X → K) →ₗ[K] (X → K))
  | [] => LinearMap.id
  | a :: as => (diffs T as).comp (delta (T a))

variable [DecidableEq ι]
variable (f : ι → X → K) (T : A → X → X) (c : A → ι → K)
variable (hc : ∀ a i x, f i (T a x) = f i x + c a i)
include hc

theorem drop (a : A) (u : Finset ι) :
    delta (T a) (part f u) = ∑ v ∈ u.powerset.erase u,
      (∏ i ∈ u \ v, c a i) • part f v := by
  funext x
  change part f u (T a x) - part f u x = _
  rw [sum_apply]
  simp only [part, hc, Pi.smul_apply, smul_eq_mul]
  rw [prod_add, sub_eq_iff_eq_add]
  let q := fun v : Finset ι => (∏ i ∈ v, f i x) * ∏ i ∈ u \ v, c a i
  rw [← sum_erase_add u.powerset q (mem_powerset.mpr (Subset.refl u))]
  congr 1
  · apply sum_congr rfl
    intro v _
    exact mul_comm _ _
  · simp [q]

/-- Every application removes at least one more named factor. -/
theorem surviving (as : List A) (u : Finset ι) :
    diffs T as (part f u) ∈ Submodule.span K
      { p | ∃ v ⊆ u, v.card + as.length ≤ u.card ∧ p = part f v } := by
  induction as generalizing u with
  | nil =>
    exact Submodule.subset_span ⟨u, Subset.refl _, by simp, rfl⟩
  | cons a as ih =>
    rw [diffs, LinearMap.comp_apply, drop f T c hc, map_sum]
    apply Submodule.sum_mem
    intro v hv
    rw [map_smul]
    apply Submodule.smul_mem
    refine Submodule.span_mono ?_ (ih v)
    obtain ⟨hne, hsub⟩ := mem_erase.mp hv
    have hvu := mem_powerset.mp hsub
    have hlt := card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hvu, hne⟩)
    rintro p ⟨w, hwv, hsize, rfl⟩
    exact ⟨w, hwv.trans hvu, by rw [List.length_cons]; omega, rfl⟩

/-- Project to degree d-k using just the vanishing of shorter products. -/
theorem project {M : Type*} [AddCommGroup M] [Module K M]
    (π : (X → K) →ₗ[K] M) (as : List A) (u : Finset ι) (d : ℕ)
    (hd : d ≤ u.card) (hk : as.length ≤ d)
    (vanish : ∀ v ⊆ u, v.card < d - as.length → π (part f v) = 0) :
    π (diffs T as (part f u)) ∈ Submodule.span K
      { p | ∃ v ⊆ u, (d - as.length ≤ v.card ∧
        v.card ≤ d - as.length + (u.card - d)) ∧ p = π (part f v) } := by
  have h := surviving f T c hc as u
  generalize diffs T as (part f u) = p at h ⊢
  induction h using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨v, hv, hsize, rfl⟩ := hx
    by_cases hshort : v.card < d - as.length
    · rw [vanish v hv hshort]
      exact Submodule.zero_mem _
    exact Submodule.subset_span ⟨v, hv, ⟨by omega, by omega⟩, rfl⟩
  | zero => rw [map_zero]; exact Submodule.zero_mem _
  | add x y _ _ hx hy => rw [map_add]; exact Submodule.add_mem _ hx hy
  | smul a x _ hx => rw [map_smul]; exact Submodule.smul_mem _ a hx

#print axioms LayerDifferences.surviving
#print axioms LayerDifferences.project
end LayerDifferences
