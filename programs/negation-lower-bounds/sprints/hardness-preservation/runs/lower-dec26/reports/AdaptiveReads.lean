import Std

/- A path may use different coordinates on different answers. At a leaf
   the output is an arbitrary label, such as a whole score reader. -/
namespace AdaptiveReads

inductive Tree (E L : Type) where
  | leaf (l : L)
  | ask (e : E) (next : Bool → Tree E L)

variable {E L : Type}

def run (x : E → Bool) : Tree E L → L
  | .leaf l => l
  | .ask e next => run x (next (x e))

def path (x : E → Bool) : Tree E L → List E
  | .leaf _ => []
  | .ask e next => e :: path x (next (x e))

theorem fixed {x y : E → Bool} (t : Tree E L)
    (agree : ∀ e ∈ path x t, y e = x e) : run y t = run x t := by
  induction t with
  | leaf => rfl
  | ask e next ih =>
    rw [run, run, agree e (by simp [path])]
    exact ih (x e) (fun i hi => agree i (by simp [path, hi]))

/-- Union of the sets of shifts hit by reads on the anchor path.
    Repeating a shift in this list only overcounts. -/
def hits {A : Type} (bad : E → List A) : List E → List A
  | [] => []
  | e :: es => bad e ++ hits bad es

theorem budget {A : Type} (bad : E → List A) {d : Nat}
    (width : ∀ e, (bad e).length ≤ d) (es : List E) :
    (hits bad es).length ≤ es.length * d := by
  induction es with
  | nil => simp [hits]
  | cons e es ih =>
    rw [hits, List.length_append, List.length_cons, Nat.succ_mul]
    have h := width e
    omega

theorem sameLeaf {A : Type} {bad : E → List A} {a : A} {x y : E → Bool}
    (t : Tree E L) (changes : ∀ e, y e ≠ x e → a ∈ bad e)
    (clean : a ∉ hits bad (path x t)) : run y t = run x t := by
  apply fixed
  intro e he
  have mem : ∀ es : List E, e ∈ es → a ∈ bad e → a ∈ hits bad es := by
    intro es
    induction es with
    | nil => simp
    | cons f fs ih =>
      intro incl mark
      rw [hits, List.mem_append]
      rcases List.mem_cons.mp incl with eq | tl
      · exact Or.inl (eq ▸ mark)
      · exact Or.inr (ih tl mark)
  exact Classical.byContradiction (fun ne => clean (mem _ he (changes e ne)))

/-- Known bound on each clean chain plus a worst-case cap for other chains. -/
theorem count {s b cap d r : Nat} (hit : b ≤ r*d) :
    (s-b)*cap + b*d ≤ s*cap + (r*d)*d :=
  Nat.add_le_add (Nat.mul_le_mul_right _ (Nat.sub_le _ _))
    (Nat.mul_le_mul_right _ hit)

#print axioms fixed
#print axioms budget
#print axioms sameLeaf
#print axioms count
end AdaptiveReads
