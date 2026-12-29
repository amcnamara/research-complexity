import Std
import Std.Tactic.BVDecide.LRAT.Checker
import Std.Tactic.BVDecide.LRAT.Parser

/- The index t represents normalized time 1 + time t.
   Its entries are coefficients of (h,m,n,p,q), in that order. -/
namespace Simultaneous.Window
open Std.Sat Std.Tactic.BVDecide

abbrev Point := Int × Int × Int × Int × Int
def origin : Point := (0,0,0,0,0)
def h : Point := (1,0,0,0,0)
def m : Point := (0,1,0,0,0)
def n : Point := (0,0,1,0,0)
def p : Point := (0,0,0,1,0)
def q : Point := (0,0,0,0,1)

def add (x y : Point) : Point :=
  (x.1+y.1, x.2.1+y.2.1, x.2.2.1+y.2.2.1, x.2.2.2.1+y.2.2.2.1, x.2.2.2.2+y.2.2.2.2)
def opp (x : Point) : Point := (-x.1,-x.2.1,-x.2.2.1,-x.2.2.2.1,-x.2.2.2.2)
def size (x : Point) :=
  x.1.natAbs + x.2.1.natAbs + x.2.2.1.natAbs + x.2.2.2.1.natAbs + x.2.2.2.2.natAbs

inductive Side where | U | V
  deriving DecidableEq, Inhabited, Hashable
open Side
abbrev Input := Side × Bool  -- true denotes a positive literal

structure Case where
  second : Input           -- backward AND with positive V as first literal
  start : Side
  direct : Side
  left : Input
  right : Input
  disj : Bool              -- starting OR instead of AND

-- The two lists are supplied as explicit hypotheses in History.
def positive (c : Case) : List Point :=
  [h,m,n,p,q,add q (opp p)] ++
  (if c.direct = U then [add p (opp h)] else []) ++
  (if c.left = c.right then [add n (opp m)] else [])

def apart (c : Case) : List Point :=
  (if c.left.1 = c.right.1 ∧ c.left ≠ c.right then [add n (opp m)] else []) ++
  (if c.second = (V,true) ∧ c.start = U ∧ c.direct = V ∧ c.disj ∧
      c.left = (U,false) ∧ c.right = (V,false) then [add (add q (opp p)) (opp h)] else []) ++
  (if c.second = (V,true) ∧ c.start = V ∧ c.disj ∧ c.left = (U,true) ∧
      c.right = (V,false) then [add (add q (opp p)) (opp n)] else []) ++
  (if c.second = (U,false) ∧ c.start = V ∧ c.direct = V ∧ c.disj ∧
      c.left = (U,true) ∧ c.right = (V,false) then [add h (opp n)] else [])

def readBit (bit : Side → Point → Bool) (x : Input) (t : Point) := bit x.1 t == x.2
def applyOp (disj a b : Bool) := if disj then a || b else a && b

structure History (c : Case) where
  time : Point → Int
  zero : time origin = 0
  sum : ∀ i j, time (add i j) = time i + time j
  neg : ∀ i, time (opp i) = -time i
  pos : ∀ i ∈ positive c, 0 < time i
  ne : ∀ i ∈ apart c, time i ≠ 0
  bit : Side → Point → Bool
  past : ∀ t, size t ≤ 7 → time t < 0 → bit U t = false ∧ bit V t = false
  backward : ∀ t, size t ≤ 6 →
    bit U t = (bit V (add t p) && readBit bit c.second (add t q))
  link : ∀ t, size t ≤ 6 →
    bit U t = (bit V t ^^ bit c.direct (add t (opp h)))
  forward : ∀ t, size t ≤ 6 →
    bit c.start t = (decide (0 ≤ time t) &&
      applyOp c.disj (readBit bit c.left (add t (opp m))) (readBit bit c.right (add t (opp n))))

abbrev Atom := Option Side × Point
abbrev Lit := Literal Atom
def flag (t : Point) : Atom := (none,t)
def signal (x : Side) (t : Point) : Atom := (some x,t)
def lit (x : Input) (t : Point) : Lit := (signal x.1 t, x.2)
def flip (l : Lit) : Lit := (l.1, !l.2)
def val (w : Atom → Bool) (l : Lit) := w l.1 == l.2

def History.value {c : Case} (H : History c) : Atom → Bool
  | (none,t) => decide (0 ≤ H.time t)
  | (some x,t) => H.bit x t

def gate (disj : Bool) (y : Atom) (a b : Lit) : CNF Atom :=
  if disj then
    [[(y,true), flip a], [(y,true), flip b], [(y,false),a,b]]
  else
    [[(y,false),a], [(y,false),b], [(y,true), flip a, flip b]]

def xorGate (y a b : Atom) : CNF Atom :=
  [[(y,false),(a,true),(b,true)],[(y,false),(a,false),(b,false)],
   [(y,true),(a,false),(b,true)],[(y,true),(a,true),(b,false)]]

def activeGate (s : Atom) (d : Bool) (y : Atom) (a b : Lit) : CNF Atom :=
  [(s,true),(y,false)] :: (gate d y a b).map fun clause => (s,false) :: clause

theorem gate_ok (w : Atom → Bool) (d : Bool) (y : Atom) (a b : Lit)
    (hy : w y = applyOp d (val w a) (val w b)) : (gate d y a b).eval w = true := by
  cases d <;> simp only [gate, flip, val, applyOp, CNF.eval_cons, CNF.eval_nil,
    CNF.Clause.eval_cons, CNF.Clause.eval_nil, Bool.false_eq_true, if_true, if_false] at * <;>
    bv_decide

theorem xor_ok (w : Atom → Bool) (y a b : Atom)
    (hy : w y = (w a ^^ w b)) : (xorGate y a b).eval w = true := by
  simp only [xorGate, CNF.eval_cons, CNF.eval_nil, CNF.Clause.eval_cons, CNF.Clause.eval_nil]
  bv_decide

theorem active_ok (w : Atom → Bool) (s : Atom) (d : Bool) (y : Atom) (a b : Lit)
    (hy : w y = (w s && applyOp d (val w a) (val w b))) :
    (activeGate s d y a b).eval w = true := by
  cases d <;> simp only [activeGate, gate, flip, val, applyOp, List.map_cons, List.map_nil,
    CNF.eval_cons, CNF.eval_nil, CNF.Clause.eval_cons, CNF.Clause.eval_nil, Bool.false_eq_true,
    if_true, if_false] at * <;> bv_decide

inductive Sample where
  | base
  | positive (x : Point)
  | apart (x : Point)
  | total (x : Point)
  | strict (x step : Point)
  | sum (x y : Point)
  | past (x : Point)
  | backward (x : Point)
  | link (x : Point)
  | forward (x : Point)

def clauses (c : Case) : Sample → CNF Atom
  | .base => [[(flag origin,true)]]
  | .positive x =>
    if x ∈ positive c then [[(flag (opp x),false)]] else []
  | .apart x =>
    if x ∈ apart c then [[(flag x,false),(flag (opp x),false)]] else []
  | .total x => [[(flag x,true),(flag (opp x),true)]]
  | .strict x j =>
    if j ∈ positive c then [[(flag x,false),(flag (opp (add x j)),false)]] else []
  | .sum x j =>
    let a := flag x
    let b := flag j
    let e := flag (add x j)
    let g := flag (opp j)
    [[(a,false),(b,false),(e,true)], [(a,true),(b,true),(e,false)],
     [(e,false),(g,false),(a,true)], [(e,true),(g,true),(a,false)]]
  | .past t =>
    if size t ≤ 7 then
      [[(flag t,true),(signal U t,false)], [(flag t,true),(signal V t,false)]]
    else []
  | .backward t =>
    if size t ≤ 6 then gate false (signal U t) (signal V (add t p),true)
      (lit c.second (add t q)) else []
  | .link t =>
    if size t ≤ 6 then xorGate (signal U t) (signal V t)
      (signal c.direct (add t (opp h))) else []
  | .forward t =>
    if size t ≤ 6 then activeGate (flag t) c.disj (signal c.start t)
      (lit c.left (add t (opp m))) (lit c.right (add t (opp n))) else []

theorem sample_ok {c : Case} (H : History c) (a : Sample) :
    (clauses c a).eval H.value = true := by
  cases a with
  | base => simp [clauses,flag,History.value,H.zero]
  | positive x =>
    by_cases h₁ : x ∈ positive c
    · have := H.pos x h₁
      simp [clauses,h₁,flag,History.value,H.neg]
      <;> omega
    · simp [clauses,h₁]
  | apart x =>
    by_cases h₁ : x ∈ apart c
    · have := H.ne x h₁
      simp [clauses,h₁,flag,History.value,H.neg]
      <;> omega
    · simp [clauses,h₁]
  | total x =>
    simp [clauses,flag,History.value,H.neg]
    <;> omega
  | strict x j =>
    by_cases h₁ : j ∈ positive c
    · have := H.pos j h₁
      simp [clauses,h₁,flag,History.value,H.neg,H.sum]
      <;> omega
    · simp [clauses,h₁]
  | sum x j =>
    simp [clauses,flag,History.value,H.neg,H.sum]
    <;> omega
  | past t =>
    by_cases h₁ : size t ≤ 7
    · by_cases h₂ : 0 ≤ H.time t
      · simp [clauses,h₁,flag,History.value,h₂]
      · obtain ⟨l,r⟩ := H.past t h₁ (by omega)
        simp [clauses,h₁,flag,signal,History.value,l,r]
    · simp [clauses,h₁]
  | backward t =>
    simp only [clauses]
    split
    · next h₁ =>
      apply gate_ok
      simpa [History.value,signal,applyOp,val,lit,readBit] using H.backward t h₁
    · rfl
  | link t =>
    simp only [clauses]
    split
    · next h₁ =>
      apply xor_ok
      exact H.link t h₁
    · rfl
  | forward t =>
    simp only [clauses]
    split
    · next h₁ =>
      apply active_ok
      exact H.forward t h₁
    · rfl

def formula (c : Case) (samples : List Sample) : CNF Atom := samples.flatMap (clauses c)

theorem formula_ok {c : Case} (H : History c) (samples : List Sample) :
    (formula c samples).eval H.value = true := by
  unfold formula
  induction samples with
  | nil => rfl
  | cons a tail ih => simp [List.flatMap_cons, sample_ok H, ih]

/- The numbering is checked by decoding the entire CNF. -/
structure Index where
  encode : Std.HashMap Atom Nat := {}
  decode : Array Atom := #[]

def Index.insert (k : Index) (x : Atom) : Index :=
  if k.encode.contains x then k
  else ⟨k.encode.insert x k.decode.size, k.decode.push x⟩

def number (f : CNF Atom) : CNF Nat × Array Atom :=
  let k : Index := f.foldl (fun acc row =>
    row.foldl (fun l x => l.insert x.1) acc) {}
  (f.relabel (fun x => k.encode.getD x 0), k.decode)

def decode (xs : Array Atom) (i : Nat) := xs.getD i (flag origin)

def proofData (s : String) := (LRAT.parseLRATProof s.toUTF8).toOption.getD #[]

def valid (f : CNF Atom) (s : String) : Bool :=
  let (g,xs) := number f
  (g.relabel (decode xs) == f) && LRAT.check (proofData s) g

theorem unsat_of_valid (f : CNF Atom) (s : String) (ok : valid f s = true) : f.Unsat := by
  unfold valid at ok
  cases hn : number f with
  | mk g xs =>
    rw [hn] at ok
    obtain ⟨he,hc⟩ := Bool.and_eq_true_iff.mp ok
    have e : g.relabel (decode xs) = f := eq_of_beq he
    intro w
    rw [← e, CNF.eval_relabel]
    exact LRAT.check_sound _ _ hc _

theorem exclude (c : Case) (samples : List Sample) (s : String)
    (ok : valid (formula c samples) s = true) : History c → False := by
  intro H
  have nope := unsat_of_valid _ _ ok H.value
  rw [formula_ok H] at nope
  contradiction

#print axioms sample_ok
#print axioms exclude

def asPoint (s : String) : Point :=
  match (s.splitOn ",").filterMap String.toInt? with
  | [a,b,c,d,e] => (a,b,c,d,e)
  | _ => origin

-- The supplied text may select any samples whatsoever. Changing a sample
-- cannot change the History hypothesis or bypass the checks in clauses.
def sample (s : String) : Sample :=
  let parts := s.splitOn " "
  let t := asPoint (parts[1]?.getD "")
  let j := asPoint (parts[2]?.getD "")
  match parts[0]?.getD "" with
  | "P" => .positive t
  | "N" => .apart t
  | "S" => .total t
  | "A" => .strict t j
  | "T" => .sum t j
  | "Z" => .past t
  | "F" => .forward t
  | "B" => .backward t
  | "X" => .link t
  | _ => .base

def selection (s : String) := (s.splitOn ";").map sample

def printCase (c : Case) (data : String) : IO Unit := do
  let g := (number (formula c (selection data))).1
  IO.print g.dimacs

theorem checked (c : Case) (data s : String)
    (ok : valid (formula c (selection data)) s = true) :
    History c → False := exclude c _ s ok

#print axioms checked
end Simultaneous.Window
