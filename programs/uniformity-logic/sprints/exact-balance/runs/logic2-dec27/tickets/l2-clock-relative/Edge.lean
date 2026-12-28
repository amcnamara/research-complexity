import Std

/-! The no-return automaton for the left outer column. The sign changes the
    digit on its right by the negative of that sign. Carries are in 0..3. -/
namespace Outer
inductive Mode | D | N
open Mode
def p : Mode → Int | D => 2 | N => 1
def q : Mode → Int | D => 1 | N => 3

abbrev State := Int × Bool × Bool
def within (b : Int) : Bool := decide (0 ≤ b ∧ b ≤ 3)
def digit (u : Int) : Bool := decide (1 ≤ u ∧ u ≤ 6)

-- Negative and positive excursions, respectively.
def returns (s : State) (d : Mode) (c : Int) : Bool :=
  (s.2.1 && within (c-p d)) || (s.2.2 && within (c+p d))

def advance (s : State) (d : Mode) (c v : Int) : State :=
  (v, digit (v+1) && (within (c+q d) || (s.2.1 && within (c-p d+q d))),
      digit (v-1) && (within (c-q d) || (s.2.2 && within (c+p d-q d))))

def live (s : State) (d : Mode) (c v : Int) : Bool :=
  within (c+p d*s.1-q d*v) && !returns s d c

inductive Frozen : State → List Mode → Prop
  | nil (s : State) : Frozen s []
  | cons {s d c v ds} : within c → digit v → live s d c v →
      Frozen (advance s d c v) ds → Frozen s (d :: ds)

def digits : List Int := [1,2,3,4,5,6]
def carries : List Int := [0,1,2,3]

theorem coverV {u} (h : digit u) : u ∈ digits := by
  simp [digit] at h
  simp [digits]; omega

theorem coverC {u} (h : within u) : u ∈ carries := by
  simp [within] at h
  simp [carries]; omega

def covers (a : List State) (d : Mode) (b : List State) : Bool :=
  a.all fun s => carries.all fun c => digits.all fun v =>
    !(live s d c v) || b.contains (advance s d c v)

def checks (a : List State) : List Mode → List (List State) → Bool
  | [], [] => a.isEmpty
  | d :: ds, b :: bs => covers a d b && checks b ds bs
  | _, _ => false

theorem sound {s ds} (path : Frozen s ds) {a : List State} (ha : s ∈ a)
    (rest : List (List State)) (ok : checks a ds rest) : False := by
  induction path generalizing a rest with
  | nil =>
    cases rest <;> cases a <;> simp [checks] at ok ha
  | @cons s d c v ds hc hv valid path ih =>
    cases rest with
    | nil => simp [checks] at ok
    | cons b tail =>
      simp only [checks, Bool.and_eq_true] at ok
      have gate := ok.1
      simp only [covers, List.all_eq_true] at gate
      have next := gate _ ha c (coverC hc) v (coverV hv)
      simp [valid] at next
      exact ih next tail ok.2

def init := digits.map (fun u => (u, false, false))

theorem blocked {u} (h : digit u) {ds} (layers : List (List State))
    (cert : checks init ds layers) : ¬ Frozen (u, false, false) ds := by
  intro f
  exact sound f (a := init) (List.mem_map.mpr ⟨u, coverV h, rfl⟩) layers cert

-- Upper sets of states at successive depths. Each inclusion is checked.
private def z1 : State := (1, false, false)
private def m1 : State := (1, true, false)
private def p1 : State := (1, false, true)
private def b1 : State := (1, true, true)
private def z2 : State := (2, false, false)
private def m2 : State := (2, true, false)
private def p2 : State := (2, false, true)
private def b2 : State := (2, true, true)
private def z3 : State := (3, false, false)
private def m3 : State := (3, true, false)
private def p3 : State := (3, false, true)
private def b3 : State := (3, true, true)
private def z4 : State := (4, false, false)
private def m4 : State := (4, true, false)
private def p4 : State := (4, false, true)
private def b4 : State := (4, true, true)
private def z5 : State := (5, false, false)
private def m5 : State := (5, true, false)
private def p5 : State := (5, false, true)
private def b5 : State := (5, true, true)
private def z6 : State := (6, false, false)
private def m6 : State := (6, true, false)
private def p6 : State := (6, false, true)
private def b6 : State := (6, true, true)
private def level0 : List State := [m1, m2, b2, p2, m3, b3, p3, m4, b4, p4, m5, b5, p5, z6, p6]
private def level1 : List State := [m1, m2, b2, m3, b3, m4, b4, p4, m5, b5, p5, z6, p6]
private def level2 : List State := [m1, z2, m2, p2, p3]
private def level3 : List State := [m1, m2, b2, m3, b3, m4, b4, p4, b5, p5, p6]
private def level4 : List State := [m1, p2, p3]
private def level5 : List State := [m1, m2, b2, b3, b4, p4, b5, p5, p6]
private def level6 : List State := [m1, m2, b2, m3, b3, m4, b4, b5]
private def level7 : List State := [m1]
private def level8 : List State := [m1, m2, b2, b3]
private def level9 : List State := []

set_option maxHeartbeats 3000000 in
theorem blockDDNDNDDNDN (u : Int) (h : digit u) :
    ¬ Frozen (u, false, false) [D, D, N, D, N, D, D, N, D, N] := by
  apply blocked h [level0, level1, level2, level3, level4, level5, level6, level7, level8, level9]
  decide +kernel

private def level10 : List State := [z1, m1, z2, m2, p2, p3]
private def level11 : List State := [m1, m2, b2, p2, m3, b3, p3, m4, b4, p4, b5, p5, p6]
private def level12 : List State := [z1, m1, p2, p3]
private def level13 : List State := [m1, m2, b2, p2, b3, p3, b4, p4, b5, p5, p6]
private def level14 : List State := [p2, p3]
private def level15 : List State := [b3, b4, p4, b5, p5, p6]

set_option maxHeartbeats 3000000 in
theorem blockNDNDDNDNDD (u : Int) (h : digit u) :
    ¬ Frozen (u, false, false) [N, D, N, D, D, N, D, N, D, D] := by
  apply blocked h [level10, level11, level12, level13, level3, level4, level5, level14, level15, level9]
  decide +kernel


set_option maxHeartbeats 3000000 in
theorem blockNDNDDNDDNDN (u : Int) (h : digit u) :
    ¬ Frozen (u, false, false) [N, D, N, D, D, N, D, D, N, D, N] := by
  apply blocked h [level10, level11, level12, level13, level3, level4, level5, level6, level7, level8, level9]
  decide +kernel

#print axioms blockDDNDNDDNDN
#print axioms blockNDNDDNDNDD
#print axioms blockNDNDDNDDNDN
end Outer
