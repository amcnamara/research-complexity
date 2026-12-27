import Balanced
import Cap

/-!
Prefix the exact scan at eda226422d428139976991bdf2aaa2f9cef40f40 by
ignored reads of i[0]. The gate sees absolute time and one old label.
The trace counts extra probes, the three fresh wire prefixes, whether
the last gate was a table gate, and the number of closed table runs.
-/

namespace CappedReread
open AdaptiveScan (Wire pos)
open Grouped (Label Layout balanced)
open Grouped.Label

def extra (n : ℕ) := n^2-2*n

def initial : Label := pair 0 0 0 true none

variable (L : Layout) (z : Wire → Bool)

def gate (t : ℕ) (s : Label) : Wire × (Bool → Label) :=
  if t < extra L.n then (.i 0,fun _ => s) else L.gate (t-extra L.n) s

def state : ℕ → Label
  | 0 => initial
  | t+1 =>
    let step := gate L t (state t)
    step.2 (z step.1)

inductive Trace : ℕ → Label → ℕ → ℕ → ℕ → ℕ → Bool → ℕ → Prop where
  | start : Trace 0 initial 0 0 0 0 false 0
  | ignore {t s p f} (pre : Trace t s p 0 0 0 false 0)
      (h : gate L t s = (.i 0,f)) :
      Trace (t+1) (f (z (.i 0))) (p+1) 0 0 0 false 0
  | addr {t s p i x j last r f} (pre : Trace t s p i x j last r)
      (h : gate L t s = (.i i,f)) :
      Trace (t+1) (f (z (.i i))) p (i+1) x j false (r+last.toNat)
  | other {t s p i x j r f} (pre : Trace t s p i x j false r)
      (h : gate L t s = (.x x,f)) :
      Trace (t+1) (f (z (.x x))) p i (x+1) j false r
  | cell {t s p i x j last r f} (pre : Trace t s p i x j last r)
      (h : gate L t s = (.v j,f)) :
      Trace (t+1) (f (z (.v j))) p i x (j+1) true r

theorem follows {t s p i x j last r} (h : Trace L z t s p i x j last r) : state L z t = s := by
  induction h with
  | start => rfl
  | ignore _ e ih | addr _ e ih | other _ e ih | cell _ e ih => simp [state,ih,e]

theorem begin_scan {t : ℕ} (le : t ≤ extra L.n) : Trace L z t initial t 0 0 0 false 0 := by
  induction t with
  | zero => exact .start
  | succ t ih =>
    exact Trace.ignore (f := fun _ => initial) (ih (by omega))
      (by rw [gate,if_pos (show t < extra L.n from le)])

theorem shift {t s i x j last r} (h : L.Path z t s i x j last r) :
    Trace L z (extra L.n+t) s (extra L.n) i x j last r := by
  have translate (t : ℕ) (s : Label) : gate L (extra L.n+t) s = L.gate t s := by
    simp [gate,Nat.add_sub_cancel_left]
  induction h with
  | start => exact begin_scan L z le_rfl
  | addr _ e ih => exact Trace.addr ih ((translate _ _).trans e)
  | other _ e ih => exact Trace.other ih ((translate _ _).trans e)
  | cell _ e ih => exact Trace.cell ih ((translate _ _).trans e)

theorem same (t : ℕ) : state L z t = L.state z (t-extra L.n) := by
  induction t with
  | zero => rw [Nat.zero_sub]; rfl
  | succ t ih =>
    by_cases h : t < extra L.n
    · rw [state,gate,if_pos h,ih,show t-extra L.n = 0 by omega,
        show t+1-extra L.n = 0 by omega]
    · rw [state,gate,if_neg h,ih,show t+1-extra L.n=t-extra L.n+1 by omega]
      rfl

def layout (n : ℕ) (hn : 2 ≤ n) := balanced n (cap n) (cap_pos hn) (cap_le hn) (covers hn)

theorem upper (n : ℕ) (hn : 2 ≤ n) :
    let L := layout n hn
    extra n + n + n = n^2 ∧
    ∀ z : Wire → Bool,
      let out := if ∀ j < n, z (.x j) = z (.i j) then z (.v (pos n z n)) else false
      (∃ r, r+1 ≤ cap n ∧
        Trace L z (n^2+2^n) (saved out) (extra n) n n (2^n) true r) ∧
      state L z (n^2+2^n) = saved out ∧
      (∀ t, L.code (state L z t) < 16*n*cap n) ∧
      (∀ y t u, L.code (state L z t) = L.code (state L y u) → state L z t = state L y u) := by
  intro L
  have budget : extra n + n + n = n^2 := by
    have le := Nat.mul_le_mul_right n hn
    rw [← Nat.pow_two] at le
    unfold extra
    omega
  refine ⟨budget,fun z => ?_⟩
  obtain ⟨⟨r,small,path⟩,_,cost,unique⟩ :=
    Grouped.scan (cap_pos hn) (cap_le hn) (covers hn) z
  have full := shift L z path
  rw [show extra L.n+(2*n+2^n) = n^2+2^n by change extra n + _ = _; omega] at full
  refine ⟨⟨r,small,full⟩,follows L z full,?_,?_⟩
  · intro t
    rw [same]
    exact cost _
  · intro y t u
    rw [same,same]
    exact unique y _ _

#print axioms upper
end CappedReread
