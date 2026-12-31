import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContactBends

/-- If an active pair agrees on a prescribed facet and on a nearby point
    above the same base price, a height difference forces that point back
    onto the facet. No orientation is used. -/
theorem noExtra {K : Type*} [CommRing K] [IsDomain K]
    (m n u v a h : K) (diff : m ≠ n)
    (base : m*h+u=n*h+v) (near : m*a+u=n*a+v) : a=h := by
  have eq : (m-n)*(a-h)=0 := by
    calc
      _ = (m*a+u-(n*a+v)) - (m*h+u-(n*h+v)) := by ring
      _ = 0 := by rw [base,near]; ring
  exact sub_eq_zero.mp ((mul_eq_zero.mp eq).resolve_left (sub_ne_zero.mpr diff))

/-- A surviving pair of slopes with different evaluations certifies a bend
    in the two-sided restriction. -/
theorem chord {K : Type*} [CommRing K] [LinearOrder K] [IsStrictOrderedRing K]
    (p q f r l : K) (pq : q < p) (forward : f+p ≤ r) (back : f-q ≤ l) :
    2*f < l+r := by linarith

theorem crossed (u v p q : ℤ) :
    max (u+p) (v+q) = max (u+q) (v+p) ↔ u=v ∨ p=q := by omega

theorem crossedParity (u v p q : ℤ)
    (u0 : u%2=0) (v1 : v%2=1) (p0 : p%2=0) (q1 : q%2=1) :
    (u+p)%2=0 ∧ (v+q)%2=0 ∧ (u+q)%2=1 ∧ (v+p)%2=1 := by omega

/-- Prices are multiplied by K. The four two-bit scores are 0, 2K,
    2K+2 and 2. The first singleton is the listed word's local state. -/
theorem exchange (K : ℤ) (pos : 0 < K) :
    0 < 2*K+2 ∧ 2*K < 2*K+2 ∧ 2*K+(2*K+2)-4*K < 2*K+2 ∧
    K*((2*K+2)-2*K)=2*K := by
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  ring

/-- Projecting two forms with different height coefficients substitutes
    the same winning binary word. An untouched pair coordinate sees -2. -/
theorem read (K r j k q : ℤ) :
    K*((r+k)-(r+j))-2*q = (-K)*j+K*k-2*q := by ring

/-- A nontrivial projected gap first appears at a union, never at
    a sum with two constant projected sets. -/
theorem sumFlat {V : Type*} [Add V] (S T : Set V)
    (a b : V) (f : ∀ u ∈ S, u=a) (g : ∀ v ∈ T, v=b) :
    ∀ x ∈ S, ∀ y ∈ T, x+y=a+b := by
  intro x hx y hy
  rw [f x hx, g y hy]

#print axioms noExtra
#print axioms chord
#print axioms crossed
#print axioms crossedParity
#print axioms exchange
#print axioms read
#print axioms sumFlat
end ContactBends
