import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ReadoutCheck

/-- Delete a bit from the partially restored total. Subtract the clean deletions. -/
theorem tagged (n r j0 j1 h0 h1 u v left right : ℝ)
    (hj0 : j0 = u + left) (hj1 : j1 = v + right)
    (hh0 : (n-1)*h0 = (n-1-r)*u + (n-r)*left)
    (hh1 : (n-1)*h1 = r*v + (r+1)*right) :
    (n-r)*j0 - (n-1)*h0 = u ∧ (r+1)*j1 - (n-1)*h1 = v := by
  rw [hj0, hj1, hh0, hh1]
  constructor <;> ring

/-- One admissible extension of the noisy tag inversion to signed inputs. -/
theorem binary (a b p q u v : ℝ)
    (hu : u = (1-a)*p + b*q) (hv : v = a*p + (1-b)*q) :
    (1-b)*u - b*v = (1-a-b)*p ∧ (1-a)*v - a*u = (1-a-b)*q := by
  rw [hu, hv]
  constructor <;> ring

/-- Any indistinguishable-pair argument survives random selection if the
    success guarantee is simultaneous for both orientations. -/
theorem fair (d s₀ s₁ : ℝ) (h : s₀ + s₁ ≤ 1 + d) (hd : d < 1/3) :
    (s₀ + s₁)/2 < 2/3 := by linarith

#print axioms tagged
#print axioms binary
#print axioms fair

end ReadoutCheck
