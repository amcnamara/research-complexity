import Pairs

/-!
Adaptive exact implementation. The query and successors depend only on
layout, time and label. Counters in the Path relation are proof indices.
Words are padded by zero. Only the first d bits of a loading word and
the first B bits of a saved word may be nonzero.
-/

namespace TwoScan
open AdaptiveScan (Wire pos equal half)
open Grouped (digit)

structure Layout where
  n : Nat
  a : Nat
  m : Nat
  positive : 0 < a
  grows : a < m
  inside : m ≤ n

abbrev Word := Nat → Bool

def Fits (w : Word) (d : Nat) : Prop := ∀ u, d ≤ u → w u = false

def put (w : Word) (d : Nat) (v : Bool) : Word :=
  fun u => if u = d then v else w u

def select (w : Word) (b : Bool) (size : Nat) : Word :=
  fun u => if u < size then w (b.toNat*size+u) else false

inductive Label where
  | pair (g : Bool) (d j : Nat) (e : Bool) (pending : Option Bool)
  | wait (g : Bool) (j : Nat) (e : Bool)
  | load (d : Nat) (w : Word) (e : Bool)
  | keep (w : Word) (e : Bool) (pending : Option Bool)

open Label

namespace Layout
variable (L : Layout)

def first (g : Bool) := if g then L.a else 0
def stop (g : Bool) := if g then L.m else L.a
def bits (g : Bool) := L.stop g - L.first g
def span (g : Bool) := 2^(L.n - L.first g)
def unit (g : Bool) := 2^(L.n - L.stop g)
def B := 2^(L.n-L.m)

theorem bounds (g : Bool) : L.first g < L.stop g ∧ L.stop g ≤ L.n := by
  have := L.positive
  have := L.grows
  have := L.inside
  cases g <;> simp [first,stop] <;> omega

theorem parts (g : Bool) : L.first g + L.bits g = L.stop g := by
  have := L.bounds g
  unfold bits
  omega

def collect (d : Nat) (w : Word) (e : Bool) (v : Bool) : Label :=
  if d+1 = L.B then keep (put w d v) e none else load (d+1) (put w d v) e

def gate (t : Nat) : Label → Wire × (Bool → Label)
  | pair g d j e none => (.i (L.first g+d), fun v => pair g d j e (some v))
  | pair g d j e (some b) =>
    (.x (L.first g+d), fun v =>
      let f := e && (v == b)
      let r := 2*j+b.toNat
      if d+1 = L.bits g then wait g r f else pair g (d+1) r f none)
  | wait g j e =>
    let z := t-2*L.stop g
    if z % L.span g = j*L.unit g then
      if g then (.v z, L.collect 0 (fun _ => false) e)
      else (.i L.a, fun v => pair true 0 0 e (some v))
    else (.v z, fun _ => wait g j e)
  | load d w e => (.v (t-2*L.m), L.collect d w e)
  | keep w e none =>
    if t < 2*L.m+2^L.n then (.v (t-2*L.m), fun _ => keep w e none)
    else
      let k := (t-2^L.n)/2
      (.i k, fun v => keep (select w v (half L.n k)) e (some v))
  | keep w e (some b) =>
    (.x ((t-2^L.n)/2), fun v => keep w (e && (v == b)) none)

def legal : Label → Prop
  | pair g d j _ _ => d < L.bits g ∧ j < 2^d
  | wait g j _ => j < 2^L.bits g
  | load d w _ => d < L.B ∧ Fits w d
  | keep w _ _ => Fits w L.B

theorem size_pos : 0 < L.B := Nat.pow_pos (by decide)

theorem initial : L.legal (pair false 0 0 true none) := by
  have := L.bounds false
  exact ⟨by unfold bits; omega,by decide⟩

theorem collect_ok {d w} (e v : Bool) (h : d < L.B) (f : Fits w d) :
    L.legal (L.collect d w e v) := by
  have fit : Fits (put w d v) (d+1) := by
    intro u hu
    simp only [put,if_neg (show u ≠ d by omega),f u (by omega)]
  unfold collect
  split
  · rename_i done
    rw [done] at fit
    exact fit
  · exact ⟨by omega,fit⟩

theorem legal_step {s : Label} (t : Nat) (v : Bool) (h : L.legal s) :
    L.legal ((L.gate t s).2 v) := by
  cases s with
  | pair g d j e p =>
    cases p with
    | none => exact h
    | some b =>
      obtain ⟨small,lt⟩ := h
      have next : 2*j+b.toNat < 2^(d+1) := by
        rw [Nat.pow_succ]
        cases b <;> simp <;> omega
      simp only [gate]
      split
      · rename_i done
        rwa [done] at next
      · exact ⟨by omega,next⟩
  | wait g j e =>
    simp only [gate]
    split
    · split
      · exact L.collect_ok e v L.size_pos (fun _ _ => rfl)
      · have := L.bounds true
        exact ⟨by unfold bits; omega,by decide⟩
    · exact h
  | load d w e => exact L.collect_ok e v h.1 h.2
  | keep w e p =>
    cases p with
    | some b => exact h
    | none =>
      simp only [gate]
      split
      · exact h
      · rename_i last
        intro u hu
        have le : half L.n ((t-2^L.n)/2) ≤ L.B :=
          Nat.pow_le_pow_right (by decide) (by omega)
        exact if_neg (by omega)

variable (z : Wire → Bool)

/-- Last indicates an open table run and r counts the completed ones. -/
inductive Path : Nat → Label → Nat → Nat → Nat → Bool → Nat → Prop where
  | start : Path 0 (pair false 0 0 true none) 0 0 0 false 0
  | addr {t s i x j last r f} (p : Path t s i x j last r)
      (h : L.gate t s = (.i i,f)) :
      Path (t+1) (f (z (.i i))) (i+1) x j false (r+last.toNat)
  | other {t s i x j r f} (p : Path t s i x j false r)
      (h : L.gate t s = (.x x,f)) :
      Path (t+1) (f (z (.x x))) i (x+1) j false r
  | cell {t s i x j last r f} (p : Path t s i x j last r)
      (h : L.gate t s = (.v j,f)) :
      Path (t+1) (f (z (.v j))) i x (j+1) true r

#print axioms legal_step
end Layout
end TwoScan
