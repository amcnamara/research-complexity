import Std

namespace InformationBound

/- Each charge is 0 or 1 according to the accuracy of the two tests.
   A wrong sign can cost one unit of rank advance, even if the wrong
   signed margin itself is very large. -/
theorem pay (Ay Ey An En miss : Nat)
    (monoA : Ay ≤ An) (monoE : Ey ≤ En)
    (correct : miss = 0 → Ey < Ay ∧ An ≤ En) :
    Ey+1 ≤ En+miss := by
  by_cases h : miss = 0
  · have m := correct h; omega
  · omega

structure Step where
  before : Nat
  after : Nat
  missed : Nat

def path (start : Nat) : List Step → Nat → Prop
  | [], z => start ≤ z
  | x::xs, z => start ≤ x.before ∧ x.before+1 ≤ x.after+x.missed ∧ path x.after xs z

def err (xs : List Step) := (xs.map Step.missed).sum

theorem progress (l r : Nat) (xs : List Step) (ok : path l xs r) :
    l + xs.length ≤ r + err xs := by
  induction xs generalizing l with
  | nil => simpa [err] using (show l ≤ r from ok)
  | cons x xs ih =>
    simp only [path] at ok
    have a := ih x.after ok.2.2
    simp only [List.length_cons,err,List.map_cons,List.sum_cons] at a ⊢
    omega

/- The unknown common offset cancels before the inequality below. -/
theorem excursion (a k U0 U1 E0 E1 B0 B1 : Nat)
    (pathOK : E0+a ≤ E1+k) (few : 4*k ≤ a)
    (up : B0 ≤ B1)
    (ends : 4*U0+4*(E1+B1) ≤ 4*U1+4*(E0+B0)+a) :
    2*U0+a ≤ 2*U1 := by omega

/- Check the telescoping of prefix conditioning after probabilities are
   scaled by a common denominator. -/
def inc (x : Nat) : List Nat → Nat
  | [] => 0
  | y::ys => (y-x) + inc y ys

def ordered (x : Nat) : List Nat → Prop
  | [] => True
  | y::ys => x ≤ y ∧ ordered y ys

theorem sumBound (x W : Nat) (xs : List Nat) (hx : x ≤ W)
    (cap : ∀ y ∈ xs, y ≤ W) (up : ordered x xs) :
    x+inc x xs ≤ W := by
  induction xs generalizing x with
  | nil => simpa [inc]
  | cons y ys ih =>
    simp only [ordered] at up
    have c := ih y (cap y (by simp)) (by intro v hv; exact cap v (List.mem_cons_of_mem _ hv)) up.2
    simp only [inc]
    omega

#print axioms pay
#print axioms progress
#print axioms excursion
#print axioms sumBound
end InformationBound
