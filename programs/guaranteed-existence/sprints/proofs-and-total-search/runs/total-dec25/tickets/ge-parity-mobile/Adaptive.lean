import Model

/-! A tree can choose either kind of observation at each node, including
after any earlier combination of replies. The first residual is free.
This proves that the semantic replay condition in Call suffices. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t a q : ℕ} {E V O : Type} [AddCommGroup E] [Module K E]

def reply (P : Cuts t E) (v : E) (x : Input t E) := fun i => x i (P i v)

inductive Tree (P : Cuts t E) (O : Type) : ℕ → ℕ → Type
  | leaf {a q} (o : O) : Tree P O a q
  | observe {a q} (v : E) (next : (Fin t → Pair) → Tree P O a q) : Tree P O (a+1) q
  | row {a q} (i : Fin t) (next : (E →ₗ[K] Pair) → Tree P O a q) : Tree P O a (q+1)

variable {P : Cuts t E}

def paidRow (i : Fin t) (B : Log t E) : Log t E := (B.1,insert i B.2)

def history : {a q : ℕ} → Tree P O a q → Input t E → Log t E
  | _,_,.leaf _,_ => (∅,∅)
  | _,_,.observe v next,x => includeOwn v (history (next (reply P v x)) x)
  | _,_,.row i next,x => paidRow i (history (next (x i)) x)

def output : {a q : ℕ} → Tree P O a q → Input t E → O
  | _,_,.leaf o,_ => o
  | _,_,.observe v next,x => output (next (reply P v x)) x
  | _,_,.row i next,x => output (next (x i)) x

theorem history_size (T : Tree P O a q) (x : Input t E) :
    (history T x).1.card ≤ a ∧ (history T x).2.card ≤ q := by
  induction T with
  | leaf => simp [history]
  | observe v next ih =>
    have h := ih (reply P v x)
    exact ⟨(card_insert_le _ _).trans (Nat.add_le_add_right h.1 1),h.2⟩
  | row i next ih =>
    have h := ih (x i)
    exact ⟨h.1,(card_insert_le _ _).trans (Nat.add_le_add_right h.2 1)⟩

theorem replay_free {v : E} {L : Log t E} {x y : Input t E}
    (h : Matches P (includeOwn v L) x y) :
    reply P v x = reply P v y ∧ Matches P L x y :=
  ⟨funext (h.1 _ (mem_insert_self _ _)),fun w hw => h.1 w (mem_insert_of_mem hw),h.2⟩

theorem replay_tree (T : Tree P O a q) (x y : Input t E)
    (h : Matches P (history T x) x y) :
    history T x = history T y ∧ output T x = output T y := by
  induction T with
  | leaf => simp [history,output]
  | observe v next ih =>
    obtain ⟨e,m⟩ := replay_free h
    obtain ⟨l,o⟩ := ih (reply P v x) m
    simp only [history,output,← e,l,o,and_self]
  | row i next ih =>
    have e : x i = y i := h.2 i (mem_insert_self _ _)
    obtain ⟨l,o⟩ := ih (x i) ⟨h.1,fun j hj => h.2 j (mem_insert_of_mem hj)⟩
    simp only [history,output,← e,l,o,and_self]

def adaptive (tag : V → E) (T : V → (Fin t → Pair) → Tree P O a q) : Call P tag O a q where
  paid v x := history (T v (reply P (tag v) x)) x
  out v x := output (T v (reply P (tag v) x)) x
  size v x := history_size _ x
  replay v x y h := by
    obtain ⟨e,m⟩ := replay_free h
    rw [← e]
    exact replay_tree _ x y m

#print axioms Mobile.adaptive
#print axioms Mobile.replay_tree
end
end Mobile
