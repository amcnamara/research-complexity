/- Ordered scans of uniform-sign terms. A successful term can take
   the scan into another adaptive test. The false branch can continue
   the current list. Leaves can carry the entire transcript. -/
namespace PlantedScan
open scoped Classical

variable {E R : Type}

abbrev Region (E : Type) := E → Prop
abbrev Word (E : Type) := E → Bool

inductive Scan (E R : Type) where
  | leaf : R → Scan E R
  | test : Region E → Bool → Scan E R → Scan E R → Scan E R

def stopped (x : Word E) (k u : Region E) (b : Bool) : Prop :=
  ∃ i, u i ∧ k i ∧ x i ≠ b

def meets (u s : Region E) : Prop := ∃ i, u i ∧ s i

def add (k u : Region E) : Region E := fun i => k i ∨ u i

noncomputable def answer (x : Word E) : Scan E R → R
  | .leaf a => a
  | .test u b yes no =>
    if ∀ i, u i → x i = b then answer x yes else answer x no

-- k marks the positions known so far. Even an already satisfied
-- term is visited when all earlier terms have been falsified.
noncomputable def first (s : Region E) (x : Word E) (k : Region E) :
    Scan E R → Option (Region E × Bool)
  | .leaf _ => none
  | .test u b yes no =>
    if stopped x k u b then first s x k no
    else if meets u s then some (u,b)
    else if ∀ i, u i → x i = b then first s x (add k u) yes
    else first s x (add k u) no

theorem agrees (x y : Word E) (s u : Region E) (b : Bool)
    (same : ∀ i, ¬s i → y i = x i) (away : ¬meets u s) :
    (∀ i, u i → y i = b) ↔ ∀ i, u i → x i = b := by
  have eq : ∀ i, u i → y i = x i := fun i h => same i (fun a => away ⟨i,h,a⟩)
  exact ⟨fun a i h => (eq i h).symm.trans (a i h),
         fun a i h => (eq i h).trans (a i h)⟩

theorem extend (s k u : Region E) (outside : ∀ i, k i → ¬s i)
    (away : ¬meets u s) : ∀ i, add k u i → ¬s i := by
  intro i h
  exact h.elim (outside i) (fun a b => away ⟨i,a,b⟩)

theorem noContact (s : Region E) (x y : Word E) (same : ∀ i, ¬s i → y i = x i)
    (tree : Scan E R) (k : Region E) (outside : ∀ i, k i → ¬s i)
    (miss : first s x k tree = none) : answer y tree = answer x tree := by
  induction tree generalizing k with
  | leaf => rfl
  | test u b yes no ih it =>
    rw [first] at miss
    rw [answer, answer]
    split at miss
    · rename_i blocked
      obtain ⟨i,h,w,n⟩ := blocked
      have xn : ¬∀ j, u j → x j = b := fun a => n (a i h)
      have yn : ¬∀ j, u j → y j = b :=
        fun a => n ((same i (outside i w)).symm.trans (a i h))
      rw [if_neg yn, if_neg xn]
      exact it _ outside miss
    · split at miss
      · contradiction
      · rename_i away
        rw [agrees x y s u b same away]
        split at miss
        · rename_i full
          simp only [if_pos full]
          exact ih _ (extend s k u outside away) miss
        · rename_i falseTerm
          simp only [if_neg falseTerm]
          exact it _ (extend s k u outside away) miss

-- Repopulate the planted coordinates by arbitrary fixed bits or stars.
-- At the contact, require only that the newly fixed bits there agree
-- with its literal. The prefix of the scan still reaches that term.
theorem replay (s : Region E) (x y : Word E) (same : ∀ i, ¬s i → y i = x i)
    (t : Region E) (v : Bool) (tree : Scan E R) (k l : Region E)
    (outside : ∀ i, k i → ¬s i) (known : ∀ i, ¬s i → (l i ↔ k i))
    (sat : ∀ i, t i → s i → l i → y i = v)
    (hit : first s x k tree = some (t,v)) : first s y l tree = some (t,v) := by
  induction tree generalizing k l with
  | leaf => simp [first] at hit
  | test u b yes no ih it =>
    rw [first] at hit ⊢
    split at hit
    · rename_i blocked
      obtain ⟨i,h,w,n⟩ := blocked
      have a := outside i w
      have found : stopped y l u b :=
        ⟨i,h,(known i a).mpr w,fun e => n ((same i a).symm.trans e)⟩
      rw [if_pos found]
      exact it _ _ outside known sat hit
    · rename_i clear
      have safe : ∀ i, u i → l i → ¬s i → y i = b := by
        intro i h g out
        rw [same i out]
        apply Classical.byContradiction
        intro diff
        exact clear ⟨i,h,(known i out).mp g,diff⟩
      split at hit
      · rename_i close
        cases hit
        have ok : ¬stopped y l t v := by
          rintro ⟨i,h,g,n⟩
          by_cases a : s i
          · exact n (sat i h a g)
          · exact n (safe i h g a)
        rw [if_neg ok, if_pos close]
      · rename_i away
        have ok : ¬stopped y l u b := by
          rintro ⟨i,h,g,n⟩
          exact n (safe i h g (fun a => away ⟨i,h,a⟩))
        have ready : ∀ i, ¬s i → (add l u i ↔ add k u i) :=
          fun i a => or_congr (known i a) Iff.rfl
        have keep : ∀ i, t i → s i → add l u i → y i = v :=
          fun i h a g => g.elim (sat i h a) (fun e => False.elim (away ⟨i,e,a⟩))
        rw [if_neg ok, if_neg away, agrees x y s u b same away]
        split at hit
        · rename_i full
          rw [if_pos full]
          exact ih _ _ (extend s k u outside away) ready keep hit
        · rename_i falseTerm
          rw [if_neg falseTerm]
          exact it _ _ (extend s k u outside away) ready keep hit

#print axioms noContact
#print axioms replay
end PlantedScan
