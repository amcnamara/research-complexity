import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace BlockImages

/-- A nonzero remainder asks for one dimension cut on one ordinary band.
Here q is the actual weight quotient, f the proposed quotient, l the floor,
b the possible variation, d the uncapped rank and h the cut remainder. -/
theorem clipped {q f l b d h : ℕ} (hp : 0 < h) (hb : h ≤ b) :
    (b + 1) * f + h ≤ (b + 1) * q + min b (d - l) ↔
      f < q ∨ (f = q ∧ l + h ≤ d) := by
  rcases lt_trichotomy f q with hlt | he | hgt
  · have hle := Nat.mul_le_mul_left (b + 1) (show f + 1 ≤ q by omega)
    rw [Nat.mul_add, Nat.mul_one] at hle
    omega
  · subst q
    omega
  · have hle := Nat.mul_le_mul_left (b + 1) (show q + 1 ≤ f by omega)
    rw [Nat.mul_add, Nat.mul_one] at hle
    omega

theorem decode {q f l b d h : ℕ} (lo : l ≤ d) (hi : d ≤ l + b)
    (rem : h ≤ b) (value : (b + 1) * f + h = (b + 1) * q + min b (d - l)) :
    f = q ∧ l + h = d := by
  rcases lt_trichotomy f q with hlt | he | hgt
  · have hle := Nat.mul_le_mul_left (b + 1) (show f + 1 ≤ q by omega)
    rw [Nat.mul_add, Nat.mul_one] at hle
    omega
  · subst q
    omega
  · have hle := Nat.mul_le_mul_left (b + 1) (show q + 1 ≤ f by omega)
    rw [Nat.mul_add, Nat.mul_one] at hle
    omega

open Module

/-- Apply to a prefix map whose domain is the actual local image. This avoids
counting extra solutions in the kernel of the internal-to-boundary projection. -/
theorem opposite {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K V]
    (p : V →ₗ[K] W) (h : ℕ) :
    ¬ (h ≤ finrank K (LinearMap.range p)) ↔
      finrank K V < finrank K (LinearMap.ker p) + h := by
  have ht := p.finrank_range_add_finrank_ker
  omega

/-- A prefix with no dimension increment determines its next bit. -/
theorem determined {K V W U : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [AddCommGroup U] [Module K U]
    [FiniteDimensional K V] (p : V →ₗ[K] W) (q : V →ₗ[K] U)
    (mono : LinearMap.ker q ≤ LinearMap.ker p)
    (same : finrank K (LinearMap.range p) = finrank K (LinearMap.range q))
    (x y : V) (agree : p x = p y) : q x = q y := by
  have hp := p.finrank_range_add_finrank_ker
  have hq := q.finrank_range_add_finrank_ker
  have he : LinearMap.ker q = LinearMap.ker p :=
    Submodule.eq_of_le_of_finrank_eq mono (by omega)
  have hx : x - y ∈ LinearMap.ker p := by
    rw [LinearMap.mem_ker, map_sub, agree, sub_self]
  rw [← he, LinearMap.mem_ker, map_sub, sub_eq_zero] at hx
  exact hx

#print axioms clipped
#print axioms decode
#print axioms opposite
#print axioms determined
end BlockImages
