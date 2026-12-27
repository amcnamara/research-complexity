import Std

namespace GirthBudget

-- Site-inclusive counts: a and b are the numbers per arm.
def a (P m : Nat) := P*m
def b (V m : Nat) := V*m - 1
def k (P V m : Nat) := a P m + b V m
def withheld (P : Nat) := 3*P-1
def upper (P V m : Nat) := 6*(a P m*V)
def lower (P V m : Nat) := 6*(b V m*P)
def cost (P V m : Nat) := 2+upper P V m+lower P V m

theorem layout {P V q h g m : Nat} (hm : 3 ≤ m) (pv : 0 < V)
    (room : q+h+g+9 ≤ V*m) :
    withheld P ≤ a P m ∧ V ≤ k P V m ∧ g ≤ k P V m ∧
    (∀ s, s ≤ q+5 → s+a P m-1+(h+2) ≤ k P V m) := by
  have hp := Nat.mul_le_mul_left P hm
  have hv := Nat.mul_le_mul_left V hm
  unfold withheld k a b
  refine ⟨by omega, by omega, by omega, ?_⟩
  intro s hs
  omega

theorem calibration {P V m : Nat} (hp : 0 < P) (hv : 0 < V) (hm : 3 ≤ m) :
    upper P V m = lower P V m + 2 + 2*withheld P := by
  have big : 1 ≤ V*m := Nat.mul_pos hv (by omega)
  have id : (V*m-1)*P+P = P*m*V := by
    calc
      _ = (V*m-1+1)*P := (Nat.succ_mul (V*m-1) P).symm
      _ = V*m*P := by rw [Nat.sub_add_cancel big]
      _ = P*m*V := by rw [Nat.mul_comm (V*m) P, Nat.mul_comm V m, Nat.mul_assoc]
  unfold upper lower a b withheld
  omega

-- X and Y count the vertices in all long and short packages.
-- Cells are disjoint. A true start is in a long package and avoids
-- the withheld sites. Only these incidence bounds are assumed.
theorem saturate {P V m X Y n votes cells : Nat}
    (hp : 0 < P) (hv : 0 < V) (hm : 3 ≤ m)
    (ceiling : X ≤ cells*upper P V m)
    (floor : cells*lower P V m ≤ Y)
    (contained : votes + cells*withheld P ≤ X)
    (disjoint : X+Y+2*cells ≤ n) :
    2*votes ≤ n ∧ (2*votes = n →
      X = cells*upper P V m ∧ Y = cells*lower P V m ∧
      votes + cells*withheld P = X ∧ X+Y+2*cells = n ∧ n = cells*cost P V m) := by
  have eq := congrArg (fun z => cells*z) (calibration hp hv hm)
  dsimp only at eq
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_left_comm cells 2] at eq
  unfold cost
  rw [Nat.mul_add, Nat.mul_add]
  omega

theorem sizePos (P V m : Nat) : 0 < cost P V m := by
  unfold cost
  omega

#print axioms layout
#print axioms calibration
#print axioms saturate
#print axioms sizePos
end GirthBudget
