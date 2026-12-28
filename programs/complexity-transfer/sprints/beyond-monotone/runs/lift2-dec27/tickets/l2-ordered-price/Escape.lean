/-! Pointwise elimination of the middle data using one more monotone
observation. All numerators are in units 1/(4*N) for N samples.
The interval for the second score must be open in the middle region.
-/
namespace Escape

def squash (n q : Nat) : Nat :=
  if n < q ∧ q < 3*n then 2*n else q

def guard (n p : Nat) (i : Bool) : Nat :=
  if i then max p (3*n) else min p n

theorem lower (n u v : Nat) (hu : u ≤ n) (hv : v ≤ n) :
    guard n u false = u ∧ squash n v = v := by
  have out : ¬(n < v ∧ v < 3*n) := by omega
  simp [guard, squash, out, Nat.min_eq_left hu]

theorem upper (n u v : Nat) :
    guard n (3*n+u) true = 3*n+u ∧ squash n (3*n+v) = 3*n+v := by
  have out : ¬(n < 3*n+v ∧ 3*n+v < 3*n) := by omega
  have hg : max (3*n+u) (3*n) = 3*n+u := by omega
  simp [guard, squash, out, hg]

theorem middle (n a b : Nat) (i : Bool)
    (ha : a ≤ 2*n) (hb : 0 < b) (hc : b < 2*n) :
    guard n (n+a) i = n + (if i then 2*n else 0) ∧
    squash n (n+b) = 2*n := by
  cases i <;> simp only [guard, squash] <;> split <;> simp <;> omega

theorem monotoneSecond (n a b : Nat) (h : a ≤ b) :
    squash n a ≤ squash n b := by
  simp only [squash]
  split <;> split <;> omega

theorem monotoneFirst (n a b : Nat) (i j : Bool) (h : a ≤ b)
    (ij : i = true → j = true) : guard n a i ≤ guard n b j := by
  cases i <;> cases j <;> simp [guard] at * <;> omega

#print axioms lower
#print axioms upper
#print axioms middle
#print axioms monotoneSecond
#print axioms monotoneFirst
end Escape
