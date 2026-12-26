import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- The growth comparison uses the SAME list of source edges, with
multiplicity, for the two signs. The seeds may be padded differently. -/
open Finset
namespace EdgeGrowth

/-- Each positive placement uses at least J variable ones; every yes
template has at least Y edges. Every negative template has at most Z.
The first bound can count distinct edges instead of multiplicities. -/
theorem average {X T : Type} [Fintype X] [Fintype T]
    (z : ℝ) (count : X → ℝ) (other : T → ℝ)
    (p q m J Y Z : ℝ)
    (xp : 0 < (Fintype.card X : ℝ)) (tp : 0 < (Fintype.card T : ℝ))
    (pos : ∀ x, J ≤ count x ∧ Y ≤ z + count x)
    (neg : ∀ t, z + other t ≤ Z)
    (on : ∑ x, count x = (Fintype.card X : ℝ) * (p*m))
    (off : ∑ t, other t = (Fintype.card T : ℝ) * (q*m)) :
    J ≤ p*m ∧ (q-p)*m ≤ Z-Y := by
  have lo := sum_le_sum (s := univ) (fun x _ => (pos x).1)
  have a := sum_le_sum (s := univ) (fun x _ => (pos x).2)
  have b := sum_le_sum (s := univ) (fun t _ => neg t)
  rw [sum_const,card_univ,nsmul_eq_mul,on] at lo
  rw [sum_add_distrib,sum_const,sum_const,card_univ,nsmul_eq_mul,nsmul_eq_mul,on,← mul_add] at a
  rw [sum_add_distrib,sum_const,sum_const,card_univ,nsmul_eq_mul,nsmul_eq_mul,off,← mul_add] at b
  have ay := le_of_mul_le_mul_left a xp
  have bz := le_of_mul_le_mul_left b tp
  exact ⟨le_of_mul_le_mul_left lo xp,by linarith⟩

/-- r is the fraction omitted, g is the fraction planted, z is the
inverse planting cost in natural log units. -/
theorem growth (r g p q m j z D : ℝ)
    (pos : 0 < g) (mr : 0 ≤ m) (rz : 0 ≤ r)
    (dens : p ≤ g^2) (hit : j^2/4 ≤ p*m)
    (gap : r/4 ≤ q-p) (inc : (q-p)*m ≤ D)
    (cost : (z*g)^2 ≤ 4*j^2*r) :
    z^2 ≤ 64*D := by
  have b : j^2 ≤ 4*g^2*m := by linarith [mul_le_mul_of_nonneg_right dens mr]
  have c : r*m ≤ 4*D := by linarith [mul_le_mul_of_nonneg_right gap mr]
  apply le_of_mul_le_mul_right _ (show 0 < g^2 by positivity)
  linarith [mul_le_mul_of_nonneg_right b rz,
    mul_le_mul_of_nonneg_left c (sq_nonneg g)]

/-- For the dense planting range it is enough to have one of two
bounds on the density shortfall of balanced colourings. -/
theorem density (r p q : ℝ) (hr : 0 ≤ r) (pr : p ≤ (1-r)^2)
    (cases : (1/2 ≤ r ∧ r ≤ 1 ∧ 1/2 ≤ q) ∨
      (r ≤ 1/2 ∧ 1-q ≤ 5*r/4)) :
    r/4 ≤ q-p := by
  rcases cases with ⟨lo,hi,good⟩ | ⟨hi,good⟩
  · nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]
  · nlinarith [mul_le_mul_of_nonneg_left hi hr]

#print axioms average
#print axioms growth
#print axioms density
end EdgeGrowth
