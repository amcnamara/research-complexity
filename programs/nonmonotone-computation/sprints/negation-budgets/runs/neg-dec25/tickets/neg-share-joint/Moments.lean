import Std

/-!
One external choice followed by a positive fair tape. Integer moment
inequalities for (13)-(18), after common scaling. A second moment of
a conditional probability is taken before mixing branches.
-/
namespace Moments

/-- The four events in (13) count one on a mixed output. -/
theorem partition (g a c : Bool) :
    let x := (!(g || a)).toNat
    let y := (!(g || c)).toNat
    let f := (g && a).toNat
    let z := (g && c).toNat
    let e := (a == c).toNat
    x+g.toNat+a.toNat = 1+f ∧ y+g.toNat+c.toNat = 1+z ∧
    x+y+f+z ≤ 1+e ∧ 1 ≤ x+y+f+z+e := by
  cases g <;> cases a <;> cases c <;> decide

/-- The products needed before averaging. The missing coordinate is
N - Y. No independence is imposed between events on one word. -/
theorem multiply (N X Y F Z E : Nat) (hx : X ≤ N) (hz : Z ≤ N)
    (up : X+Y+F+Z ≤ N+E) (lo : N ≤ X+Y+F+Z+E) :
    X*Z + Y*Z + Z*Z ≤ N*Z + E*N ∧
    N*Z ≤ X*N + F*Z + Y*Z + Z*Z + E*N ∧
    (N-X)*X ≤ X*Y+F*N+X*Z+E*N := by
  have ru := Nat.mul_le_mul_right Z up
  have rl := Nat.mul_le_mul_right Z lo
  have li := Nat.mul_le_mul_right X lo
  have eZ := Nat.mul_le_mul_left E hz
  have eX := Nat.mul_le_mul_left E hx
  have fX := Nat.mul_le_mul_left F hx
  have xZ := Nat.mul_le_mul_left X hz
  have total : (N-X)*X + X*X = N*X := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hx]
  simp only [Nat.add_mul] at ru rl li
  rw [Nat.mul_comm Y X, Nat.mul_comm Z X] at li
  omega

theorem nearest (N X : Nat) (h : X ≤ N) :
    let dist := if N ≤ 2*X then N-X else X
    dist*dist ≤ (N-X)*X := by
  dsimp
  split
  · exact Nat.mul_le_mul_left _ (by omega)
  · exact Nat.mul_le_mul_right _ (by omega)

/-- Mean probabilities and products with one fixed common denominator.
For example, yz is the mean of y times z, not the product of means.
loss is the mean of x times (1-x). -/
structure Stats where
  x : Nat
  y : Nat
  f : Nat
  z : Nat
  g : Nat
  a : Nat
  c : Nat
  e : Nat
  xy : Nat
  fz : Nat
  yz : Nat
  zz : Nat
  xz : Nat
  loss : Nat

/-- Linear consequences of partition, multiplication and association
on each branch at a fixed datum. -/
structure Local (s : Stats) (n : Nat) : Prop where
  first : s.x+s.g+s.a = n+s.f
  second : s.y+s.g+s.c = n+s.z
  low : s.xy ≤ s.e
  high : s.fz ≤ s.e
  upper : s.xz+s.yz+s.zz ≤ s.z+s.e
  lower : s.z ≤ s.x+s.fz+s.yz+s.zz+s.e
  split : s.loss ≤ s.xy+s.f+s.xz+s.e

/-- N = 3*Q. The two middle laws have targets 01 and 10.
The three rank bounds compare the sums of the two odd cuts.
The product comparison for X2 samples the external branch afresh. -/
theorem separation (Q d : Nat) (l r : Stats) (X2 variance distance2 : Nat)
    (local₁ : Local l (3*Q)) (local₂ : Local r (3*Q))
    (ok₁ : l.a ≤ Q ∧ 2*Q ≤ l.c ∧ l.e+l.a+Q ≤ l.c)
    (ok₂ : r.c ≤ Q ∧ 2*Q ≤ r.a ∧ r.e+r.c+Q ≤ r.a)
    (start : 2*Q ≤ l.g+l.a+2*d)
    (middle : l.g+l.c ≤ r.g+r.c+2*d)
    (last : r.g+r.a ≤ 4*Q+2*d)
    (xbound : l.x ≤ Q+d) (fbound : r.f ≤ Q+d)
    (down : r.y ≤ l.y+d)
    (both : l.z+r.yz ≤ r.z+l.yz+d)
    (either : 2*l.z+r.zz ≤ 2*r.z+l.zz+d)
    (resample : 3*X2 ≤ Q+3*d)
    (var : 3*variance+2*l.x = 3*X2+Q)
    (round : distance2 ≤ 2*l.loss+2*variance) :
    l.xz ≤ 29*d ∧ l.loss ≤ 46*d ∧ variance ≤ 4*d ∧ distance2 ≤ 100*d := by
  -- Use the first moments first, then the same-branch product tests.
  revert down both either resample var round
  have err : l.e+r.e ≤ 6*d := by omega
  have firstG : Q ≤ l.g+2*d ∧ l.g ≤ Q+4*d := by omega
  have lastG : 2*Q ≤ r.g+4*d ∧ r.g ≤ 2*Q+2*d := by omega
  clear start middle last
  have firstF : l.f ≤ 5*d := by have := local₁.first; omega
  have secondX : r.x ≤ 5*d := by have := local₂.first; omega
  have meanX : Q ≤ l.x+4*d := by have := local₁.first; omega
  intro down both either
  have gain : r.z ≤ l.z+5*d := by
    have := local₁.second
    have right := local₂.second
    omega
  clear ok₁ ok₂ firstG lastG xbound fbound down
  have square : r.zz ≤ l.zz+11*d := by omega
  clear gain either
  have cross : l.xz ≤ 29*d := by
    have upper := local₁.upper
    have lower := local₂.lower
    have high := local₂.high
    omega
  clear both square secondX
  have polar : l.loss ≤ 46*d := by
    have low := local₁.low
    have split := local₁.split
    omega
  -- The final comparison re-samples the branch, unlike the preceding two.
  intro resample var round
  have spread : variance ≤ 4*d := by omega
  exact ⟨cross, polar, spread, by omega⟩

#print axioms partition
#print axioms multiply
#print axioms nearest
#print axioms separation
end Moments
