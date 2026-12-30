import Std

/-!
Integer versions of the compensation and separation steps of the adaptive
test. Each list item is (coefficient midpoint defect, convex slack).
Use common units within each comparison.
-/
namespace Adaptive

def mag (x : Int) : Int := x.natAbs

def total (xs : List (Int × Int)) := (xs.map Prod.fst).sum
def mass (xs : List (Int × Int)) := (xs.map (fun z => mag z.1)).sum
def cost (xs : List (Int × Int)) := (xs.map (fun z => mag (z.2 - z.1))).sum

theorem slack_sum (xs : List (Int × Int))
    (hs : ∀ z ∈ xs, 0 ≤ z.2) :
    mass xs ≤ total xs + 2 * cost xs := by
  induction xs with
  | nil => simp [total, mass, cost]
  | cons z zs ih =>
    have hz := hs z (by simp)
    have hh := ih (fun v hv => hs v (List.mem_cons_of_mem z hv))
    simp only [mass, total, cost, mag, List.map_cons, List.sum_cons] at *
    omega

theorem compensation (xs : List (Int × Int))
    (hs : ∀ z ∈ xs, 0 ≤ z.2) (hc : 16 * cost xs ≤ mass xs) :
    mass xs ≤ 2 * total xs := by
  have hh := slack_sum xs hs
  have h : 0 ≤ cost xs := by
    clear hh hc hs
    induction xs with
    | nil => simp [cost]
    | cons z zs ih =>
      simp only [cost, mag, List.map_cons, List.sum_cons] at *
      omega
  omega

/-- T on the symmetric chord is controlled by J on the parameter line.
C is the product of the Lipschitz and displacement budgets. -/
theorem chord (xs : List (Int × Int))
    (hs : ∀ z ∈ xs, 0 ≤ z.2) (hc : 16 * cost xs ≤ mass xs)
    {C chordDiff actualDiff parameterDiff : Int} (hC : 0 ≤ C)
    (move : chordDiff ≤ actualDiff + 2 * (C * mass xs))
    (lift : parameterDiff = actualDiff + 4 * (C * total xs)) :
    chordDiff ≤ parameterDiff := by
  have h := Int.mul_le_mul_of_nonneg_left (compensation xs hs hc) hC
  rw [Int.mul_left_comm C 2] at h
  omega

/-- Scale the two endpoint and midpoint scores by one common unit.
The input gap is the sum of the hinge gains. -/
theorem gap {step count err x y m a b f g : Int}
    (hp : 0 < step) (hc : step ≤ step * count)
    (he : 16 * err ≤ step)
    (hg : 13 * (step * count) ≤ 16 * (x + y - 2 * m))
    (hx : x ≤ f + err) (hy : y ≤ g + err)
    (ha : a ≤ m + err) (hb : b ≤ m + err) :
    step * count ≤ 2 * (f + g - a - b) := by omega

/-- Recenter the two winners and compare to the switched neighbors.
Unit is the chord step divided by the product of the motion and order
budgets. Loss is the original Lipschitz budget for one endpoint. -/
theorem collision {unit loss err c x y x₂ y₂ f g f₂ g₂ left right gain : Int}
    (hu : 0 < unit) (hl : 1024 * loss ≤ unit) (he : 16 * err ≤ loss)
    (hx : c - loss ≤ x) (hy : c - loss ≤ y)
    (hxx : x₂ ≤ c + 2 * loss) (hyy : y₂ ≤ c + 2 * loss)
    (hf : x ≤ f + err) (hg : y ≤ g + err)
    (hff : f₂ ≤ x₂ + err) (hgg : g₂ ≤ y₂ + err)
    (hflat : 64 * (left + right - 2 * c) ≤ unit)
    (hmotion : unit ≤ 4 * gain)
    (hswap : (2 * f - f₂) + (2 * g - g₂) + gain ≤ left + right + 2 * err) :
    False := by omega

#print axioms slack_sum
#print axioms compensation
#print axioms chord
#print axioms gap
#print axioms collision

end Adaptive
