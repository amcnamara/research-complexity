import Std

/-!
Semantic masks and return addresses. An address is a physical binary AND.
Its first and second ports may depend on the currently active mask.
No monotonicity hypothesis relates the support of a gate to its children.
-/
namespace SharedSimulation

variable {I A : Type}

abbrev Bits (I : Type) := I → Bool
abbrev Test (I : Type) := Bits I → Prop

def meet (B C : Bits I) : Bits I := fun i => B i && C i
def restrict (B x : Bits I) : Bits I := fun i => if B i then x i else false

def Supports (S : Bits I) (p : Test I) : Prop :=
  ∀ x y, (∀ i, S i = true → x i = y i) → (p x ↔ p y)

theorem shrink {S : Bits I} {p : Test I} (hp : Supports S p) (B x : Bits I) :
    p (restrict (meet B S) x) ↔ p (restrict B x) := by
  apply hp
  intro i hi
  simp [meet, restrict, hi]

structure Port (I : Type) where
  support : Bits I
  test : Test I
  correct : Supports support test

structure State (I : Type) where
  mask : Bits I
  rest : Test I

abbrev Choice (I A : Type) := A → Bits I → Port I × Port I

def push (d : Choice I A) (s : State I) (a : A) : State I :=
  let pair := d a s.mask
  ⟨meet s.mask pair.1.support,
   fun x => pair.2.test (restrict s.mask x) ∧ s.rest x⟩

def replay (d : Choice I A) (B : Bits I) (stack : List A) : State I :=
  stack.foldl (push d) ⟨B, fun _ => True⟩

def jobs (s : State I) (p : Test I) (x : Bits I) : Prop :=
  p (restrict s.mask x) ∧ s.rest x

theorem enter (d : Choice I A) (B : Bits I) (stack : List A) (a : A) (x : Bits I) :
    let s := replay d B stack
    let pair := d a s.mask
    jobs (replay d B (stack ++ [a])) pair.1.test x ↔
      jobs s (fun y => pair.1.test y ∧ pair.2.test y) x := by
  dsimp only
  have append : replay d B (stack ++ [a]) = push d (replay d B stack) a := by
    simp [replay, List.foldl_append]
  rw [append]
  let s := replay d B stack
  let p := (d a s.mask).1
  let q := (d a s.mask).2
  change (p.test (restrict (meet s.mask p.support) x) ∧
    q.test (restrict s.mask x) ∧ s.rest x) ↔
      (p.test (restrict s.mask x) ∧ q.test (restrict s.mask x)) ∧ s.rest x
  rw [shrink p.correct, and_assoc]

theorem returnJob (d : Choice I A) (B : Bits I) (stack : List A) (a : A)
    (x : Bits I) :
    let s := replay d B stack
    (replay d B (stack ++ [a])).rest x ↔ jobs s (d a s.mask).2.test x := by
  simp only [replay, List.foldl_append, List.foldl_cons, List.foldl_nil]
  exact Iff.rfl

def count (u : List I) (B : Bits I) : Nat :=
  (u.filter B).length

theorem packing (u : List I) (B S T : Bits I) :
    count u (meet B S) + count u (meet B T) ≤ count u B + count u (meet S T) := by
  induction u with
  | nil => simp [count]
  | cons i is ih =>
    unfold count at *
    cases hB : B i <;> cases hS : S i <;> cases hT : T i <;>
      simp [List.filter_cons, meet, hB, hS, hT] at * <;> omega

theorem halve (u : List I) (B S T : Bits I) (h : Nat)
    (ordered : count u (meet B S) ≤ count u (meet B T))
    (overlap : count u (meet S T) ≤ h) :
    2 * count u (meet B S) ≤ count u B + h := by
  have := packing u B S T
  omega

/-- Only non-tabulated smaller children cause calls. -/
inductive Valid (u : List I) (d : Choice I A) (B : Bits I) (b h : Nat) :
    List A → Prop where
  | empty : Valid u d B b h []
  | call (stack : List A) (a : A) (prev : Valid u d B b h stack)
      (ordered : let C := (replay d B stack).mask
                 let pair := d a C
                 count u (meet C pair.1.support) ≤ count u (meet C pair.2.support))
      (overlap : let pair := d a (replay d B stack).mask
                 count u (meet pair.1.support pair.2.support) ≤ h)
      (large : b < count u (replay d B (stack ++ [a])).mask) :
      Valid u d B b h (stack ++ [a])

theorem budget {u : List I} {d : Choice I A} {B : Bits I} {b h : Nat} {stack : List A}
    (ok : Valid u d B b h stack) :
    2 ^ stack.length * (count u (replay d B stack).mask - h) ≤ count u B - h := by
  induction ok with
  | empty => simp [replay]
  | call stack a prev ordered overlap large ih =>
    let C := (replay d B stack).mask
    let pair := d a C
    have step := halve u C pair.1.support pair.2.support h ordered overlap
    have next : (replay d B (stack ++ [a])).mask = meet C pair.1.support := by
      simp [C, pair, replay, List.foldl_append, push]
    rw [next, List.length_append, List.length_singleton, Nat.pow_succ, Nat.mul_assoc]
    apply Nat.le_trans _ ih
    apply Nat.mul_le_mul_left
    change 2 * (count u (meet C pair.1.support) - h) ≤ count u C - h
    omega

#print axioms shrink
#print axioms enter
#print axioms returnJob
#print axioms packing
#print axioms halve
#print axioms budget

end SharedSimulation
