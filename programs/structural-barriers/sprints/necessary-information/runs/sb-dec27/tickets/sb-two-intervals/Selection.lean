import Timing

/-!
Loading, trailing table reads and selection by the final address pairs.
The proof tracks the individual table and address wires through the end.
-/

namespace TwoScan
open AdaptiveScan (Wire pos equal half)
open Label

def slice (z : Wire → Bool) (p d : Nat) : Word :=
  fun u => if u < d then z (.v (p+u)) else false

theorem append (z : Wire → Bool) (p d : Nat) :
    put (slice z p d) d (z (.v (p+d))) = slice z p (d+1) := by
  funext u
  by_cases he : u=d
  · simp [he,put,slice]
  · simp [put,slice,he,show (u < d+1) = (u < d) by apply propext; omega]

namespace Layout
variable (L : Layout) (z : Wire → Bool)

def saved (k : Nat) := slice z (pos L.n z k) (2^(L.n-k))

theorem loaded :
    ∃ r ≤ 1, L.Path z (2*L.m+(pos L.n z L.m + L.B))
      (keep (L.saved z L.m) (equal z L.m) none) L.m L.m (pos L.n z L.m+L.B) true r := by
  let p := pos L.n z L.m
  obtain ⟨s,last,r,small,path,firstGate⟩ := L.begin_load z
  have loading (d : Nat) (hd : d < L.B) :
      ∃ q openRun, L.Path z (2*L.m+(p+d)) q L.m L.m (p+d) openRun r ∧
        L.gate (2*L.m+(p+d)) q = (.v (p+d),L.collect d (slice z p d) (equal z L.m)) := by
    induction d with
    | zero =>
      have empty : slice z p 0 = (fun _ => false) := by funext u; simp [slice]
      exact ⟨s,last,path,by rw [empty]; exact firstGate⟩
    | succ d ih =>
      obtain ⟨q,prev,step,read⟩ := ih (by omega)
      have next := Path.cell step read
      rw [collect,if_neg (Nat.ne_of_lt hd),append] at next
      exact ⟨_,true,next,by simp only [gate,Nat.add_sub_cancel_left]⟩
  have posB := L.size_pos
  obtain ⟨q,prev,step,read⟩ := loading (L.B-1) (by omega)
  have next := Path.cell step read
  have size : L.B-1+1 = L.B := by omega
  rw [collect,if_pos size,append,size] at next
  rw [show 2*L.m+(p+(L.B-1))+1 = 2*L.m+(p+L.B) by omega,
    show p+(L.B-1)+1=p+L.B by omega] at next
  exact ⟨r,small,next⟩

theorem table_done :
    ∃ r ≤ 1, L.Path z (2*L.m+2^L.n)
      (keep (L.saved z L.m) (equal z L.m) none) L.m L.m (2^L.n) true r := by
  obtain ⟨r,small,path⟩ := L.loaded z
  let endAt := pos L.n z L.m+L.B
  have fits : endAt ≤ 2^L.n := (AdaptiveScan.block L.n z L.m L.inside).2
  have rest (d : Nat) (hd : endAt+d ≤ 2^L.n) :
      L.Path z (2*L.m+(endAt+d)) (keep (L.saved z L.m) (equal z L.m) none)
        L.m L.m (endAt+d) true r := by
    induction d with
    | zero => exact path
    | succ d ih =>
      exact Path.cell (f := fun _ => keep (L.saved z L.m) (equal z L.m) none)
        (ih (by omega)) (by simp [gate,Nat.add_sub_cancel_left,show 2*L.m+(endAt+d) < 2*L.m+2^L.n by omega])
  have done := rest (2^L.n-endAt) (by omega)
  rw [Nat.add_sub_of_le fits] at done
  exact ⟨r,small,done⟩

theorem halve {k : Nat} (hk : k < L.n) :
    select (L.saved z k) (z (.i k)) (half L.n k) = L.saved z (k+1) := by
  funext u
  simp only [select,saved,slice,pos,AdaptiveScan.scale hk]
  change _ = if u < half L.n k then _ else _
  by_cases h : u < half L.n k
  · have lt : (z (.i k)).toNat * half L.n k + u < 2 * half L.n k := by
      cases z (.i k) <;> simp <;> omega
    simp only [if_pos h,if_pos lt,Nat.add_assoc]
  · simp only [if_neg h]

def after (k : Nat) : Prop :=
  ∃ last r, r + Bool.toNat last ≤ 2 ∧
    L.Path z (2*k+2^L.n) (keep (L.saved z k) (equal z k) none) k k (2^L.n) last r

theorem suffix (d : Nat) (hd : L.m+d ≤ L.n) : L.after z (L.m+d) := by
  induction d with
  | zero =>
    obtain ⟨r,small,path⟩ := L.table_done z
    exact ⟨true,r,by simp; omega,path⟩
  | succ d ih =>
    let k := L.m + d
    obtain ⟨last,r,cap,path⟩ := ih (by omega)
    have hk : k < L.n := hd
    have t : 2*L.m+2^L.n ≤ 2*k+2^L.n := by unfold k; omega
    change L.Path z (2*k+2^L.n) (keep (L.saved z k) (equal z k) none) k k (2^L.n) last r at path
    have bit := Path.addr
      (f := fun v => keep (select (L.saved z k) v (half L.n k)) (equal z k) (some v))
      path (by simp only [gate,if_neg (Nat.not_lt_of_ge t),Nat.add_sub_cancel,
        show (2*k)/2=k by omega])
    simp only [L.halve z hk] at bit
    have mate := Path.other
      (f := fun v => keep (L.saved z (k+1)) (equal z k && (v == z (.i k))) none)
      bit (by simp only [gate,show (2*k+2^L.n+1-2^L.n)/2=k by omega])
    rw [Nat.add_succ]
    refine ⟨false,r+last.toNat,?_,?_⟩
    · exact cap
    · rw [show 2*(L.m+d+1)+2^L.n=2*(L.m+d)+2^L.n+1+1 by omega]
      exact mate

theorem complete :
    ∃ w e last r, r + Bool.toNat last ≤ 2 ∧
      L.Path z (2*L.n+2^L.n) (keep w e none) L.n L.n (2^L.n) last r ∧
      ((e && w 0) = true ↔
        (∀ j < L.n, z (.x j) = z (.i j)) ∧ z (.v (pos L.n z L.n)) = true) := by
  have path := L.suffix z (L.n-L.m) (by have := L.inside; omega)
  rw [Nat.add_sub_of_le L.inside] at path
  obtain ⟨last,r,small,done⟩ := path
  exact ⟨_,_,last,r,small,done,by simp [saved,slice,AdaptiveScan.compares]⟩

#print axioms complete
end Layout
end TwoScan
