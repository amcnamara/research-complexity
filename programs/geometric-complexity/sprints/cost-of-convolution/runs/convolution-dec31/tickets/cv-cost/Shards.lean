import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- Elementary cover tests. Use only the upper inclusion for the support of a
   convolution. The microlocal identifications and existence of the simplices
   with the stated extension property belong to the hand proof. -/
namespace ShardCounts
open Finset
variable {V : Type} [AddCommGroup V] [Module ℝ V]

abbrev Cov (V : Type) [AddCommGroup V] [Module ℝ V] := V →ₗ[ℝ] ℝ

def shard (a : V) (s : Set (Cov V)) : Set (V × Cov V) :=
  {p | -p.2 ∈ s ∧ ∀ u ∈ s, u p.1 = u a}

def compose (X Y : Set (V × Cov V)) : Set (V × Cov V) :=
  {p | ∃ x y, (x, p.2) ∈ X ∧ (y, p.2) ∈ Y ∧ x + y = p.1}

/-- A shared covector and addition of base points send two shards into one. -/
theorem pair (a b : V) (s t : Set (Cov V)) :
    compose (shard a s) (shard b t) ⊆ shard (a + b) (s ∩ t) := by
  rintro ⟨z, u⟩ ⟨x, y, ⟨hx, he⟩, ⟨hy, hf⟩, h⟩
  change x + y = z at h
  subst z
  refine ⟨⟨hx, hy⟩, ?_⟩
  intro w hw
  exact (w.map_add x y).trans ((congrArg₂ (· + ·) (he w hw.1) (hf w hw.2)).trans
    (w.map_add a b).symm)

variable {I J : Type}

/-- Any pair of covers gives a cover indexed by their product. -/
theorem productCover {X Y Z : Set (V × Cov V)} {a : I → V} {b : J → V}
    {s : I → Set (Cov V)} {t : J → Set (Cov V)}
    (hz : Z ⊆ compose X Y)
    (hx : ∀ p ∈ X, ∃ i, p ∈ shard (a i) (s i))
    (hy : ∀ p ∈ Y, ∃ j, p ∈ shard (b j) (t j)) :
    ∀ p ∈ Z, ∃ ij : I × J, p ∈ shard (a ij.1 + b ij.2) (s ij.1 ∩ t ij.2) := by
  intro p hp
  obtain ⟨x, y, h, g, e⟩ := hz hp
  obtain ⟨i, hi⟩ := hx _ h
  obtain ⟨j, hj⟩ := hy _ g
  exact ⟨(i, j), pair _ _ _ _ ⟨x, y, hi, hj, e⟩⟩

def inward (P : Set V) : Set (V × Cov V) :=
  {p | p.1 ∈ P ∧ ∀ y ∈ P, p.2 p.1 ≤ p.2 y}

/-- At a point in the relative interior of a face, directions to points of
    its affine span admit a small positive step inside the original polytope.
    Only this one-sided extension is needed for inclusion of conormals. -/
theorem simplexCover {P : Set V} {T : I → Set V}
    (step : ∀ x ∈ P, ∃ i, x ∈ T i ∧ ∀ y ∈ T i, ∃ r : ℝ, 0 < r ∧ x + r • (y - x) ∈ P) :
    ∀ p ∈ inward P, ∃ i, p ∈ inward (T i) := by
  rintro ⟨x, u⟩ ⟨hx, hm⟩
  obtain ⟨i, hi, he⟩ := step x hx
  refine ⟨i, hi, ?_⟩
  intro y hy
  obtain ⟨r, hr, hs⟩ := he y hy
  have hu : u x ≤ u (x + r • (y - x)) := hm _ hs
  rw [map_add, map_smul, map_sub, smul_eq_mul] at hu
  change u x ≤ u y
  by_contra! h
  have hh := mul_neg_of_pos_of_neg hr (sub_neg.mpr h)
  linarith

/-- The price here is on the exponential scale. The covering axiom is
    supplied separately from any assumption about convolution. -/
theorem weighted [Fintype I] {P : Set V} {T : I → Set V}
    (price : Set V → ℝ) (budget : ℝ)
    (step : ∀ x ∈ P, ∃ i, x ∈ T i ∧ ∀ y ∈ T i, ∃ r : ℝ, 0 < r ∧ x + r • (y - x) ∈ P)
    (small : ∀ i, price (T i) ≤ budget)
    (combine : (∀ p ∈ inward P, ∃ i, p ∈ inward (T i)) → price P ≤ ∑ i, price (T i)) :
    price P ≤ Fintype.card I * budget := by
  refine (combine (simplexCover step)).trans ?_
  simpa using (Finset.sum_le_sum (s := Finset.univ) (fun i _ => small i))

#print axioms pair
#print axioms productCover
#print axioms simplexCover
#print axioms weighted

end ShardCounts
