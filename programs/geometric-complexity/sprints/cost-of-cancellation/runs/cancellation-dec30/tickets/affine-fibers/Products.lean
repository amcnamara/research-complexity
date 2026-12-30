import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Data.Fintype.Pi

/- Finite comparison using leading coefficients. Use the rational span of
   the undivided products as V. Its dimension is unchanged by dividing the
   whole space by a common nonzero rational function. -/
open Finset
namespace AffineProducts

variable {K V M : Type} [Field K] [AddCommGroup V] [Module K V] [LinearOrder M]

/-- Arbitrary ordered keys suffice. No well-ordering or nonnegative weights. -/
theorem independent {I : Type} [Fintype I]
    (f : I → V) (key : I → M) (coeff : M → V →ₗ[K] K)
    (inj : Function.Injective key)
    (top : ∀ i, coeff (key i) (f i) ≠ 0)
    (lower : ∀ i j, key j < key i → coeff (key i) (f j) = 0) :
    LinearIndependent K f := by
  classical
  refine Fintype.linearIndependent_iff.mpr ?_
  intro w hw t
  by_contra ht
  let s := univ.filter (fun j => w j ≠ 0)
  have ne : s.Nonempty := ⟨t, mem_filter.mpr ⟨mem_univ _, ht⟩⟩
  obtain ⟨i, hi, mx⟩ := exists_max_image s key ne
  have h := congrArg (coeff (key i)) hw
  rw [map_sum, map_zero, sum_eq_single_of_mem i (mem_univ i)] at h
  · rw [map_smul, smul_eq_mul] at h
    exact (mul_ne_zero (mem_filter.mp hi).2 (top i)) h
  · intro j _ hji
    rw [map_smul]
    by_cases hj : w j = 0
    · rw [hj, zero_smul]
    have lt := lt_of_le_of_ne (mx j (mem_filter.mpr ⟨mem_univ _, hj⟩))
      (fun he => hji (inj he))
    rw [lower i j lt, smul_zero]

variable {a b k : ℕ}

abbrev DataArray (b k : ℕ) := Fin b → Fin k → Bool

def columnSum (v : Fin k → Fin a → ℕ) (w : Fin k → Bool) (i : Fin a) : ℕ :=
  ∑ j, if w j then v j i else 0

/-- The payload columns are arbitrary. The leading key must read out
    all cross block entries with the same decoder. -/
theorem price [Module.Finite K V]
    (v : Fin k → Fin a → ℕ) (diss : Function.Injective (columnSum v))
    (f : DataArray b k → V) (key : DataArray b k → M)
    (read : M → Fin b → Fin a → ℕ)
    (decodes : ∀ w j, read (key w) j = columnSum v (w j))
    (coeff : M → V →ₗ[K] K)
    (top : ∀ w, coeff (key w) (f w) ≠ 0)
    (lower : ∀ w u, key u < key w → coeff (key w) (f u) = 0) :
    2 ^ (k * b) ≤ Module.finrank K V := by
  have inj : Function.Injective key := by
    intro w u he
    funext j
    apply diss
    rw [← decodes w j, he, decodes]
  have h := (independent f key coeff inj top lower).fintype_card_le_finrank
  simpa [DataArray, Fintype.card_fun, pow_mul] using h

#print axioms independent
#print axioms price
end AffineProducts
