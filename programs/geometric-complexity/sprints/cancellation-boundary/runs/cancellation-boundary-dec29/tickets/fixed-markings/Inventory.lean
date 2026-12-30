import Mathlib.LinearAlgebra.BilinearMap

/-! Partial designations under a group of translations subject to one additive map. -/
namespace FixedInventory

variable {I A : Type} [AddCommGroup A]
variable (H : I → AddSubgroup A) (σ : (I → A) →+ A) (tests : Set (Set I))

def allowed (x : I → A) := ∀ i, x i ∈ H i

/-- Each view can choose a different symmetry of the whole inventory.
A symmetry is an allowed offset of total zero. -/
def indist (x : I → A) :=
  ∀ S ∈ tests, ∃ d, allowed H d ∧ σ d = 0 ∧ ∀ i ∈ S, d i = x i

/-- The total can be supplied entirely outside the observed slots in every view. -/
def residual (z : A) :=
  ∀ S ∈ tests, ∃ u, allowed H u ∧ σ u = z ∧ ∀ i ∈ S, u i = 0

theorem views (cover : ∀ i, ∃ S ∈ tests, i ∈ S) (x : I → A) :
    indist H σ tests x ↔ allowed H x ∧ residual H σ tests (σ x) := by
  constructor
  · intro hv
    have hx : allowed H x := by
      intro i
      obtain ⟨S, hs, hi⟩ := cover i
      obtain ⟨d, hd, _, hh⟩ := hv S hs
      rw [← hh i hi]
      exact hd i
    refine ⟨hx, ?_⟩
    intro S hs
    obtain ⟨d, hd, hz, hh⟩ := hv S hs
    refine ⟨x - d, fun i => (H i).sub_mem (hx i) (hd i), ?_, ?_⟩
    · rw [map_sub, hz, sub_zero]
    · intro i hi
      rw [Pi.sub_apply, hh i hi, sub_self]
  · rintro ⟨hx, hr⟩ S hs
    obtain ⟨u, hu, he, hh⟩ := hr S hs
    refine ⟨x - u, fun i => (H i).sub_mem (hx i) (hu i), ?_, ?_⟩
    · rw [map_sub, he, sub_self]
    · intro i hi
      rw [Pi.sub_apply, hh i hi, sub_zero]

theorem exactImage (cover : ∀ i, ∃ S ∈ tests, i ∈ S) (hne : tests.Nonempty) (z : A) :
    (∃ x, indist H σ tests x ∧ σ x = z) ↔ residual H σ tests z := by
  constructor
  · rintro ⟨x, hx, rfl⟩
    exact ((views H σ tests cover x).mp hx).2
  · intro hr
    obtain ⟨S, hs⟩ := hne
    obtain ⟨u, hu, he, _⟩ := hr S hs
    refine ⟨u, (views H σ tests cover u).mpr ⟨hu, ?_⟩, he⟩
    rw [he]
    exact hr

theorem localRigidity {J B : Type} [Zero B] (read : J → A → B)
    (sep : ∀ z, (∀ j, read j z = 0) → z = 0)
    (seen : ∀ j, ∃ S ∈ tests, ∀ u, allowed H u → (∀ i ∈ S, u i = 0) → read j (σ u) = 0)
    (z : A) (hr : residual H σ tests z) : z = 0 := by
  apply sep
  intro j
  obtain ⟨S, hs, h⟩ := seen j
  obtain ⟨u, hu, he, hz⟩ := hr S hs
  rw [← he]
  exact h u hu hz

#print axioms views
#print axioms exactImage
#print axioms localRigidity
end FixedInventory
