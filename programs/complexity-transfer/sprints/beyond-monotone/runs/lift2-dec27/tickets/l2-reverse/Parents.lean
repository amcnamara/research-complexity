import Std

/- Bool data at the shared cut. f is the old monotone separator, h is a
   collision, l is a nonempty marked star, g means full outside it, p and q
   are the two row selectors. The two arguments can share a replacement. -/
namespace ReverseParents

def signal (f h l g p q left right : Bool) : Bool :=
  ((left || (h && l)) && ((f && q) || (h && g))) || (right && (h || p))

theorem row (p q g z : Bool) (cover : (p || q) = true) :
    signal true false true g p q z z = z := by
  revert p q g z
  decide

theorem column (l g q z : Bool) (disjoint : (l && g) = false) :
    signal false true l g false q z z = z := by
  revert l g q z
  decide

theorem separateRow (h g p q : Bool) (cover : (p || q) = true) (up : h = true → q = true) :
    signal true h true g p q true p = true := by
  revert h g p q
  decide

theorem separateColumn (h l g q : Bool) (disjoint : (l && g) = false) :
    signal false h l g false q l false = false := by
  revert h l g q
  decide

/-- Any product entry that contains the required arms contains all cross pairs.
    The arms may have been chosen by different parents or traversal rules. -/
theorem hull {A B : Type} (rows : A → Prop) (cols : B → Prop)
    (x₀ : A) (y₀ : B) (X : A → Prop) (Y : B → Prop)
    (first : ∀ x, rows x → X x ∧ Y y₀) (second : ∀ y, cols y → X x₀ ∧ Y y) :
    ∀ x y, rows x → cols y → X x ∧ Y y :=
  fun x y hx hy => ⟨(first x hx).1, (second y hy).2⟩

/-- Evaluate the two parents and their other children using the true cut bit. -/
structure Values where
  z : Bool
  s : Bool
  r : Bool
  m : Bool
  a : Bool
  b : Bool
  term : Bool

def evalCut (f h l g p q : Bool) : Values :=
  let z := !h
  let s := h && l
  let r := h || p
  let m := (f && q) || (h && g)
  let a := z || s
  let b := z && r
  ⟨z,s,r,m,a,b,a && m⟩

def diff (x y : Bool) : Bool := x && !y

/-- Possible exits when tracing a forward disagreement from the output:
    via A to z, via B to z, or into the monotone part outside the NOT. -/
def exits (x y : Values) : Bool × Bool × Bool :=
  let term := diff x.term y.term
  let a := term && diff x.a y.a
  let b := diff x.b y.b
  let cut := diff x.z y.z
  (a && cut, b && cut,
    (term && diff x.m y.m) || (a && diff x.s y.s) || (b && diff x.r y.r))

theorem paths (p q l g gx qy : Bool) (disjoint : (l && g) = false) :
    exits (evalCut true false true gx p q) (evalCut false true l g false qy)
      = (q && !l, p, q && !g) := by
  revert p q l g gx qy
  decide

theorem forced (p q l g gx qy : Bool) (cover : (p || q) = true)
    (disjoint : (l && g) = false) (arm : q = false ∨ g = true) :
    let result := exits (evalCut true false true gx p q) (evalCut false true l g false qy)
    (result.1 || result.2.1) = true ∧ result.2.2 = false := by
  revert p q l g gx qy
  decide

#print axioms paths
#print axioms forced
#print axioms row
#print axioms column
#print axioms separateRow
#print axioms separateColumn
#print axioms hull

end ReverseParents
