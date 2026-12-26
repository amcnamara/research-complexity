import Std

/-! Projection in the actual-guard reduction. Tags are 14-bit sets.
    Site and query constants are checked again from the graph in guard.py.
    Size accounting and the graph interpretation are hand arguments. -/
namespace Guard

abbrev Tags := BitVec 14
structure Edge where
  i : Nat
  j : Nat
  site : Tags
  deriving DecidableEq

def pos : List Edge := [⟨0,1,804⟩, ⟨2,3,1042⟩, ⟨4,0,2344⟩, ⟨5,6,4225⟩, ⟨7,8,8257⟩]
def neg : List Edge := [⟨1,2,1846⟩, ⟨3,4,3386⟩, ⟨0,5,7085⟩, ⟨6,7,12481⟩, ⟨8,0,11117⟩]
def query (i : Nat) : Tags :=
  [2860, 804, 1042, 1042, 2344, 4225, 4225, 8257, 8257].getD i 0

def incl (s t : Tags) : Bool := (s &&& t) == s
def bit (i : Nat) : Tags := 1 <<< i
def low (t : Tags) := pos.any (fun e => incl e.site t)
def high (t : Tags) := pos.any (fun e => incl (e.site ||| bit e.i ||| bit e.j) t)

def move (e : Edge) (t : Tags) (u v : Bool) : Tags :=
  (t &&& ~~~(bit e.i ||| bit e.j)) |||
    (if u then 0 else bit e.i) ||| (if v then 0 else bit e.j)

def plusCheck (e : Edge) :=
  low e.site && !high e.site && incl e.site (query e.i) &&
  incl e.site (query e.j) && high (move e e.site false false)

def minusCheck (e : Edge) :=
  low e.site && !high e.site && incl (query e.i) e.site &&
  incl (query e.j) e.site && !low (move e e.site true true) &&
  !high (move e e.site true true)

set_option maxRecDepth 4096 in
theorem plus : pos.all plusCheck = true := by decide
set_option maxRecDepth 4096 in
theorem minus : neg.all minusCheck = true := by decide

def accept (b : Nat → Bool) := pos.all (fun e => b e.i || b e.j)
def avoid (b : Nat → Bool) := neg.all (fun e => !(b e.i && b e.j))

theorem cycles (b : Nat → Bool) (yes : accept b) (no : avoid b) : False := by
  simp [accept, avoid, pos, neg] at yes no
  cases h : b 0 <;> simp_all

variable {X : Type}
abbrev Signals (X : Type) := X → Tags → Nat → Bool
def ordered (s : Signals X) :=
  ∀ x t v, incl t v → ∀ i, s x t i → s x v i
def guard (g : X → Prop) (x : X) (t : Tags) := high t ∨ (g x ∧ low t)
def pivot (a d : X → Prop) (x : X) (t : Tags) := ¬a x ∧ d x ∧ low t ∧ ¬high t
def pass (a d g : X → Prop) (s : Signals X) :=
  ∀ x t e, e ∈ pos ++ neg → pivot a d x t →
    (guard g x t ↔ guard g x (move e t (s x t e.i) (s x t e.j)))
def sitePass (a d g : X → Prop) (s : Signals X) :=
  ∀ x e, e ∈ pos ++ neg → pivot a d x e.site →
    (guard g x e.site ↔ guard g x (move e e.site (s x e.site e.i) (s x e.site e.j)))

theorem sitesOfPass (a d g : X → Prop) (s : Signals X) (ok : pass a d g s) :
    sitePass a d g s := fun x e => ok x e.site e

def readAt (s : Signals X) (x : X) (i : Nat) := s x (query i) i

theorem projection (a d g : X → Prop) (s : Signals X) (hs : ordered s)
    (ok : sitePass a d g s) (x : X) (ax : ¬a x) (dx : d x) :
    accept (readAt s x) ↔ ¬g x := by
  constructor
  · intro yes gx
    apply cycles (readAt s x) yes
    apply List.all_eq_true.mpr
    intro e mem
    have h := List.all_eq_true.mp minus e mem
    simp only [minusCheck, Bool.and_eq_true, Bool.not_eq_true'] at h
    obtain ⟨⟨⟨⟨⟨lo, hi⟩, qi⟩, qj⟩, badL⟩, badH⟩ := h
    have keep := (ok x e (List.mem_append_right _ mem)
      ⟨ax, dx, lo, by simp [hi]⟩).mp (.inr ⟨gx, lo⟩)
    simp only [Bool.not_eq_true', Bool.and_eq_false_imp]
    intro bi
    cases bj : readAt s x e.j
    · rfl
    · rw [hs x _ _ qi e.i bi, hs x _ _ qj e.j bj] at keep
      simp [guard, badL, badH] at keep
  · intro no
    apply List.all_eq_true.mpr
    intro e mem
    have h := List.all_eq_true.mp plus e mem
    simp only [plusCheck, Bool.and_eq_true, Bool.not_eq_true'] at h
    obtain ⟨⟨⟨⟨lo, hi⟩, qi⟩, qj⟩, bad⟩ := h
    have keep := (ok x e (List.mem_append_left _ mem)
      ⟨ax, dx, lo, by simp [hi]⟩).mpr
    rw [Bool.or_eq_true]
    cases vi : s x e.site e.i
    · cases vj : s x e.site e.j
      · rw [vi, vj] at keep
        have contra := keep (.inl bad)
        simp [guard, hi, no] at contra
      · exact .inr (hs x _ _ qj e.j vj)
    · exact .inl (hs x _ _ qi e.i vi)

#print axioms plus
#print axioms minus
#print axioms cycles
#print axioms projection

def continuation (a d : X → Prop) (x : X) (t : Tags) (z : Prop) :=
  a x ∨ high t ∨ (d x ∧ low t ∧ z)

theorem source (a d g : X → Prop) (x : X) (t : Tags) :
    continuation a d x t (¬ guard g x t) ↔
      a x ∨ high t ∨ ((a x ∨ (d x ∧ ¬g x)) ∧ low t) := by
  by_cases h : high t
  · simp [continuation, h]
  by_cases b : a x
  · simp [continuation, b]
  by_cases l : low t <;> simp [continuation, guard, h, b, l]

theorem pivotal (a d : X → Prop) (x : X) (t : Tags) :
    (¬ continuation a d x t False ∧ continuation a d x t True) ↔ pivot a d x t := by
  by_cases h : high t
  · simp [continuation, pivot, h]
  by_cases b : a x <;> simp [continuation, pivot, h, b]

theorem increasing (s : Signals X) (x y : X)
    (h : ∀ t i, s x t i → s y t i) :
    accept (readAt s x) → accept (readAt s y) := by
  intro ok
  apply List.all_eq_true.mpr
  intro e mem
  have one := List.all_eq_true.mp ok e mem
  rw [Bool.or_eq_true] at one ⊢
  exact one.imp (h _ _) (h _ _)

#print axioms source
#print axioms pivotal
#print axioms increasing

end Guard
