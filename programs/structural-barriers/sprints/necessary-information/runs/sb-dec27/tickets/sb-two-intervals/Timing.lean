import Gates

/-!
Adapt the prefix and residue inductions of sb-path-intervals/Pairs.lean
and Route.lean at eda226422d428139976991bdf2aaa2f9cef40f40.
Here the two large digits end before the final address bit in general.
The second wait must enter a block loader at precisely the right gate.
-/

namespace TwoScan.Layout
open AdaptiveScan (Wire equal pos)
open Grouped (digit)
open Label
variable (L : Layout) (z : Wire → Bool)

def base (g : Bool) := pos L.n z (L.first g)
def value (g : Bool) := digit z (L.first g) (L.bits g)
def target (g : Bool) := pos L.n z (L.stop g)
def waiting (g : Bool) := wait g (L.value z g) (equal z (L.stop g))

def entered (g : Bool) : Prop :=
  ∃ s last r, r + Bool.toNat last ≤ g.toNat ∧
    L.Path z (2*L.first g+L.base z g) s (L.first g) (L.first g) (L.base z g) last r ∧
    L.gate (2*L.first g+L.base z g) s =
      (.i (L.first g),fun v => pair g 0 0 (equal z (L.first g)) (some v))

theorem start : L.entered z false :=
  ⟨pair false 0 0 true none,false,0,by decide,Path.start,rfl⟩

theorem compare_digit {g : Bool} (enter : L.entered z g) :
    ∃ r ≤ g.toNat, L.Path z (2*L.stop g+L.base z g) (L.waiting z g)
      (L.stop g) (L.stop g) (L.base z g) false r := by
  let a := L.first g
  let p := L.base z g
  obtain ⟨s,last,r,before,path,gateEq⟩ := enter
  refine ⟨r+last.toNat,before,?_⟩
  have span : a+L.bits g = L.stop g := L.parts g
  have positive : 0 < L.bits g := by have := L.bounds g; unfold bits; omega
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
      rw [show 2*(a+(d+1))+p+1 = 2*(a+d)+p+1+1+1 by omega, Nat.add_succ a d,equal]
      exact Path.addr full (by rfl)
  let d := L.bits g - 1
  have finish : d+1 = L.bits g := by unfold d; omega
  have done := Path.other (f := fun v => wait g (digit z a (d+1))
    (equal z (a+d) && (v == z (.i (a+d)))))
    (step d (by omega)) (by simp only [gate,digit,if_pos finish,a])
  have stopAt : a+d+1 = L.stop g := by omega
  rw [show 2*L.stop g+L.base z g = 2*(a+d)+p+1+1 by omega]
  have e : equal z (L.stop g) = (equal z (a+d) && (z (.x (a+d)) == z (.i (a+d)))) := by
    rw [← stopAt,equal]
  rw [stopAt,finish] at done
  rw [waiting,e]
  exact done

theorem offset (g : Bool) : L.target z g = L.base z g + L.value z g * L.unit g := by
  have e := Grouped.offset z L.n (L.first g) (L.bits g)
    (by rw [L.parts]; exact (L.bounds g).2)
  rw [L.parts] at e
  exact e

theorem residue (g : Bool) {u : Nat} (hu : u ≤ L.value z g * L.unit g) :
    (L.base z g+u) % L.span g = u := by
  have := L.parts g
  have := L.bounds g
  have dvd : L.span g ∣ L.base z g := (AdaptiveScan.block L.n z (L.first g) (by omega)).1
  have spanEq : L.span g = 2^L.bits g * L.unit g := by
    unfold span unit
    rw [show L.n-L.first g = L.bits g + (L.n-L.stop g) by omega,Nat.pow_add]
  have lt : u < L.span g := by
    rw [spanEq]
    exact Nat.lt_of_le_of_lt hu (Nat.mul_lt_mul_of_pos_right
      (Grouped.digit_lt _ _ _) (Nat.two_pow_pos _))
  rw [Nat.add_mod,Nat.mod_eq_zero_of_dvd dvd,Nat.zero_add,
    Nat.mod_eq_of_lt lt,Nat.mod_eq_of_lt lt]

theorem reach {g : Bool} (enter : L.entered z g) :
    ∃ last r, r ≤ g.toNat ∧ L.Path z (2*L.stop g+L.target z g) (L.waiting z g)
      (L.stop g) (L.stop g) (L.target z g) last r := by
  obtain ⟨r,small,pre⟩ := L.compare_digit z enter
  have scan (u : Nat) (hu : u ≤ L.value z g * L.unit g) :
      ∃ last, L.Path z (2*L.stop g+(L.base z g+u)) (L.waiting z g)
        (L.stop g) (L.stop g) (L.base z g+u) last r := by
    induction u with
    | zero => exact ⟨false,pre⟩
    | succ u ih =>
      obtain ⟨prev,step⟩ := ih (by omega)
      have ne : (L.base z g + u) % L.span g ≠ L.value z g * L.unit g := by
        rw [L.residue z g (by omega)]
        omega
      exact ⟨true,Path.cell (f := fun _ => L.waiting z g) step
        (by simp [waiting,gate,Nat.add_sub_cancel_left,ne])⟩
  obtain ⟨last,h⟩ := scan _ (Nat.le_refl _)
  rw [L.offset z g]
  exact ⟨last,r,small,h⟩

theorem hit (g : Bool) :
    L.gate (2*L.stop g+L.target z g) (L.waiting z g) =
      if g then (.v (L.target z g),L.collect 0 (fun _ => false) (equal z (L.stop g)))
      else (.i L.a,fun v => pair true 0 0 (equal z (L.stop g)) (some v)) := by
  have eq : L.target z g % L.span g = L.value z g * L.unit g := by
    rw [L.offset z g,L.residue z g (Nat.le_refl _)]
  simp only [waiting,gate,Nat.add_sub_cancel_left,eq,if_true]

theorem middle : L.entered z true := by
  obtain ⟨last,r,small,path⟩ := L.reach z (L.start z)
  have bit : last.toNat ≤ 1 := by cases last <;> decide
  exact ⟨L.waiting z false,last,r,by simp at small ⊢; omega,path,L.hit z false⟩

theorem begin_load :
    ∃ s last r, r ≤ 1 ∧
      L.Path z (2*L.m + pos L.n z L.m) s L.m L.m (pos L.n z L.m) last r ∧
      L.gate (2*L.m + pos L.n z L.m) s =
        (.v (pos L.n z L.m),L.collect 0 (fun _ => false) (equal z L.m)) := by
  obtain ⟨last,r,small,path⟩ := L.reach z (L.middle z)
  exact ⟨L.waiting z true,last,r,small,path,L.hit z true⟩

#print axioms begin_load
end TwoScan.Layout
