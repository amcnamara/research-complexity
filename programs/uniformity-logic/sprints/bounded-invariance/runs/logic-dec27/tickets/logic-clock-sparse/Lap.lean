import Std

namespace FourLap

abbrev Letter := Fin 4
def u (a : Letter) : Int := (4 - (a.val : Int)) % 4
def v (a : Letter) : Int := u a - if a.val = 2 then 4 else 0
def bit (c : Bool) : Int := if c then 1 else 0
def out (a : Letter) (c : Bool) : Letter :=
  ⟨(a.val + if c then 3 else 0) % 4, Nat.mod_lt _ (by decide)⟩
def next (y : Letter) (c : Bool) : Bool :=
  if y.val = 0 then c else y.val == 2

theorem digit : ∀ (a : Letter) (c : Bool),
    v (out a c) + 4 * bit (next (out a c) c) = u a + bit c := by decide

def code (f : Letter → Int) : List Letter → Int
  | [] => 0
  | x :: xs => f x + 4 * code f xs

def scan (c : Bool) : List Letter → List Letter
  | [] => []
  | x :: xs => out x c :: scan (next (out x c) c) xs

def last (c : Bool) : List Letter → Bool
  | [] => c
  | x :: xs => last (next (out x c) c) xs

theorem lap (w : List Letter) (c : Bool) :
    code v (scan c w) + 4^w.length * bit (last c w) = code u w + bit c := by
  induction w generalizing c with
  | nil => simp [scan, last, code]
  | cons x xs ih =>
    have h := ih (next (out x c) c)
    have d := digit x c
    simp only [List.length_cons, scan, last, code, Int.pow_succ]
    rw [Int.mul_comm (4^xs.length) 4, Int.mul_assoc]
    omega

theorem difference (w : List Letter) :
    code v (scan true w) - code v (scan false w) =
    1 + 4^w.length * (bit (last false w) - bit (last true w)) := by
  have h := lap w true
  have g := lap w false
  rw [Int.mul_sub]
  simp only [show bit true = 1 by decide, show bit false = 0 by decide] at h g
  omega

#print axioms digit
#print axioms lap
#print axioms difference
end FourLap
