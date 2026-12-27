import Mathlib.Tactic.Ring

/- One pair of clones. The four a values may be polynomials in all other
inputs. The signed notation specializes to addition in characteristic two. -/
namespace CloneGlue

variable {R : Type} [CommRing R]

def weight (i j x : R) : R :=
  (i - (1 - x)) * (j - (1 - x)) + x * (1 - x)

theorem one_pair (y z x a00 a01 a10 a11 : R) (hs : y + z = 1) (hp : y * z = 1) :
    (1 - y) * (1 - z) * a00 * weight 0 0 x +
    (1 - y) * z * a01 * weight 0 1 x +
    y * (1 - z) * a10 * weight 1 0 x +
    y * z * a11 * weight 1 1 x =
    (1 - x) * a00 + x * a11 := by
  have h : (1 - y) * (1 - z) = 1 := by
    calc
      _ = 1 - (y + z) + y * z := by ring
      _ = 1 := by rw [hs, hp]; ring
  rw [h, hp]
  unfold weight
  ring

#print axioms CloneGlue.one_pair
end CloneGlue
