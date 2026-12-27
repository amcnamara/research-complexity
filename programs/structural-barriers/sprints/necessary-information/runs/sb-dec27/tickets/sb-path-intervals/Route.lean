import Pairs

/-!
Completion of the operational upper bound. Every skip extends a trace
by one cell at a time. If the skip length is zero, the waiting gate
already names the next address wire or final target.
-/

namespace Grouped.Layout
open AdaptiveScan (Wire equal pos)
open Label

variable (L : Layout) (z : Wire → Bool)

theorem short {g : Nat} (h : g < L.k) :
    L.value z g * L.size (g+1) < L.size g := by
  rw [L.factor h]
  exact Nat.mul_lt_mul_of_pos_right (digit_lt _ _ _) (Nat.two_pow_pos _)

theorem residue {g u : Nat} (h : g < L.k) (hu : u ≤ L.value z g * L.size (g+1)) :
    (L.base z g+u) % L.size g = u := by
  have gc := L.grows g h
  have endAt := L.inside g h
  have dvd : L.size g ∣ L.base z g :=
    (AdaptiveScan.block L.n z (L.cut g) (by omega)).1
  have lt := Nat.lt_of_le_of_lt hu (L.short z h)
  rw [Nat.add_mod,Nat.mod_eq_zero_of_dvd dvd,Nat.zero_add,
    Nat.mod_eq_of_lt lt,Nat.mod_eq_of_lt lt]

def waiting (g : Nat) := wait g (L.value z g) (equal z (L.cut (g+1)))

theorem reach_wait {g : Nat} (inside : g < L.k) (enter : L.arrived z g) :
    ∃ last r, r ≤ g ∧
      L.Path z (2*L.cut (g+1)+L.base z (g+1)) (L.waiting z g)
        (L.cut (g+1)) (L.cut (g+1)) (L.base z (g+1)) last r := by
  obtain ⟨r,small,prePath⟩ := L.pairs z inside enter
  have scan (u : Nat) (hu : u ≤ L.value z g * L.size (g+1)) :
      ∃ last, L.Path z (2*L.cut (g+1)+(L.base z g+u)) (L.waiting z g)
        (L.cut (g+1)) (L.cut (g+1)) (L.base z g+u) last r := by
    induction u with
    | zero => exact ⟨false,prePath⟩
    | succ u ih =>
      obtain ⟨prev,step⟩ := ih (by omega)
      have ne : (L.base z g + u) % L.size g ≠ L.value z g * L.size (g+1) := by
        rw [L.residue z inside (by omega)]
        omega
      exact ⟨true,Path.cell (f := fun _ => L.waiting z g) step
        (by simp [waiting,gate,Nat.add_sub_cancel_left,ne])⟩
  obtain ⟨last,h⟩ := scan _ (Nat.le_refl _)
  rw [L.move_base z inside]
  exact ⟨last,r,small,h⟩

theorem reached_gate {g : Nat} (inside : g < L.k) :
    L.gate (2*L.cut (g+1)+L.base z (g+1)) (L.waiting z g) =
      if g+1 = L.k then
        (.v (L.base z (g+1)),fun v => saved (equal z (L.cut (g+1)) && v))
      else (.i (L.cut (g+1)),fun v => pair (g+1) 0 0 (equal z (L.cut (g+1))) (some v)) := by
  have hit : L.base z (g+1) % L.size g = L.value z g * L.size (g+1) := by
    rw [L.move_base z inside,L.residue z inside (Nat.le_refl _)]
  simp only [waiting,gate,Nat.add_sub_cancel_left,hit,if_true]

theorem enter_group {g : Nat} (inside : g < L.k) : L.arrived z g := by
  induction g with
  | zero => exact L.first_group z
  | succ g ih =>
    have pre : g < L.k := by omega
    obtain ⟨last,r,small,path⟩ := L.reach_wait z pre (ih pre)
    have gate := L.reached_gate z pre
    rw [if_neg (Nat.ne_of_lt inside)] at gate
    have bit : last.toNat ≤ 1 := by cases last <;> decide
    exact ⟨L.waiting z g,last,r,by omega,path,gate⟩

/-- The final interval remains open. All earlier intervals are closed. -/
theorem complete :
    ∃ r, r+1 ≤ L.k ∧ L.Path z (2*L.n+2^L.n)
      (saved (equal z L.n && z (.v (pos L.n z L.n))))
      L.n L.n (2^L.n) true r := by
  let g := L.k-1
  have kp := L.positive
  have last : g+1 = L.k := by unfold g; omega
  have pre : g < L.k := by omega
  obtain ⟨opened,r,small,path⟩ := L.reach_wait z pre (L.enter_group z pre)
  have test := L.reached_gate z pre
  rw [if_pos last] at test
  have hit := Path.cell path test
  simp only [last,L.last,base] at hit
  let j := pos L.n z L.n
  let v := equal z L.n && z (.v j)
  have room : j+1 ≤ 2^L.n := by
    simpa [j] using (AdaptiveScan.block L.n z L.n (Nat.le_refl _)).2
  have suffix (u : Nat) :
      L.Path z (2*L.n+(j+1+u)) (saved v) L.n L.n (j+1+u) true r := by
    induction u with
    | zero => exact hit
    | succ u ih =>
      exact Path.cell (f := fun _ => saved v) ih
        (by simp [gate,Nat.add_sub_cancel_left])
  have done := suffix (2^L.n-(j+1))
  rw [Nat.add_sub_of_le room] at done
  exact ⟨r,by omega,done⟩

def state : Nat → Label
  | 0 => pair 0 0 0 true none
  | t+1 =>
    let step := L.gate t (state t)
    step.2 (z step.1)

theorem follows {s t i x j last r} (h : L.Path z t s i x j last r) : L.state z t = s := by
  induction h with
  | start => rfl
  | addr _ h ih | other _ h ih | cell _ h ih => simp [state,ih,h]

theorem reachable (t : Nat) : L.legal (L.state z t) := by
  induction t with
  | zero => exact L.initial
  | succ t ih => exact L.legal_step t _ _ ih

theorem exact_output : L.state z (2*L.n+2^L.n) =
    saved (if ∀ j < L.n, z (.x j) = z (.i j) then z (.v (pos L.n z L.n)) else false) := by
  obtain ⟨_,_,path⟩ := L.complete z
  rw [L.follows z path]
  by_cases h : ∀ j < L.n, z (.x j) = z (.i j)
  · rw [if_pos h,(AdaptiveScan.compares z L.n).mpr h,Bool.true_and]
  · have he : equal z L.n = false := by
      cases e : equal z L.n with
      | false => rfl
      | true => exact False.elim (h ((AdaptiveScan.compares z L.n).mp e))
    rw [if_neg h,he,Bool.false_and]

#print axioms complete
#print axioms reachable
#print axioms exact_output
end Grouped.Layout
