import Std

/- Adapted from logic-synth-text/Names.lean at
   9aca64aad798f00c6979001f80c2654646ea3a82. The formula syntax and
   substitution proof are reused. The relation terms below use a bare
   matching and a directed successor. No transitive order is supplied.
   This checks expansion and its semantics for arbitrary interpretations.
   Correct permutation tables and the layout implications are separate. -/
namespace MatchingCode

abbrev V := Fin 3
abbrev Rel (W : Type) := W → W → Prop

def spare (i j : V) : V :=
  if i ≠ 0 ∧ j ≠ 0 then 0 else if i ≠ 1 ∧ j ≠ 1 then 1 else 2

theorem avoid : ∀ i j, spare i j ≠ i ∧ spare i j ≠ j := by decide

variable {W L : Type}

def setAt (s : V → W) (i : V) (a : W) (j : V) : W :=
  if j = i then a else s j

inductive Formula (Λ : Type) where
  | eq : V → V → Formula Λ
  | fst : V → V → Formula Λ
  | snd : V → V → Formula Λ
  | color : Λ → V → Formula Λ
  | neg : Formula Λ → Formula Λ
  | both : Formula Λ → Formula Λ → Formula Λ
  | someAt : V → Formula Λ → Formula Λ

def eval (D : W → Prop) (B C : Rel W) (P : L → W → Prop)
    (s : V → W) : Formula L → Prop
  | .eq i j => s i = s j
  | .fst i j => B (s i) (s j)
  | .snd i j => C (s i) (s j)
  | .color c i => P c (s i)
  | .neg f => ¬eval D B C P s f
  | .both f g => eval D B C P s f ∧ eval D B C P s g
  | .someAt i f => ∃ a, D a ∧ eval D B C P (setAt s i a) f

abbrev Target := Formula Empty

def holds (E S : Rel W) (s : V → W) (p : Target) : Prop :=
  eval (fun _ => True) E S (fun c => nomatch c) s p

/- Binary relations as abbreviations for target formulas. -/
inductive R where
  | ident | edge | successor | top
  | meet : R → R → R
  | join : R → R → R
  | compl : R → R
  | rev : R → R
  | comp : R → R → R

def R.den (E S : Rel W) : R → Rel W
  | .ident => fun a b => a = b
  | .edge => E
  | .successor => S
  | .top => fun _ _ => True
  | .meet p q => fun a b => p.den E S a b ∧ q.den E S a b
  | .join p q => fun a b => p.den E S a b ∨ q.den E S a b
  | .compl p => fun a b => ¬p.den E S a b
  | .rev p => fun a b => p.den E S b a
  | .comp p q => fun a b => ∃ c, p.den E S a c ∧ q.den E S c b

def R.expand : R → V → V → Target
  | .ident, i, j => .eq i j
  | .edge, i, j => .fst i j
  | .successor, i, j => .snd i j
  | .top, i, _ => .eq i i
  | .meet p q, i, j => .both (p.expand i j) (q.expand i j)
  | .join p q, i, j => .neg (.both (.neg (p.expand i j)) (.neg (q.expand i j)))
  | .compl p, i, j => .neg (p.expand i j)
  | .rev p, i, j => p.expand j i
  | .comp p q, i, j =>
      .someAt (spare i j) (.both (p.expand i (spare i j)) (q.expand (spare i j) j))

theorem expansion (E S : Rel W) (s : V → W) (r : R) (i j : V) :
    holds E S s (r.expand i j) ↔ r.den E S (s i) (s j) := by
  unfold holds
  induction r generalizing s i j with
  | ident | edge | successor => rfl
  | top => simp [R.expand, eval, R.den]
  | meet p q hp hq => simp only [R.expand, eval, R.den, hp, hq]
  | join p q hp hq =>
    simp only [R.expand, eval, R.den, hp, hq]
    by_cases h : p.den E S (s i) (s j) <;> simp [h]
  | compl p hp => simp only [R.expand, eval, R.den, hp]
  | rev p hp => exact hp s j i
  | comp p q hp hq =>
    have hi := Ne.symm (avoid i j).1
    have hj := Ne.symm (avoid i j).2
    simp [R.expand, eval, R.den, hp, hq, setAt, hi, hj]

structure Scheme (Λ : Type) where
  r : Nat
  letters : List Λ
  -- For a zero-based input index return a one-based output offset.
  code : Λ → Nat → Nat

namespace R

def unions (xs : List R) := xs.foldr join (compl top)
def inters (xs : List R) := xs.foldr meet top
def subsetR (p q : R) := join (compl p) q
def same (p q : R) := meet (p.subsetR q) (q.subsetR p)
def dom (p : R) := meet ident (comp p top)
def ran (p : R) := p.rev.dom

def walk : Nat → R
  | 0 => ident
  | n+1 => comp successor (walk n)

def start := (successor.meet edge).dom
def pivot := (start.comp (walk 2)).comp edge
def other := pivot.ran
def offset (p : R) (i : Nat) := (p.comp (walk i)).ran

def letter (c : Scheme L) (a : L) :=
  let parts := (List.range c.r).map fun i =>
    ((walk (3+i)).comp edge).comp (walk (c.code a i)).rev
  (inters (pivot :: parts)).dom

def first (r : Nat) := (start.comp (walk (r+3))).comp start
def second (r : Nat) := (pivot.comp (walk (r+1))).comp pivot.rev

def disjoint : List R → R
  | [] => top
  | a :: rest => meet (a.meet (unions rest)).compl (disjoint rest)

-- Require this on all pairs and require at least one marked start.
def requirements (c : Scheme L) : R :=
  let firstOffsets := (List.range (c.r+3)).map (offset start)
  let otherOffsets := (List.range (c.r+1)).map (offset other)
  let offsets := firstOffsets ++ otherOffsets
  let z := unions otherOffsets
  inters [
    edge.same edge.rev, (edge.meet ident).compl, edge.dom.same ident,
    (edge.rev.comp edge).subsetR ident,
    start.subsetR (walk (c.r+2)).dom, other.subsetR (walk c.r).dom,
    (unions offsets).same ident, disjoint offsets,
    (z.comp successor).subsetR (successor.comp z),
    start.same (unions (c.letters.map (letter c))) ]

end R

def inSet (E S : Rel W) (d : R) (a : W) := d.den E S a a

def guard (c : Scheme L) : Target :=
  .both (.someAt 0 (R.start.expand 0 0))
    (.neg (.someAt 0 (.someAt 1 (.neg ((R.requirements c).expand 0 1)))))

def formatted (c : Scheme L) (E S : Rel W) :=
  (∃ a, inSet E S R.start a) ∧ ∀ a b, (R.requirements c).den E S a b

theorem guard_ok (c : Scheme L) (E S : Rel W) (s : V → W) :
    holds E S s (guard c) ↔ formatted c E S := by
  have h := @expansion W E S
  unfold holds at *
  simp [guard, eval, h, setAt, formatted, inSet]

def translate (c : Scheme L) : Formula L → Target
  | .eq i j => .eq i j
  | .fst i j => (R.first c.r).expand i j
  | .snd i j => (R.second c.r).expand i j
  | .color a i => (R.letter c a).expand i i
  | .neg f => .neg (translate c f)
  | .both f g => .both (translate c f) (translate c g)
  | .someAt i f => .someAt i (.both (R.start.expand i i) (translate c f))

def decoded (c : Scheme L) (E S : Rel W) :=
  eval (inSet E S R.start)
    ((R.first c.r).den E S)
    ((R.second c.r).den E S)
    (fun a => inSet E S (R.letter c a))

theorem translation (c : Scheme L) (E S : Rel W) (s : V → W) (f : Formula L) :
    holds E S s (translate c f) ↔ decoded c E S s f := by
  have h := @expansion W E S
  unfold decoded
  unfold holds at *
  induction f generalizing s with
  | eq _ _ => rfl
  | fst i j | snd i j => exact h s _ i j
  | color a i => exact h s _ i i
  | neg f ih => simp only [translate, eval, ih]
  | both f g hf hg => simp only [translate, eval, hf, hg]
  | someAt i f ih => simp [translate, eval, h, ih, inSet, setAt]

def compileText (c : Scheme L) (f : Formula L) := Formula.both (guard c) (translate c f)

theorem compiled (c : Scheme L) (E S : Rel W) (s : V → W) (f : Formula L) :
    holds E S s (compileText c f) ↔ formatted c E S ∧ decoded c E S s f :=
  and_congr (guard_ok c E S s) (translation c E S s f)

#print axioms expansion
#print axioms guard_ok
#print axioms translation
#print axioms compiled
end MatchingCode
