import Mathlib.RingTheory.Derivation.Basic
import Mathlib.RingTheory.Ideal.Prime

namespace BertiniCheck

variable {K A : Type*} [Field K] [CommRing A] [Algebra K A]

/-- The vanishing ideal of a stable irreducible slice has this property,
    even if the slice has no points fixed by conjugation. -/
theorem both (P : Ideal A) (prime : P.IsPrime)
    (f g : A) (stable : f ∈ P ↔ g ∈ P) (hprod : f*g ∈ P) :
    f ∈ P ∧ g ∈ P := by
  rcases prime.mem_or_mem hprod with hf | hg
  · exact ⟨hf, stable.mp hf⟩
  · exact ⟨stable.mpr hg, hg⟩

/-- A regular derivation applied to a product vanishing in this way
    cannot give a nonzero constant, regardless of singular points. -/
theorem obstruction (P : Ideal A) (prime : P.IsPrime) (D : Derivation K A A)
    (f g : A) (stable : f ∈ P ↔ g ∈ P) (hprod : f*g ∈ P)
    (c : K) (hc : c ≠ 0) (hder : D (f*g) = algebraMap K A c) : False := by
  obtain ⟨hf, hg⟩ := both P prime f g stable hprod
  have h : algebraMap K A c ∈ P := by
    rw [← hder, Derivation.leibniz, smul_eq_mul, smul_eq_mul]
    exact P.add_mem (P.mul_mem_right _ hf) (P.mul_mem_right _ hg)
  have h1 := P.mul_mem_left (algebraMap K A (c⁻¹)) h
  rw [← map_mul, inv_mul_cancel₀ hc, map_one] at h1
  exact prime.ne_top (P.eq_top_iff_one.mpr h1)

#print axioms both
#print axioms obstruction
end BertiniCheck
