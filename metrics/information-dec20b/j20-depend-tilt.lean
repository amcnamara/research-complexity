import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace AffineTilt
variable {G : Type} [AddCommGroup G]

/-- Tilt increment along a word of signed displacements, including inverse moves. -/
def increments (g : G → ℝ) (s : G) : List G → ℝ
  | [] => 0
  | v :: vs => (g (s + v) - g s) + increments g (s + v) vs

theorem telescope (g : G → ℝ) (s : G) (vs : List G) :
    increments g s vs = g (s + vs.sum) - g s := by
  induction vs generalizing s with
  | nil => simp [increments]
  | cons v vs ih =>
    rw [increments, ih, List.sum_cons, add_assoc]
    abel

theorem loop (g : G → ℝ) (s : G) (vs : List G) (hs : vs.sum = 0) :
    increments g s vs = 0 := by
  simp [telescope, hs]

/-- A feature that omits one bit has zero alternating displacement,
pairing the two subfaces across that bit. -/
theorem missing {ι : Type} (l : List ι) (a b : ι → G) (h : ∀ i, a i = b i) :
    (l.map a).sum - (l.map b).sum = 0 := by
  rw [funext h, sub_self]

/-- Removing an arbitrarily large center before reading never amplifies error. -/
theorem centered (f g u v a b : ℝ) :
    ((f-a)-(g-b)) - (u-v) = (f-g-(u-v)) - (a-b) := by
  abel

#print axioms telescope
#print axioms loop
#print axioms missing
#print axioms centered
end AffineTilt
