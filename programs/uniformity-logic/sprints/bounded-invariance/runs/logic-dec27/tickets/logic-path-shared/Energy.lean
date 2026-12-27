/- On one orbit, scale the orbit fraction and every cell fraction to
   integers with a common denominator. A cell weight is its graph count. -/
import Std
namespace PartEnergy

def g (d s : Int) := 2*s*(d-s)

theorem xor_invariant (d s : Int) (a : Bool) :
    g d (if a then d-s else s) = g d s := by
  cases a
  · rfl
  · simp only [if_true, g, show d-(d-s) = s from by omega]
    simp only [Int.mul_comm, Int.mul_assoc, Int.mul_left_comm]

def weighted (xs : List (Int × Int)) (f : Int → Int) : Int :=
  (xs.map fun a => a.1 * f a.2).sum

private theorem taylor (d p s : Int) :
    g d s + 2*((s-p)*(s-p)) = g d p + (2*d-4*p)*(s-p) := by
  have two (x : Int) : 2*x = x+x := by omega
  have four (x : Int) : 4*x = (x+x)+(x+x) := by omega
  simp only [g, two, four, Int.mul_sub, Int.sub_mul, Int.add_mul, Int.mul_add,
    Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  omega

theorem aggregate (d p : Int) (xs : List (Int × Int)) :
    weighted xs (g d) + 2 * weighted xs (fun s => (s-p)*(s-p)) =
      weighted xs (fun _ => g d p) + (2*d-4*p)*weighted xs (fun s => s-p) := by
  induction xs with
  | nil => simp [weighted]
  | cons a xs ih =>
    have e := congrArg (fun z => a.1*z) (taylor d p a.2)
    simp only [weighted, List.map_cons, List.sum_cons, Int.mul_add,
      Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] at ih e ⊢
    omega

theorem loss (d p : Int) (xs : List (Int × Int))
    (conserve : weighted xs (fun s => s-p) = 0) :
    weighted xs (fun _ => g d p) - weighted xs (g d) =
      2 * weighted xs (fun s => (s-p)*(s-p)) := by
  have e := aggregate d p xs
  rw [conserve, Int.mul_zero] at e
  omega

#print axioms xor_invariant
#print axioms aggregate
#print axioms loss
end PartEnergy
