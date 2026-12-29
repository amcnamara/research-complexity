import Layers

/-! The row predicates and the three successively changed tables. -/
namespace UnaryBatches

inductive Test (I A B : Type)
  | fixed (v : Bool)
  | sign (i : I) (p : Bool → Bool)
  | first (a : A) (p : Label I → Bool)
  | second (b : B) (p : A → Bool)
  | third (i : I) (p : B → Bool)

variable {I A B : Type}
abbrev Batch (I A B : Type) := List (Test I A B)

def ask (D : Data I A B) : Test I A B → Bool
  | .fixed v => v
  | .sign i p => p (D.sign i)
  | .first a p => p (D.α a)
  | .second b p => p (D.β b)
  | .third i p => p (D.γ i)

inductive Coord (I A B : Type)
  | c | d | x (z : Label I) | r (i : I) | t (a : A) | w (b : B) | y (z : Label I)

def readBit (v : Vertex I A B) : Coord I A B → Bool
  | .c => v.c
  | .d => v.d
  | .x z => v.x z
  | .r i => v.r i
  | .t a => v.t a
  | .w b => v.w b
  | .y z => v.y z

variable (o : I) (v : Vertex I A B)

def succTest : Coord I A B → Test I A B
  | .c => .fixed (!v.r o)
  | .d => .fixed false
  | .x z => .sign z.1 (fun s => (z.2 == s) ^^ (if z.2 == s then v.r o else v.d))
  | .r _ => .fixed v.c
  | .t a => .first a v.x
  | .w b => .second b v.t
  | .y z => .sign z.1 (fun s => if z.2 == s then v.r z.1 else v.d)

def predTest : Coord I A B → Test I A B
  | .c => .fixed (v.r o)
  | .d => .fixed false
  | .x z => .sign z.1 (fun s => if z.2 == s then v.r o else v.d)
  | .r i => .third i v.w
  | .t a => .first a v.y
  | .w _ => .fixed false
  | .y _ => .fixed false

theorem probes (D : Data I A B) (j : Coord I A B) :
    ask D (succTest o v j) = readBit (succ D o v) j ∧
    ask D (predTest o v j) = readBit (pred D o v) j := by
  cases j <;> exact ⟨rfl, rfl⟩

structure Tree (I A B : Type) where
  one : Batch I A B
  two : List Bool → Batch I A B
  three : List Bool → List Bool → Batch I A B

def replies (D : Data I A B) (q : Batch I A B) := q.map (ask D)

variable (T : Tree I A B) (D : Data I A B)
def q2 := T.two (replies D T.one)
def q3 := T.three (replies D T.one) (replies D (q2 T D))
def log := (replies D T.one, replies D (q2 T D), replies D (q3 T D))

def agreeA (q : Batch I A B) (a : A) (z : Label I) :=
  ∀ p, Test.first a p ∈ q → p (D.α a) = p z
def agreeB (q : Batch I A B) (b : B) (a : A) :=
  ∀ p, Test.second b p ∈ q → p (D.β b) = p a
def agreeC (q : Batch I A B) (i : I) (b : B) :=
  ∀ p, Test.third i p ∈ q → p (D.γ i) = p b

def alterA (u : A → Label I) := { D with α := u }

section
variable [DecidableEq B] [DecidableEq I]

def alterB (b : B) (a : A) := { D with β := fun j => if j = b then a else D.β j }
def alterC (i : I) (b : B) := { D with γ := fun j => if j = i then b else D.γ j }

omit [DecidableEq B] [DecidableEq I] in
theorem changeA (q : Batch I A B) (u : A → Label I)
    (h : ∀ a, agreeA D q a (u a)) :
    replies D q = replies (alterA D u) q := by
  apply List.map_congr_left
  intro t ht
  cases t with
  | first a p => exact h a p ht
  | _ => rfl

omit [DecidableEq I] in
theorem changeB (q : Batch I A B) (b : B) (a : A)
    (h : agreeB D q b a) :
    replies D q = replies (alterB D b a) q := by
  apply List.map_congr_left
  intro t ht
  cases t with
  | second j p =>
    by_cases e : j = b
    · subst j
      simpa [ask, alterB] using h p ht
    · simp [ask, alterB, e]
  | _ => rfl

omit [DecidableEq B] in
theorem changeC (q : Batch I A B) (i : I) (b : B)
    (h : agreeC D q i b) :
    replies D q = replies (alterC D i b) q := by
  apply List.map_congr_left
  intro t ht
  cases t with
  | third j p =>
    by_cases e : j = i
    · subst j
      simpa [ask, alterC] using h p ht
    · simp [ask, alterC, e]
  | _ => rfl

theorem switchLog (u : A → Label I) (a : A) (b : B) (i : I)
    (ha : ∀ a', agreeA D T.one a' (u a'))
    (hb : agreeB D (T.one ++ q2 T D) b a)
    (hc : agreeC D (T.one ++ q2 T D ++ q3 T (alterA D u)) i b) :
    let Y := alterB (alterA D u) b a
    log T Y = log T (alterC Y i b) := by
  let X := alterA D u
  let Y := alterB X b a
  have first : replies D T.one = replies X T.one := changeA D _ u ha
  have second : q2 T D = q2 T X := congrArg T.two first
  have e1 : replies X T.one = replies Y T.one :=
    changeB X _ b a (fun p hp => hb p (by simp [hp]))
  have e2 : q2 T X = q2 T Y := congrArg T.two e1
  have e3 : replies X (q2 T X) = replies Y (q2 T X) :=
    changeB X _ b a (fun p hp => hb p (by simp [second, hp]))
  have e4 : q3 T X = q3 T Y := by
    unfold q3
    rw [e1, e3, e2]
  let Z := alterC Y i b
  have f1 : replies Y T.one = replies Z T.one :=
    changeC Y _ i b (fun p hp => hc p (by simp [hp]))
  have f2 : q2 T Y = q2 T Z := congrArg T.two f1
  have f3 : replies Y (q2 T Y) = replies Z (q2 T Y) :=
    changeC Y _ i b (fun p hp => hc p (by simp [second, e2, hp]))
  have f4 : q3 T Y = q3 T Z := by
    unfold q3
    rw [f1, f3, f2]
  have f5 : replies Y (q3 T Y) = replies Z (q3 T Y) := by
    apply changeC
    intro p hp
    apply hc p
    exact List.mem_append_right _ (e4.symm ▸ hp)
  change log T Y = log T Z
  unfold log
  rw [f1, f3, f2, f5, f4]

theorem switchCycle (u : A → Label I) (a : A) (b : B) (i : I) (f : I → I)
    (h : intact D f) (unused : ∀ j, D.γ j ≠ b)
    (same : ∀ b', u (D.β b') = D.α (D.β b')) (dead : live D (u a) = false) :
    let Y := alterB (alterA D u) b a
    intact Y f ∧ broken (alterC Y i b) f i := by
  let Y := alterB (alterA D u) b a
  have H (j : I) : target Y j = some (f j) := by
    rw [← h.2 j]
    simp only [target, lastIndex, Y, alterA, alterB, if_neg (unused j), same]
    rfl
  refine ⟨⟨h.1, H⟩, h.1, ?_, ?_⟩
  · simp [target, lastIndex, alterC, alterB, alterA, live] at dead ⊢
    exact dead
  · intro j hj
    rw [← H j]
    simp only [target, lastIndex, alterC, if_neg hj]
    rfl

theorem collision (u : A → Label I) (a : A) (b : B) (i : I) (f : I → I)
    (h : intact D f) (unused : ∀ j, D.γ j ≠ b)
    (same : ∀ b', u (D.β b') = D.α (D.β b')) (dead : live D (u a) = false)
    (ha : ∀ a', agreeA D T.one a' (u a'))
    (hb : agreeB D (T.one ++ q2 T D) b a)
    (hc : agreeC D (T.one ++ q2 T D ++ q3 T (alterA D u)) i b) :
    ∃ Y Z, forced Y o false ∧ forced Z o true ∧ log T Y = log T Z := by
  obtain ⟨good, bad⟩ := switchCycle D u a b i f h unused same dead
  exact ⟨_, _, intact_blue _ o good, broken_red _ o bad,
    switchLog T D u a b i ha hb hc⟩

end
#print axioms probes
#print axioms switchLog
#print axioms switchCycle
#print axioms collision
end UnaryBatches
