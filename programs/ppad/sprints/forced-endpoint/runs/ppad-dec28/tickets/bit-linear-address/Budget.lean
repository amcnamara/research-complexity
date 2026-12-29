import Std

/- A pair is (even, odd). The supplied correlation estimate is needed
   only for conjunctions of at most r available questions. -/
namespace LabelBudget

variable {X J : Type}

def diff (s : List (X × X)) (f : X → Int) : Int :=
  (s.map fun p => f p.2 - f p.1).sum

theorem linear (s : List (X × X)) (f g h : X → Int) :
    diff s (fun x => f x - g x + h x) = diff s f - diff s g + diff s h := by
  induction s with
  | nil => simp [diff]
  | cons p s ih =>
    simp only [diff, List.map_cons, List.sum_cons] at *
    omega

inductive Sign where
  | pos | neg | zero

def val : Sign → Int
  | .pos => 1
  | .neg => -1
  | .zero => 0

inductive Tree (J : Type) where
  | leaf (v : Sign)
  | ask (j : J) (lo hi : Tree J)

def depth : Tree J → Nat
  | .leaf _ => 0
  | .ask _ l h => 1 + max (depth l) (depth h)

variable (test : J → X → Bool)

def run : Tree J → X → Int
  | .leaf v, _ => val v
  | .ask j l h, x => if test j x then run h x else run l x

def guard (js : List J) (x : X) : Int :=
  if js.all (fun j => test j x) then 1 else 0

def masked (js : List J) (t : Tree J) (x : X) :=
  guard test js x * run test t x

theorem branch (js : List J) (j : J) (l h : Tree J) (x : X) :
    masked test js (.ask j l h) x =
      masked test js l x - masked test (j :: js) l x + masked test (j :: js) h x := by
  cases a : test j x <;> simp [masked, guard, run, a]

theorem signed_leaf (s : List (X × X)) (js : List J) (v : Sign) :
    diff s (masked test js (.leaf v)) = diff s (guard test js) * val v := by
  induction s with
  | nil => simp [diff]
  | cons p s ih =>
    simp only [diff, List.map_cons, List.sum_cons] at *
    rw [Int.add_mul, Int.sub_mul, ih]
    rfl

/-- Accumulate only positive tests, so every guard is one conjunction. -/
theorem adaptive (s : List (X × X)) (r : Nat) (B : Int) (hB : 0 ≤ B)
    (corr : ∀ js : List J, js.length ≤ r →
      -B ≤ diff s (guard test js) ∧ diff s (guard test js) ≤ B)
    (q : Nat) (t : Tree J) (js : List J)
    (ht : depth t ≤ q) (hj : js.length + q ≤ r) :
    -((3 : Int)^q * B) ≤ diff s (masked test js t) ∧
      diff s (masked test js t) ≤ (3 : Int)^q * B := by
  induction q generalizing t js with
  | zero =>
    cases t with
    | leaf v =>
      have hc := corr js (by omega)
      rw [signed_leaf]
      cases v <;> simp [val] <;> omega
    | ask j l h => simp [depth] at ht
  | succ q ih =>
    have (u : Tree J) (hu : depth u ≤ q) (rest : List J) (hr : rest.length + q ≤ r) :=
      ih u rest hu hr
    rw [Int.pow_succ, Int.mul_right_comm, Int.mul_comm _ 3]
    cases t with
    | leaf v =>
      have tmp := this (.leaf v) (by simp [depth]) js (by omega)
      omega
    | ask j l h =>
      simp only [depth] at ht
      have a := this l (by omega) js (by omega)
      have b := this l (by omega) (j :: js) (by simp; omega)
      have c := this h (by omega) (j :: js) (by simp; omega)
      rw [show masked test js (.ask j l h) = _ from funext (branch test js j l h), linear]
      omega

def total (ts : List (Tree J)) (x : X) : Int :=
  (ts.map fun t => run test t x).sum

theorem accumulate (s : List (X × X)) (ts : List (Tree J)) (T : Int)
    (per : ∀ t ∈ ts, diff s (run test t) ≤ T) :
    diff s (total test ts) ≤ (ts.length : Int) * T := by
  induction ts with
  | nil =>
    have e : diff s (total test ([] : List (Tree J))) = 0 := by
      clear per
      induction s with
      | nil => rfl
      | cons p s ih => simp [diff, total] at *; exact ih
    simp [e]
  | cons t ts ih =>
    have a := per t (by simp)
    have b := ih (fun u h => per u (by simp [h]))
    have c : diff s (total test (t :: ts)) = diff s (run test t) + diff s (total test ts) := by
      clear a b ih per
      induction s with
      | nil => simp [diff]
      | cons p s ih =>
        simp only [diff, List.map_cons, List.sum_cons] at *
        simp only [total, List.map_cons, List.sum_cons] at *
        omega
    rw [c, List.length_cons, Int.natCast_add, Int.add_mul]
    simp only [Int.natCast_one, Int.one_mul]
    omega

theorem margin (s : List (X × X)) (f : X → Int)
    (gap : ∀ p ∈ s, f p.1 + 1 ≤ f p.2) :
    (s.length : Int) ≤ diff s f := by
  induction s with
  | nil => simp [diff]
  | cons p s ih =>
    have a := gap p (by simp)
    have b := ih (fun u h => gap u (by simp [h]))
    simp only [diff, List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
      Int.natCast_one] at *
    omega

/-- The number of parity pairs, even with signed cancellation, cannot
    exceed the number of sites times the cost of testing one site. -/
theorem budget (s : List (X × X)) (ts : List (Tree J)) (r : Nat)
    (B : Int) (hB : 0 ≤ B)
    (corr : ∀ js : List J, js.length ≤ r →
      -B ≤ diff s (guard test js) ∧ diff s (guard test js) ≤ B)
    (small : ∀ t ∈ ts, depth t ≤ r)
    (gap : ∀ p ∈ s, total test ts p.1 + 1 ≤ total test ts p.2) :
    (s.length : Int) ≤ (ts.length : Int) * ((3 : Int)^r * B) := by
  apply Int.le_trans (margin s _ gap)
  apply accumulate
  intro t ht
  have a := (adaptive test s r B hB corr r t [] (small t ht) (by simp)).2
  have same : masked test [] t = run test t := by
    funext x
    simp [masked, guard]
  rwa [same] at a

#print axioms branch
#print axioms adaptive
#print axioms budget

end LabelBudget
