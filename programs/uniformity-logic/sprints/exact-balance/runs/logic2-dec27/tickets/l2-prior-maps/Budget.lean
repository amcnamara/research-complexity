import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
Aggregate price on a set of maps. The coverage and sampling arguments
supply the two explicit premises in productPrice. All arithmetic is integral.
-/

namespace MapBudget
open Finset

private theorem ordered (x y a b k : ℕ) (hx : k ≤ x*a) (hy : k ≤ y*b) (h : x ≤ y) :
    k+k ≤ x*b+y*a := by
  by_cases ha : a ≤ b
  · exact Nat.add_le_add (hx.trans (Nat.mul_le_mul_left x ha))
      (hx.trans (Nat.mul_le_mul_right a h))
  obtain ⟨v, hv⟩ := Nat.exists_eq_add_of_le h
  subst y
  apply (Nat.add_le_add hx hy).trans
  calc
    _ = x*b+x*a+v*b := by ring
    _ ≤ x*b+x*a+v*a := Nat.add_le_add_left (Nat.mul_le_mul_left v (by omega)) _
    _ = _ := by ring

private theorem cross (x y a b k : ℕ) (hx : k ≤ x*a) (hy : k ≤ y*b) :
    k+k ≤ x*b+a*y := by
  rcases Nat.le_total x y with h | h
  · rw [Nat.mul_comm a y]
    exact ordered x y a b k hx hy h
  · rw [Nat.mul_comm a y, Nat.add_comm (x*b)]
    exact ordered y x b a k hy hx h

variable {ι : Type*}

private theorem aggregate (s : Finset ι) (x c : ι → ℕ) (k : ℕ)
    (each : ∀ i ∈ s, k ≤ x i * c i) :
    k * s.card^2 ≤ (∑ i ∈ s, x i) * (∑ i ∈ s, c i) := by
  have aux : (∑ _i ∈ s, ∑ _j ∈ s, (k+k)) ≤
      ∑ i ∈ s, ∑ j ∈ s, (x i*c j+c i*x j) :=
    sum_le_sum fun i hi => sum_le_sum fun j hj =>
      cross _ _ _ _ _ (each i hi) (each j hj)
  simp only [sum_const, Nat.nsmul_eq_mul, sum_add_distrib, ← mul_sum, ← sum_mul] at aux
  rw [Nat.mul_comm (∑ i ∈ s, c i)] at aux
  have eq : s.card * (s.card * (k+k)) = k*s.card^2 + k*s.card^2 := by ring
  rw [eq] at aux
  omega

theorem productPrice (s : Finset ι) (B c : ι → ℕ) (d L : ℕ) (hd : 0 < d)
    (cover : d ≤ 4 * ∑ i ∈ s, c i)
    (each : ∀ i ∈ s, d^2 ≤ L * B i * c i) :
    d^5 ≤ 64 * L * (∑ i ∈ s, B i) * (∑ i ∈ s, (c i)^2)^2 := by
  have first := aggregate s (fun i => L * B i) c (d^2) each
  rw [← mul_sum] at first
  have second := sum_mul_sq_le_sq_mul_sq s (fun _ => (1:ℕ)) c
  simp only [one_mul, one_pow, sum_const, Nat.nsmul_eq_mul, mul_one] at second
  let W := ∑ i ∈ s, c i
  let X := ∑ i ∈ s, B i
  let Y := ∑ i ∈ s, (c i)^2
  have pos : 0 < W := by unfold W; omega
  have cs : W^2 ≤ s.card*Y := second
  have combined : d^2*W^3 ≤ L*X*Y^2 := by
    apply Nat.le_of_mul_le_mul_right _ pos
    calc
      _ = d^2 * (W^2)^2 := by ring
      _ ≤ d^2 * (s.card*Y)^2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left cs _)
      _ = d^2 * s.card^2 * Y^2 := by ring
      _ ≤ L*X*W * Y^2 := Nat.mul_le_mul_right _ first
      _ = _ := by ring
  calc
    _ = d^2 * d^3 := by ring
    _ ≤ d^2 * (4*W)^3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left cover _)
    _ = 64 * (d^2*W^3) := by ring
    _ ≤ 64 * (L*X*Y^2) := Nat.mul_le_mul_left _ combined
    _ = 64 * L * X * Y^2 := by ring

/-- If the alphabet is q^m < d², every integral base whose mth power
reaches d is larger than the square root of the degree q. -/
theorem alphabet (q m d h : ℕ) (size : q^m < d^2) (cap : d ≤ h^m) :
    q < h^2 := by
  by_contra hq
  have bound := Nat.pow_le_pow_left (show h^2 ≤ q by omega) m
  rw [← pow_mul, Nat.mul_comm, pow_mul] at bound
  exact (Nat.not_lt_of_ge ((Nat.pow_le_pow_left cap 2).trans bound)) size

#print axioms productPrice
#print axioms alphabet

end MapBudget
