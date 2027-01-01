import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DensePrefixes
open Module LinearMap

/-- A mask with an item in bucket b and a gap at l. The selector bit
    is y, and x is the item bit when its bucket is being tested. -/
def hits (b s l : ℕ) (x y : ℤ) : ℤ :=
  (if b < s then 1 else if s < b then 0 else x) +
  (if l < b then y else 0) + (if l < s then 1-y else 1)

theorem always_tied (b s l : ℕ) (x y : ℤ)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) :
    hits b s l x y = 1 ∨ hits b s l x y = 2 := by
  unfold hits
  split_ifs <;> omega

noncomputable def loss (j : ℝ) := (j-1)*(j-2)/2

/-- Mixed variation with tester i and gap sum g before the bucket.
    All fixed bits, including all later gaps, are absorbed by z. -/
theorem prefix_hit (z x i g : ℝ) :
    loss (z+x+i) - loss (z+i) - loss (z+x+g) + loss (z+g) = x*(i-g) := by
  unfold loss
  ring

/-- A vanishing combination of the prefix differences has zero
    coefficient on every changed item, tested at its earlier gap. -/
theorem changed {ι : Type*} (k : ℕ) (u v : ι → ℕ) (c : ι → ℝ)
    (hu : ∀ i, 1 ≤ u i ∧ u i ≤ k) (hv : ∀ i, 1 ≤ v i ∧ v i ≤ k)
    (h : ∀ i l, 1 ≤ l → l < k →
      c i * ((if l < u i then 1 else 0) - (if l < v i then 1 else 0)) = 0)
    (i : ι) (hi : u i ≠ v i) : c i = 0 := by
  obtain ⟨hu1, hu2⟩ := hu i
  obtain ⟨hv1, hv2⟩ := hv i
  rcases lt_or_gt_of_ne hi with hlt | hgt
  · simpa [hlt] using h i (u i) hu1 (by omega)
  · simpa [hgt] using h i (v i) hv1 (by omega)

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [AddCommGroup W] [Module ℝ W]

/-- The global gap rank loss is paid once, after combining the buckets. -/
theorem restricted (A : V →ₗ[ℝ] W) (D : Submodule ℝ V) (e : ℕ)
    (small : finrank ℝ (ker A) ≤ e) :
    finrank ℝ D ≤ finrank ℝ (range (A.domRestrict D)) + e := by
  let T := A.domRestrict D
  have incl : (ker T).map D.subtype ≤ ker A := by
    rintro _ ⟨x, hx, rfl⟩
    exact mem_ker.mpr (mem_ker.mp hx)
  have le := Submodule.finrank_mono incl
  rw [Submodule.finrank_map_subtype_eq] at le
  have sum := T.finrank_range_add_finrank_ker
  change finrank ℝ D ≤ finrank ℝ (range T) + e
  omega

theorem distance (m k e r : ℕ) (left : m ≤ r + e) (right : r ≤ 2 * (k*e)) :
    m ≤ (2*k+1)*e := by
  rw [Nat.add_mul, Nat.mul_assoc, Nat.one_mul]
  omega

#print axioms always_tied
#print axioms prefix_hit
#print axioms changed
#print axioms restricted
#print axioms distance
end DensePrefixes
