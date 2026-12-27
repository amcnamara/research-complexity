import Std

/- At a cut the vertex carries both current bits. The extra word starts
   just AFTER the trailer and runs through the leader. Each edge consumes
   exactly one new trailer bit and appends a word at the leader. -/
namespace RateSplice

abbrev Word := List Bool
abbrev Graph (Q : Type) := Q → Bool → Word → Q → Prop
abbrev Cut (Q : Type) := Q × Word

variable {Q : Type} {E : Graph Q}

inductive Free (E : Graph Q) : Q → Word → Word → Q → Prop where
  | nil (s : Q) : Free E s [] [] s
  | step {s t r : Q} {b : Bool} {v x y : Word}
      (edge : E s b v t) (rest : Free E t x y r) :
      Free E s (b :: x) (v ++ y) r

inductive Run (E : Graph Q) : Nat → Cut Q → Cut Q → Prop where
  | nil (c : Cut Q) : Run E 0 c c
  | step {s t : Q} {b : Bool} {v u : Word} {n : Nat} {z : Cut Q}
      (edge : E s b v t) (pos : u ++ v ≠ [])
      (rest : Run E n (t, u ++ v) z) :
      Run E (n+1) (s, b :: u) z

theorem Free.join {s t r : Q} {u v x y : Word}
    (p : Free E s u v t) (p' : Free E t x y r) :
    Free E s (u ++ x) (v ++ y) r := by
  induction p with
  | nil => exact p'
  | step edge _ ih =>
    simp only [List.cons_append, List.append_assoc]
    exact .step edge (ih p')

theorem Run.join {c d z : Cut Q} {i j : Nat}
    (p : Run E i c d) (p' : Run E j d z) : Run E (i+j) c z := by
  induction p with
  | nil => simpa using p'
  | step edge pos _ ih =>
    rw [Nat.succ_add]
    exact .step edge pos (ih p')

-- The same nonempty leftover suffices for all fresh leader strings.
theorem install {s t : Q} {x y : Word}
    (path : Free E s x y t) {z : Word} (hz : z ≠ []) :
    Run E x.length (s, x ++ z) (t, z ++ y) := by
  induction path generalizing z with
  | nil => simp only [List.nil_append, List.append_nil, List.length_nil]; exact .nil _
  | @step s t r b v x y edge _ ih =>
    have nz : z ++ v ≠ [] := by simp [hz]
    simp only [List.length_cons, List.cons_append]
    refine .step edge (by simp [hz]) ?_
    simpa only [List.append_assoc] using ih nz

structure Block (Q : Type) where
  x : Word
  y : Word
  target : Q

def record (k : Nat) (b : Block Q) : Q × Nat × Word :=
  (b.target, b.y.length, if k ≤ b.y.length then b.x else b.y)

def valid (E : Graph Q) (k : Nat) : Q → List (Block Q) → Q → Prop
  | s, [], t => s = t
  | s, b :: bs, t =>
    b.x.length = k ∧ Free E s b.x b.y b.target ∧ valid E k b.target bs t

def inputs : List (Block Q) → Word
  | [] => []
  | b :: bs => b.x ++ inputs bs

def outputs : List (Block Q) → Word
  | [] => []
  | b :: bs => b.y ++ outputs bs

variable {k : Nat} {s t : Q} {bs cs : List (Block Q)}

theorem input_length (p : valid E k s bs t) : (inputs bs).length = k * bs.length := by
  induction bs generalizing s with
  | nil => simp [inputs]
  | cons b bs ih =>
    obtain ⟨len, _, rest⟩ := p
    simp only [inputs, List.length_append, List.length_cons, len, ih rest, Nat.mul_succ]
    omega

theorem cross (p : valid E k s bs t) (p' : valid E k s cs t)
    (same : bs.map (record k) = cs.map (record k)) :
    Free E s (inputs bs) (outputs cs) t := by
  induction bs generalizing s cs with
  | nil =>
    cases cs with
    | nil => simp only [valid] at p; subst t; exact .nil _
    | cons => simp at same
  | cons b bs ih =>
    cases cs with
    | nil => simp at same
    | cons c cs =>
      obtain ⟨_, edge, rest⟩ := p
      obtain ⟨_, edge', rest'⟩ := p'
      simp only [List.map_cons, List.cons.injEq] at same
      obtain ⟨headEq, tailEq⟩ := same
      simp only [record, Prod.mk.injEq] at headEq
      obtain ⟨targetEq, lenEq, dataEq⟩ := headEq
      rw [← targetEq] at edge' rest'
      have mixed : Free E s b.x c.y b.target := by
        rw [lenEq] at dataEq
        by_cases h : k ≤ c.y.length
        · simp only [if_pos h] at dataEq
          rw [dataEq]
          exact edge'
        · simp only [if_neg h] at dataEq
          rw [← dataEq]
          exact edge
      exact mixed.join (ih rest rest' tailEq)

-- Equal records on two spans of a shortest run contradict i < j.
-- The second prefix and first suffix need not even be supplied.
theorem no_collision {z : Word} {i j r : Nat} {start goal : Cut Q}
    (hz : z ≠ []) (p : valid E k s bs t) (p' : valid E k s cs t)
    (same : bs.map (record k) = cs.map (record k))
    (pre : Run E i start (s, inputs bs ++ z))
    (post : Run E r (t, z ++ outputs cs) goal)
    (shortest : ∀ n, Run E n start goal → j + k * cs.length + r ≤ n) :
    j ≤ i := by
  have eq : bs.length = cs.length := by simpa using congrArg List.length same
  have mid := install (cross p p' same) hz
  have h := shortest _ ((pre.join mid).join post)
  rw [input_length p, eq] at h
  omega

#print axioms install
#print axioms cross
#print axioms no_collision

end RateSplice
