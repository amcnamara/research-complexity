import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Ring.Abs

namespace ParabolaThreshold

theorem corner (a a' b b' c c' e e' r : ℝ) (hr : 0 ≤ r)
    (h : c+e-(a+b)^2 ∈ Set.Icc 0 (r^2))
    (i : c'+e-(a'+b)^2 ∈ Set.Icc 0 (r^2))
    (j : c+e'-(a+b')^2 ∈ Set.Icc 0 (r^2))
    (k : c'+e'-(a'+b')^2 ∈ Set.Icc 0 (r^2)) :
    |a-a'| ≤ r ∨ |b-b'| ≤ r := by
  have hp : |(a-a')*(b-b')| ≤ r^2 := by
    rw [abs_le]
    constructor <;> linarith [h.1,h.2,i.1,i.2,j.1,j.2,k.1,k.2]
  rw [abs_mul, sq] at hp
  by_cases h1 : |a-a'| ≤ r
  · exact Or.inl h1
  right
  by_contra h2
  have t := mul_pos (sub_pos.mpr (lt_of_not_ge h1)) (sub_pos.mpr (lt_of_not_ge h2))
  nlinarith [mul_nonneg (sub_nonneg.mpr (le_of_not_ge h1)) hr,
             mul_nonneg (sub_nonneg.mpr (le_of_not_ge h2)) hr]

theorem chord (x y z r : ℝ) (h : |x-z| ≤ r) :
    (y-x^2 ≥ r^2 → y ≥ 2*z*x-z^2+r^2) ∧
    (y ≥ 2*z*x-z^2+r^2 → y ≥ x^2) := by
  have hp := mul_self_le_mul_self (abs_nonneg _) h
  rw [abs_mul_abs_self] at hp
  constructor <;> intro hy <;> nlinarith [sq_nonneg (x-z)]

theorem split (q a b u : ℝ) (hu : 0 ≤ u)
    (ha : u/4 ≤ a) (hb : u/2 ≤ b) (hq : a*b ≤ q) : u^2/8 ≤ q := by
  nlinarith [mul_le_mul ha hb (by linarith) (by linarith)]

theorem rankLoss (kept accepted eps : ℝ) (he : 0 ≤ eps)
    (hk : kept ≤ accepted) (ha : accepted ≤ (1+eps)*kept) :
    accepted-kept ≤ eps*accepted := by
  nlinarith

#print axioms corner
#print axioms chord
#print axioms split
#print axioms rankLoss
end ParabolaThreshold
