import Grouped

/-!
Only gate specifies the algorithm. Path records completed reads for
each of the three inputs. The two final indices track whether a table
interval is open and the number of intervals already closed.
-/

namespace Grouped
open AdaptiveScan (Wire equal pos half)
open Label

def digit (z : Wire → Bool) (a : Nat) : Nat → Nat
  | 0 => 0
  | d+1 => 2 * digit z a d + (z (.i (a+d))).toNat

theorem digit_lt (z : Wire → Bool) (a d : Nat) : digit z a d < 2^d := by
  induction d with
  | zero => simp [digit]
  | succ d ih =>
    rw [digit,Nat.pow_succ]
    cases z (.i (a+d)) <;> simp <;> omega

theorem offset (z : Wire → Bool) (n a d : Nat) (stop : a+d ≤ n) :
    pos n z (a+d) = pos n z a + digit z a d * 2^(n-(a+d)) := by
  induction d with
  | zero => simp [digit]
  | succ d ih =>
    rw [Nat.add_succ,pos,ih (by omega),AdaptiveScan.scale (show a+d<n by omega),digit]
    unfold half
    rw [Nat.add_mul,Nat.mul_assoc 2, Nat.mul_left_comm (digit z a d), Nat.add_assoc]

namespace Layout
variable (L : Layout) (z : Wire → Bool)

inductive Path : Nat → Label → Nat → Nat → Nat → Bool → Nat → Prop where
  | start : Path 0 (pair 0 0 0 true none) 0 0 0 false 0
  | addr {t s i x j last r f} (p : Path t s i x j last r)
      (h : L.gate t s = (.i i,f)) :
      Path (t+1) (f (z (.i i))) (i+1) x j false (r+last.toNat)
  | other {t s i x j r f} (p : Path t s i x j false r)
      (h : L.gate t s = (.x x,f)) :
      Path (t+1) (f (z (.x x))) i (x+1) j false r
  | cell {t s i x j last r f} (p : Path t s i x j last r)
      (h : L.gate t s = (.v j,f)) :
      Path (t+1) (f (z (.v j))) i x (j+1) true r

def base (g : Nat) := pos L.n z (L.cut g)
def value (g : Nat) := digit z (L.cut g) (L.bits g)

theorem move_base {g : Nat} (h : g < L.k) :
    L.base z (g+1) = L.base z g + L.value z g * L.size (g+1) := by
  have e := offset z L.n (L.cut g) (L.bits g) (by rw [L.span h]; exact L.inside g h)
  rw [L.span h] at e
  exact e

def arrived (g : Nat) : Prop :=
  ∃ s last r, r + Bool.toNat last ≤ g ∧
    L.Path z (2*L.cut g + L.base z g) s (L.cut g) (L.cut g) (L.base z g) last r ∧
    L.gate (2*L.cut g + L.base z g) s =
      (.i (L.cut g), fun v => pair g 0 0 (equal z (L.cut g)) (some v))

theorem first_group : L.arrived z 0 := by
  refine ⟨pair 0 0 0 true none,false,0,by decide,?_,?_⟩
  · simp [base,L.first,pos,Path.start]
  · simp [gate,L.first,equal]

/-- At entry the first i gate may be supplied by a wait from the
previous group. The remaining pairs use their own prefix labels. -/
theorem pairs {g : Nat} (inside : g < L.k) (enter : L.arrived z g) :
    ∃ r ≤ g, L.Path z (2*L.cut (g+1)+L.base z g)
      (wait g (L.value z g) (equal z (L.cut (g+1))))
      (L.cut (g+1)) (L.cut (g+1)) (L.base z g) false r := by
  let a := L.cut g
  let p := L.base z g
  obtain ⟨s,last,r,before,path,gateEq⟩ := enter
  refine ⟨r+last.toNat,before,?_⟩
  have span : a+L.bits g = L.cut (g+1) := L.span inside
  have positive : 0 < L.bits g := by have := L.grows g inside; unfold bits; omega
  have step (d : Nat) (hd : d < L.bits g) :
      L.Path z (2*(a+d)+p+1)
        (pair g d (digit z a d) (equal z (a+d)) (some (z (.i (a+d)))))
        (a+d+1) (a+d) p false (r+last.toNat) := by
    induction d with
    | zero =>
      simpa only [Nat.add_zero,digit,a,p] using Path.addr path gateEq
    | succ d ih =>
      have full := Path.other (f := fun v => pair g (d+1) (digit z a (d+1))
        (equal z (a+d) && (v == z (.i (a+d)))) none)
        (ih (by omega)) (by simp [gate,digit,Nat.ne_of_lt hd,a])
      rw [show 2*(a+(d+1))+p+1 = 2*(a+d)+p+1+1+1 by omega, show a+(d+1)=a+d+1 by omega,equal]
      exact Path.addr full (by rfl)
  let d := L.bits g - 1
  have finish : d+1 = L.bits g := by unfold d; omega
  have done := Path.other (f := fun v => wait g (digit z a (d+1))
    (equal z (a+d) && (v == z (.i (a+d)))))
    (step d (by omega)) (by simp only [gate,digit,if_pos finish,a])
  have stop : a+d+1 = L.cut (g+1) := by omega
  rw [show 2*L.cut (g+1)+L.base z g = 2*(a+d)+p+1+1 by omega]
  have e : equal z (L.cut (g+1)) = (equal z (a+d) && (z (.x (a+d)) == z (.i (a+d)))) := by
    rw [← stop,equal]
  rw [stop,finish] at done
  rw [e]
  exact done

#print axioms pairs
end Layout
end Grouped
