/- A state is an assignment on a prescribed interface. A request
   fixes a region and two child domains. The relation includes the
   type checks and all three local compatibility tests. -/
namespace LocalMessages

variable {State Request : Type}
variable (link : State → Request → State → State → Prop)

def Stable (alive : State → Prop) : Prop :=
  ∀ s, alive s → ∀ q, ∃ t u, link s q t u ∧ alive t ∧ alive u

def live : Nat → State → Prop
  | 0, _ => True
  | n+1, s => live n s ∧ ∀ q, ∃ t u, link s q t u ∧ live n t ∧ live n u

theorem persists (alive : State → Prop) (h : Stable link alive) (n : Nat) :
    ∀ s, alive s → live link n s := by
  induction n with
  | zero => exact fun _ _ => True.intro
  | succ n ih =>
    intro s hs
    refine ⟨ih s hs, ?_⟩
    intro q
    obtain ⟨t, u, comp, ht, hu⟩ := h s hs q
    exact ⟨t, u, comp, ih t ht, ih u hu⟩

inductive Tree (Req : Type) where
  | stop
  | node (q : Req) (l r : Tree Req)

def sat : Tree Request → State → Prop
  | .stop, _ => True
  | .node q l r, s => ∃ t u, link s q t u ∧ sat l t ∧ sat r u

theorem supports (alive : State → Prop) (h : Stable link alive) (tree : Tree Request) :
    ∀ s, alive s → sat link tree s := by
  induction tree with
  | stop => exact fun _ _ => True.intro
  | node q l r hl hr =>
    intro s hs
    obtain ⟨t, u, comp, ht, hu⟩ := h s hs q
    exact ⟨t, u, comp, hl t ht, hr u hu⟩

/- Such a request is implemented by copying the incoming domain on
   both outgoing edges. Any compatible children both equal the parent.
   The request need not itself be feasible at every parent. -/
/- In the concrete application a single copying request works at all
   states in the same interface. Track that domain here as a predicate. -/
variable (fiber : State → State → Prop)

def canJoin : Prop :=
  ∀ s, ∃ q, ∀ a, fiber s a → ∀ t u, link a q t u → t = a ∧ u = a

theorem combine (copy : canJoin link fiber) (s : State) (xs : List State)
    (each : ∀ a ∈ xs, fiber s a → ∃ tree, ¬ sat link tree a) :
    ∃ tree, ∀ a ∈ xs, fiber s a → ¬ sat link tree a := by
  classical
  induction xs with
  | nil => exact ⟨.stop, by simp⟩
  | cons b bs ih =>
    obtain ⟨r, hr⟩ := ih (by
      intro a ha
      exact each a (List.mem_cons_of_mem b ha))
    by_cases hb : fiber s b
    · obtain ⟨l, hl⟩ := each b (by simp) hb
      obtain ⟨q, hq⟩ := copy s
      refine ⟨.node q l r, ?_⟩
      intro a ha hfa good
      obtain ⟨t, u, h, left, right⟩ := good
      obtain ⟨ht, hu⟩ := hq a hfa t u h
      subst t
      subst u
      rcases List.mem_cons.mp ha with h | h
      · subst a
        exact hl left
      · exact hr a h hfa right
    · refine ⟨r, ?_⟩
      intro a ha hfa
      rcases List.mem_cons.mp ha with h | h
      · subst a
        exact False.elim (hb hfa)
      · exact hr a h hfa

theorem refutation (copy : canJoin link fiber) (states : List State)
    (allStates : ∀ s, s ∈ states)
    (children : ∀ q, ∃ i j, ∀ a t u, link a q t u → fiber i t ∧ fiber j u)
    (n : Nat) : ∀ s, ¬ live link n s → ∃ tree, ¬ sat link tree s := by
  classical
  induction n with
  | zero =>
    intro s dead
    exact False.elim (dead True.intro)
  | succ n ih =>
    intro s dead
    by_cases hs : live link n s
    · have fail : ¬ ∀ q, ∃ t u, link s q t u ∧ live link n t ∧ live link n u :=
        fun h => dead ⟨hs, h⟩
      obtain ⟨q, hq⟩ := Classical.not_forall.mp fail
      obtain ⟨i, j, dom⟩ := children q
      let xs := states.filter fun a => decide (¬ live link n a)
      have mem : ∀ a, a ∈ xs ↔ ¬ live link n a := by
        intro a
        simp [xs, allStates]
      have join (k : State) : ∃ tree, ∀ a ∈ xs, fiber k a → ¬ sat link tree a :=
        combine link fiber copy k xs (fun a ha _ => ih a ((mem a).mp ha))
      obtain ⟨l, hl⟩ := join i
      obtain ⟨r, hr⟩ := join j
      refine ⟨.node q l r, ?_⟩
      rintro ⟨t, u, comp, ht, hu⟩
      obtain ⟨hit, hju⟩ := dom _ _ _ comp
      apply hq
      refine ⟨t, u, comp, ?_, ?_⟩
      · exact Classical.byContradiction fun h => hl t ((mem t).mpr h) hit ht
      · exact Classical.byContradiction fun h => hr u ((mem u).mpr h) hju hu
    · exact ih s hs

#print axioms persists
#print axioms supports
#print axioms combine
#print axioms refutation

end LocalMessages
