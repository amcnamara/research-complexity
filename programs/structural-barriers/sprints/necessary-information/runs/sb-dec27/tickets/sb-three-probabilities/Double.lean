import Mathlib.LinearAlgebra.Pi

/-! Independence of the three leaf complements in the two-selected comparison. -/
namespace DoubleLeaf
open LinearMap

variable {F V W Z : Type} [Field F] [AddCommGroup V] [Module F V]
    [AddCommGroup W] [Module F W] [AddCommGroup Z] [Module F Z]

theorem intersection (D A : Submodule F V) (h : D ≤ A)
    (f : V →ₗ[F] W) (g : V →ₗ[F] Z) :
    (D ⊓ ker f) ⊓ (D ⊓ ker g) = D ⊓ (A ⊓ ker f ⊓ ker g) := by
  ext v
  constructor
  · rintro ⟨⟨hd,hf⟩,_,hg⟩
    exact ⟨hd,⟨h hd,hf⟩,hg⟩
  · rintro ⟨hd,⟨_,hf⟩,hg⟩
    exact ⟨⟨hd,hf⟩,hd,hg⟩

/-- Elements from the three complements whose sum lies in the common
kernel must all vanish. -/
theorem independent (D U A B C P Q R : Submodule F V)
    (hA : A ≤ D) (hB : B ≤ D) (ab : A ⊓ B = U) (dc : D ⊓ C = U)
    (hP : P ≤ A) (hQ : Q ≤ B) (hR : R ≤ C)
    (p : Disjoint P U) (q : Disjoint Q U) (r : Disjoint R U)
    {x y z : V} (hx : x ∈ P) (hy : y ∈ Q) (hz : z ∈ R)
    (sum : x + y + z ∈ U) : x = 0 ∧ y = 0 ∧ z = 0 := by
  have hd : x + y + z ∈ D := (show U ≤ D by rw [← dc]; exact inf_le_left) sum
  have zd : z ∈ D := by
    simpa only [add_sub_cancel_left] using D.sub_mem hd (D.add_mem (hA (hP hx)) (hB (hQ hy)))
  have z0 : z = 0 :=
    Submodule.disjoint_def.mp r z hz (dc ▸ (show z ∈ D ⊓ C from ⟨zd,hR hz⟩))
  rw [z0, add_zero] at sum
  have hb : x + y ∈ B := (show U ≤ B by rw [← ab]; exact inf_le_right) sum
  have xb : x ∈ B := by simpa only [add_sub_cancel_right] using B.sub_mem hb (hQ hy)
  have x0 : x = 0 :=
    Submodule.disjoint_def.mp p x hx (ab ▸ (show x ∈ A ⊓ B from ⟨hP hx,xb⟩))
  rw [x0, zero_add] at sum
  exact ⟨x0, Submodule.disjoint_def.mp q y hy sum, z0⟩

#print axioms intersection
#print axioms independent
end DoubleLeaf
