import Mathlib.Data.Nat.Basic
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Algebra.Group.Subgroup.Basic

namespace LateImage

/-- At a matched leaf, forgetting the exterior preserves the global width. -/
theorem residual {M g a b outside left : ℤ}
    (matched : outside + b = a) (low : M ≤ outside + left)
    (high : outside + left < M+g) :
    M-a+b ≤ left ∧ left < M-a+b+g := by
  omega

/-- Both candidate ranks fit in one residue interval without checking the target guard. -/
theorem ranks {ρ ρ' r b p q g d : ℕ} (old : ρ+b ≤ r+p) (cover : r ≤ ρ+d)
    (slack : p < b+g) (inc : ρ ≤ ρ') (inc' : ρ' ≤ ρ+1)
    (lo : r ≤ q) (hi : q ≤ r+1) :
    ρ' ≤ q+g ∧ q ≤ ρ'+d+1 := by
  omega

/-- Surjectivity supplies every requested correction pair at the true state. -/
theorem supply {V R : Type} [AddCommGroup V] [AddCommGroup R]
    (W : AddSubgroup V) (D : V →+ R)
    (onto : ∀ z, ∃ y ∈ W, D y = z) (u v : R)
    {x : V} (hx : x ∈ W) (image : D x = u+v) :
    ∃ y ∈ W, ∃ z ∈ W, D y = u ∧ D z = v ∧ y+z = x := by
  obtain ⟨z,hz,e⟩ := onto v
  refine ⟨x-z, W.sub_mem hx hz, z, hz, ?_, e, sub_add_cancel x z⟩
  rw [map_sub, image, e, add_sub_cancel_right]

/-- With a separating temporary key, any complete row from below is the same pair. -/
theorem key {V I K : Type} (W : Set V) (H : V → K) (read : V → I → Bool)
    (sep : ∀ x ∈ W, ∀ y ∈ W, H x = H y → x = y)
    {x : V} (hx : x ∈ W) (candidate : I → Bool)
    (below : ∀ i, ∃ y ∈ W, H y = H x ∧ read y i = candidate i) :
    read x = candidate := by
  funext i
  obtain ⟨y,hy,eqh,h⟩ := below i
  rw [sep y hy x hx eqh] at h
  exact h

#print axioms residual
#print axioms ranks
#print axioms supply
#print axioms key

end LateImage
