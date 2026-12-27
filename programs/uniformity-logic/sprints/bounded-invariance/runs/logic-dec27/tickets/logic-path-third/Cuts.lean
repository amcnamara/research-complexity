/- Sum over every way of placing each orbit on one of two sides.
   Inputs are the singleton slopes scaled to a common integer denominator. -/
import Std
namespace PathCuts

def productSum : List Int → Int → Int → Int
  | [], l, r => l*r
  | x::xs, l, r => productSum xs (l+x) r + productSum xs l (r+x)

def sq (x : Int) := x*x

private theorem step (x s z l r : Int) :
    ((2*(l+x)+s)*(2*r+s) - z) + ((2*l+s)*(2*(r+x)+s) - z) =
    2*((2*l+(x+s))*(2*r+(x+s)) - (x*x+z)) := by
  have two (a : Int) : 2*a = a+a := by omega
  simp only [two, Int.mul_add, Int.add_mul, Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  omega

theorem shifted (xs : List Int) (l r : Int) :
    4*productSum xs l r =
    2^xs.length * ((2*l+xs.sum)*(2*r+xs.sum) - (xs.map sq).sum) := by
  induction xs generalizing l r with
  | nil =>
    simp only [productSum, List.sum_nil, List.map_nil, List.length_nil, Int.pow_zero,
      Int.one_mul, Int.add_zero, Int.sub_zero]
    have two (a : Int) : 2*a = a+a := by omega
    rw [two l, two r, Int.mul_add, Int.add_mul]
    omega
  | cons x xs ih =>
    rw [productSum, Int.mul_add, ih, ih, ← Int.mul_add]
    rw [step]
    simp only [List.sum_cons, List.map_cons, List.length_cons, Int.pow_succ, sq, Int.mul_assoc]

theorem average (xs : List Int) :
    4*productSum xs 0 0 = 2^xs.length * (sq xs.sum - (xs.map sq).sum) := by
  simpa [sq] using shifted xs 0 0

theorem concentration (xs : List Int) (m : Int)
    (hm : 0 ≤ m) (hs : m ≤ xs.sum)
    (bounds : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ m) :
    sq (xs.sum-m) ≤ sq xs.sum - (xs.map sq).sum := by
  have bound (ys : List Int) (h : ∀ x ∈ ys, 0 ≤ x ∧ x ≤ m) :
      (ys.map sq).sum ≤ m * ys.sum := by
    induction ys with
    | nil => simp
    | cons x zs ih =>
      obtain ⟨hx, hm'⟩ := h x List.mem_cons_self
      have i := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
      have j := Int.mul_le_mul_of_nonneg_right hm' hx
      simp only [List.map_cons, List.sum_cons, Int.mul_add, sq]
      omega
  have a := bound xs bounds
  have b := Int.mul_le_mul_of_nonneg_left hs hm
  simp only [sq, Int.sub_mul, Int.mul_sub, Int.mul_comm] at a b ⊢
  omega

#print axioms average
#print axioms concentration
end PathCuts
