import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RetainedFace

/-- Rowwise form of the difference in the two column spans.
a,b are the two contributions on Q, r is the surviving R contribution. -/
theorem overlap (a a' b b' r r' h : ℝ)
    (sameWord : r = a + b + h) (sameWord' : r' = a' + b' + h) :
    a - a' = (r - r') - (b - b') := by
  linarith

variable {J : Type*}

/-- Proportional differences plus actual zero minima force proportional
nonnegative rows. A signed or negative scale does not suffice. -/
theorem oriented (a b : J → ℝ) (scale : ℝ)
    (ha : ∀ j, 0 ≤ a j) (hb : ∀ j, 0 ≤ b j)
    (za : ∃ i, a i = 0) (zb : ∃ i, b i = 0)
    (ps : 0 ≤ scale)
    (parallel : ∀ i j, a i - a j = scale * (b i - b j)) :
    ∀ i, a i = scale * b i := by
  obtain ⟨j, zj⟩ := za
  obtain ⟨k, zk⟩ := zb
  intro i
  have eq₁ := parallel i j
  have eq₂ := parallel i k
  rw [zj] at eq₁
  rw [zk] at eq₂
  linarith [ha k, mul_nonneg ps (hb j)]

theorem disappears (a : J → ℝ) (za : ∃ j, a j = 0)
    (fixed : ∀ i j, a i - a j = 0) : ∀ i, a i = 0 := by
  obtain ⟨j, zj⟩ := za
  intro i
  linarith [fixed i j]

/-- Budget accounting including excess width and arbitrary replacement cost. -/
theorem charge (s e small removed paid cap : ℝ)
    (rank : small ≤ s + e - removed + paid)
    (record : s - small ≤ cap) :
    removed - paid - e ≤ cap := by
  linarith

#print axioms overlap
#print axioms oriented
#print axioms disappears
#print axioms charge
end RetainedFace
