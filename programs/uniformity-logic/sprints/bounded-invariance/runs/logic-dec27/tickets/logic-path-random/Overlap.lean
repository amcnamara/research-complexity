/- Counting ordered pairs of independent ranks for the obstruction in lower.md. -/
import Std

namespace Independent
variable {X : Type}

def total (xs : List X) (f : X → Int) : Int := (xs.map f).sum

def sign (b : Bool) : Int := if b then -1 else 1

theorem row (xs : List X) (f : X → Bool) (b : Bool) :
    2 * total xs (fun y => ((b != f y).toNat : Int)) =
      xs.length - sign b * total xs (fun y => sign (f y)) := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have h : 2 * ((b != f x).toNat : Int) = 1 - sign b * sign (f x) := by
      cases b <;> cases hh : f x <;> decide
    simp only [total, List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
      Int.natCast_one, Int.mul_add] at *
    omega

theorem product (xs ys : List X) (f : X → Bool) :
    2 * total xs (fun x => total ys (fun y => ((f x != f y).toNat : Int))) =
      (xs.length : Int) * ys.length -
        total xs (fun x => sign (f x)) * total ys (fun y => sign (f y)) := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have h := row ys f (f x)
    simp only [total, List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
      Int.natCast_one, Int.add_mul, Int.one_mul, Int.mul_add] at *
    omega

variable {Y : Type} [DecidableEq Y]

def overlap (a b : List Y) : Bool := a.any fun y => b.contains y

private theorem joint (a : List Y) (ys : List X) (L : X → List Y) (c : Int)
    (light : ∀ y ∈ a, total ys (fun j => ((L j).contains y).toNat) ≤ c) :
    total ys (fun j => (overlap a (L j)).toNat) ≤ a.length * c := by
  induction a with
  | nil =>
    clear light
    induction ys <;> simp_all [total, overlap]
  | cons y a ih =>
    have h := light y (by simp)
    have t := ih (fun z hz => light z (List.mem_cons_of_mem _ hz))
    have u :
        total ys (fun j => (overlap (y :: a) (L j)).toNat) ≤
        total ys (fun j => ((L j).contains y).toNat) +
          total ys (fun j => (overlap a (L j)).toNat) := by
      clear light h t ih
      induction ys with
      | nil => simp [total]
      | cons j ys h =>
        have p : ((overlap (y :: a) (L j)).toNat : Int) ≤
            ((L j).contains y).toNat + ((overlap a (L j)).toNat : Int) := by
          change (((L j).contains y || overlap a (L j)).toNat : Int) ≤ _
          cases (L j).contains y <;> cases overlap a (L j) <;> decide
        simp only [total, List.map_cons, List.sum_cons] at *
        omega
    simp only [List.length_cons, Int.natCast_add, Int.natCast_one, Int.add_mul, Int.one_mul]
    omega

/-- Bound the total covariance in integer units. K is the common scale. -/
theorem collision (xs ys : List X) (L : X → List Y) (d : X → X → Int) (K c q : Int)
    (hk : 0 ≤ K) (hc : 0 ≤ c)
    (light : ∀ y, total ys (fun j => ((L j).contains y).toNat) ≤ c)
    (small : ∀ i ∈ xs, ((L i).length : Int) ≤ q)
    (bound : ∀ i j, d i j ≤ K * ((overlap (L i) (L j)).toNat : Int)) :
    total xs (fun i => total ys (d i)) ≤ xs.length * (K * (q * c)) := by
  induction xs with
  | nil => simp [total]
  | cons i xs ih =>
    have z : total ys (d i) ≤
        K * total ys (fun j => (overlap (L i) (L j)).toNat) := by
      clear ih light
      induction ys with
      | nil => simp [total]
      | cons j ys h =>
        have u := bound i j
        simp only [total, List.map_cons, List.sum_cons, Int.mul_add] at *
        omega
    have w := joint (L i) ys L c (fun y _ => light y)
    have b := Int.mul_le_mul_of_nonneg_right (small i (by simp)) hc
    have a := Int.mul_le_mul_of_nonneg_left (Int.le_trans w b) hk
    have t := ih (fun j hj => small j (List.mem_cons_of_mem _ hj))
    simp only [total, List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
      Int.natCast_one, Int.add_mul, Int.one_mul] at *
    omega

#print axioms product
#print axioms collision
end Independent
