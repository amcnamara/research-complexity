import Std

namespace AddressProbe
abbrev Word (n : Nat) := Fin n → Bool

structure Node (n : Nat) where
  bit : Bool
  h : Bool
  t : Bool
  data : Word n

variable {n : Nat}
def zero (n : Nat) : Node n := ⟨false, false, false, fun _ => false⟩
def mid (x : Word n) : Node n := ⟨false, true, false, x⟩
def site (b : Bool) (u : Word n) : Node n := ⟨b, false, true, u⟩

variable (b : Bool) (u x y : Word n) (π : Fin n → Fin n)

def shift (π : Fin n → Fin n) (x : Word n) : Word n := fun i => x (π i)
def dst : Node n := site b (fun i => (x (π i) ^^ y i) ^^ u i)

def s (v : Node n) : Node n :=
  ⟨b && v.h, !v.h, v.h, fun i =>
      if v.h then (v.data (π i) ^^ y i) ^^ u i else x i⟩
def p (x : Word n) (v : Node n) : Node n :=
  ⟨false, v.t, false, fun i => v.t && x i⟩

def edge (v w : Node n) : Prop := s b u x y π v = w ∧ p x w = v

theorem start : p x (zero n) = zero n ∧ s b u x y π (zero n) = mid x ∧
    mid x ≠ zero n ∧ p x (mid x) = zero n := by
  simp [s, p, zero, mid]

theorem edges (v w : Node n) :
    edge b u x y π v w ↔
      (v = zero n ∧ w = mid x) ∨ (v = mid x ∧ w = dst b u x y π) := by
  constructor
  · rintro ⟨rfl, e⟩
    cases h : v.h
    · have hv : zero n = v := by simpa [s, p, h, zero] using e
      exact Or.inl ⟨hv.symm, by rw [← hv]; simp [s, zero, mid]⟩
    · have hv : mid x = v := by simpa [s, p, h, mid] using e
      exact Or.inr ⟨hv.symm, by rw [← hv]; simp [s, mid, dst, site]⟩
  · rintro (⟨rfl,rfl⟩ | ⟨rfl,rfl⟩) <;> simp [edge, s, p, zero, mid, dst, site]

def hasIn (v : Node n) := ∃ w, edge b u x y π w v
def hasOut (v : Node n) := ∃ w, edge b u x y π v w

theorem incoming (v : Node n) :
    hasIn b u x y π v ↔ v = mid x ∨ v = dst b u x y π := by
  simp [hasIn, edges, exists_or]

theorem outgoing (v : Node n) :
    hasOut b u x y π v ↔ v = zero n ∨ v = mid x := by
  simp [hasOut, edges, exists_or]

def sink (v : Node n) := hasIn b u x y π v ∧ ¬ hasOut b u x y π v
def source (v : Node n) := hasOut b u x y π v ∧ ¬ hasIn b u x y π v

theorem signed (v : Node n) :
    (sink b u x y π v ↔ v = dst b u x y π) ∧
    (source b u x y π v ↔ v = zero n) := by
  have z : zero n ≠ mid x := by simp [zero, mid]
  have r : zero n ≠ dst b u x y π := by simp [zero, dst, site]
  have l : mid x ≠ dst b u x y π := by simp [mid, dst, site]
  simp only [source, sink, outgoing, incoming]
  by_cases h : v = zero n
  · simp [h, z, r]
  by_cases k : v = mid x
  · simp [k, l, Ne.symm z]
  simp [h, k]

private theorem literal (a b c : Bool) : c = ((a ^^ b) ^^ c) ↔ a = b := by
  cases a <;> cases b <;> cases c <;> decide

theorem probe : sink b u x y π (site b u) ↔ shift π x = y := by
  rw [(signed b u x y π _).1]
  simp only [dst, site, Node.mk.injEq, funext_iff, literal, shift, true_and, eq_self]

def flip (x : Word n) (j : Fin n) : Word n :=
  fun k => if k = j then !(x k) else x k

theorem mismatch (i : Fin n) :
    ¬ sink b u (flip x (π i)) (shift π x) π (site b u) := by
  rw [probe]
  intro e
  have diff := congrFun e i
  simp [shift, flip] at diff

#print axioms start
#print axioms edges
#print axioms signed
#print axioms probe
#print axioms mismatch
end AddressProbe
