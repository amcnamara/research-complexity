import Std

/- Three names are available even during macro expansion. The target has
   no labels. It uses E, the auxiliary strict order and equality.
   The structure satisfies the format requirements only if the guard holds.
   Reading those requirements as the unique path decomposition is a hand proof. -/
namespace TextPath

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

def holds (E lt : Rel W) (s : V → W) (p : Target) : Prop :=
  eval (fun _ => True) E lt (fun c => nomatch c) s p

/- Binary relations as abbreviations for target formulas. -/
inductive R where
  | ident | edge | ord | top
  | meet : R → R → R
  | join : R → R → R
  | compl : R → R
  | rev : R → R
  | comp : R → R → R

def R.den (E lt : Rel W) : R → Rel W
  | .ident => fun a b => a = b
  | .edge => E
  | .ord => lt
  | .top => fun _ _ => True
  | .meet p q => fun a b => p.den E lt a b ∧ q.den E lt a b
  | .join p q => fun a b => p.den E lt a b ∨ q.den E lt a b
  | .compl p => fun a b => ¬p.den E lt a b
  | .rev p => fun a b => p.den E lt b a
  | .comp p q => fun a b => ∃ c, p.den E lt a c ∧ q.den E lt c b

def R.expand : R → V → V → Target
  | .ident, i, j => .eq i j
  | .edge, i, j => .fst i j
  | .ord, i, j => .snd i j
  | .top, i, _ => .eq i i
  | .meet p q, i, j => .both (p.expand i j) (q.expand i j)
  | .join p q, i, j => .neg (.both (.neg (p.expand i j)) (.neg (q.expand i j)))
  | .compl p, i, j => .neg (p.expand i j)
  | .rev p, i, j => p.expand j i
  | .comp p q, i, j =>
      .someAt (spare i j) (.both (p.expand i (spare i j)) (q.expand (spare i j) j))

theorem expansion (E lt : Rel W) (s : V → W) (r : R) (i j : V) :
    holds E lt s (r.expand i j) ↔ r.den E lt (s i) (s j) := by
  unfold holds
  induction r generalizing s i j with
  | ident | edge | ord => rfl
  | top => simp [R.expand, eval, R.den]
  | meet p q hp hq => simp only [R.expand, eval, R.den, hp, hq]
  | join p q hp hq =>
    simp only [R.expand, eval, R.den, hp, hq]
    by_cases h : p.den E lt (s i) (s j) <;> simp [h]
  | compl p hp => simp only [R.expand, eval, R.den, hp]
  | rev p hp => exact hp s j i
  | comp p q hp hq =>
    have hi := Ne.symm (avoid i j).1
    have hj := Ne.symm (avoid i j).2
    simp [R.expand, eval, R.den, hp, hq, setAt, hi, hj]

/- Input labels are represented by indices. Codes are the corresponding lists
   of payload offsets. A unary set is represented by its diagonal relation. -/
structure Scheme (Λ : Type) where
  k : Nat
  letters : List Λ
  code : Λ → List Nat

namespace R

def unions (xs : List R) := xs.foldr join (compl top)
def inters (xs : List R) := xs.foldr meet top
def subsetR (p q : R) := join (compl p) q
def same (p q : R) := meet (p.subsetR q) (q.subsetR p)
def dom (p : R) := meet ident (comp p top)
def ran (p : R) := p.rev.dom
def diag (p : R) := meet ident p

-- Right-associated here. Balanced powers give the rank bound in the note.
def walk : Nat → R
  | 0 => ident
  | n+1 => comp edge (walk n)

def start (k : Nat) : R :=
  let higher := (List.range (k-1)).map fun i =>
    ((walk (i+1)).meet ord.compl).dom.compl
  inters ((walk (k-1)).dom :: (edge.meet ord).ran.compl :: higher)

def pos (k i : Nat) := ((start k).comp (walk i)).ran

def nextOn (d : R) :=
  ((d.comp ord).comp d).meet (((ord.comp d).comp ord).compl)

def neighbors : List Nat → List R
  | i :: j :: xs =>
     (((walk i).comp (nextOn ident)).comp (walk j).rev).diag :: neighbors (j :: xs)
  | _ => []

def letter (c : Scheme L) (a : L) :=
  (start c.k).meet (inters (neighbors (c.code a)))

def second (k : Nat) :=
  ((walk 2).comp (nextOn (pos k 2))).comp (walk 2).rev

-- Require the following relation on every ordered pair, plus a start.
def requirements (c : Scheme L) : R :=
  let k := c.k
  let a := start k
  let ii := List.range k
  let low := (pos k 0).join (pos k 1)
  let disjoint := ii.flatMap fun i =>
    ((List.range i).map fun j => ((pos k i).meet (pos k j)).compl)
  inters [
    (edge.rev.comp edge).subsetR ident,
    (edge.comp edge.rev).subsetR ident,
    ident.subsetR (unions (ii.map (pos k))),
    inters disjoint,
    ((a.comp (walk k)).comp a).same (nextOn a),
    ((low.comp top).comp (ident.meet low.compl)).subsetR ord,
    (a.comp edge).subsetR (nextOn ident),
    a.subsetR (unions (c.letters.map (letter c))) ]

end R

def inSet (E lt : Rel W) (d : R) (a : W) := d.den E lt a a

def guard (c : Scheme L) : Target :=
  .both (.someAt 0 ((R.start c.k).expand 0 0))
    (.neg (.someAt 0 (.someAt 1 (.neg ((R.requirements c).expand 0 1)))))

def formatted (c : Scheme L) (E lt : Rel W) :=
  (∃ a, inSet E lt (R.start c.k) a) ∧ ∀ a b, (R.requirements c).den E lt a b

theorem guard_ok (c : Scheme L) (E lt : Rel W) (s : V → W) :
    holds E lt s (guard c) ↔ formatted c E lt := by
  have h := @expansion W E lt
  unfold holds at *
  simp [guard, eval, h, setAt, formatted, inSet]

def translate (c : Scheme L) : Formula L → Target
  | .eq i j => .eq i j
  | .fst i j => (R.nextOn (R.start c.k)).expand i j
  | .snd i j => (R.second c.k).expand i j
  | .color a i => (R.letter c a).expand i i
  | .neg f => .neg (translate c f)
  | .both f g => .both (translate c f) (translate c g)
  | .someAt i f => .someAt i (.both ((R.start c.k).expand i i) (translate c f))

def decoded (c : Scheme L) (E lt : Rel W) :=
  eval (inSet E lt (R.start c.k))
    ((R.nextOn (R.start c.k)).den E lt)
    ((R.second c.k).den E lt)
    (fun a => inSet E lt (R.letter c a))

theorem translation (c : Scheme L) (E lt : Rel W) (s : V → W) (f : Formula L) :
    holds E lt s (translate c f) ↔ decoded c E lt s f := by
  have h := @expansion W E lt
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

theorem compiled (c : Scheme L) (E lt : Rel W) (s : V → W) (f : Formula L) :
    holds E lt s (compileText c f) ↔ formatted c E lt ∧ decoded c E lt s f :=
  and_congr (guard_ok c E lt s) (translation c E lt s f)

#print axioms expansion
#print axioms guard_ok
#print axioms translation
#print axioms compiled
end TextPath
