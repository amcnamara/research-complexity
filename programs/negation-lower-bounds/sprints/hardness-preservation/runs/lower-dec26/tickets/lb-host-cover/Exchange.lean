import Std

namespace Cover.Exchange
open Classical
noncomputable section
variable {I : Type}
abbrev Word (I : Type) := I → Prop

def inside (A B : Word I) : Prop := ∀ i, A i → B i

def exchange (X : Word I) (v w : I) : Word I :=
  fun i => (X i ∧ i ≠ v) ∨ i = w

/-- Minimality is needed only for each one-point deletion from the full pool.
    It forces each chosen witness to use v and the exchanged word to miss
    exactly that witness position. -/
theorem minimal {h : Word I → Prop} {X P K W : Word I} {v w : I}
    (mono : ∀ a b, inside a b → h a → h b)
    (drop : ¬ h (fun i => P i ∨ (K i ∧ i ≠ v)))
    (within : ∀ i, X i → P i ∨ K i)
    (good : h W) (held : inside W X) (unused : ¬ X w) (pool : P w) :
    h X ∧ W v ∧ X v ∧ v ≠ w ∧ ¬ h (fun i => X i ∧ i ≠ v) ∧
    ¬ h (exchange X v w) ∧ (∀ i, W i → (¬ exchange X v w i ↔ i = v)) := by
  have down : ∀ i, X i → i ≠ v → P i ∨ (K i ∧ i ≠ v) := by
    intro i hi ne
    exact (within i hi).imp_right fun hk => ⟨hk, ne⟩
  have need : W v := by
    apply Classical.byContradiction
    intro hv
    apply drop
    apply mono W _ _ good
    intro i hi
    exact down i (held i hi) (fun e => hv (e ▸ hi))
  have ne : v ≠ w := fun e => unused (e ▸ held v need)
  refine ⟨mono _ _ held good, need, held v need, ne, ?_, ?_, ?_⟩
  · intro yes
    exact drop (mono _ _ (fun i hi => down i hi.1 hi.2) yes)
  · intro yes
    apply drop
    apply mono _ _ _ yes
    intro i hi
    rcases hi with ⟨xi, dif⟩ | e
    · exact down i xi dif
    · exact Or.inl (e.symm ▸ pool)
  · intro i hi
    constructor
    · intro miss
      apply Classical.byContradiction
      intro dif
      exact miss (Or.inl ⟨held i hi, dif⟩)
    · intro eq he
      subst i
      rcases he with ⟨_,dif⟩|e
      · exact dif rfl
      · exact ne e

inductive Tree (I : Type) where
  | leaf (answer : Bool)
  | node (i : I) (zero one : Tree I)

def run (x : Word I) : Tree I → Bool
  | .leaf b => b
  | .node i a b => if x i then run x b else run x a

def path (x : Word I) : Tree I → List I
  | .leaf _ => []
  | .node i a b => i :: if x i then path x b else path x a

theorem same {x y : Word I} (T : Tree I)
    (h : ∀ i ∈ path x T, x i ↔ y i) : run x T = run y T := by
  induction T with
  | leaf => rfl
  | node i a b ia ib =>
    have hi := h i (by simp [path])
    by_cases hx : x i
    · have hy := hi.mp hx
      simp only [run, if_pos hx, if_pos hy]
      apply ib
      intro j hj
      exact h _ (by simp [path, hx, hj])
    · have hy := mt hi.mpr hx
      simp only [run, if_neg hx, if_neg hy]
      apply ia
      intro j hj
      exact h _ (by simp [path, hx, hj])

theorem length_bound {A B : List I} (nd : A.Nodup) (sub : A ⊆ B) :
    A.length ≤ B.length := by
  induction A generalizing B with
  | nil => simp
  | cons a l ih =>
    obtain ⟨out, ndl⟩ := List.nodup_cons.mp nd
    have hit : a ∈ B := sub (by simp)
    have rest : l ⊆ B.erase a := by
      intro i hi
      have dif : i ≠ a := fun e => out (e ▸ hi)
      exact (List.mem_erase_of_ne dif).mpr (sub (by simp [hi]))
    have low := ih ndl rest
    rw [List.length_erase_of_mem hit] at low
    cases B with
    | nil => simp at hit
    | cons => simp only [List.length_cons] at low ⊢; omega

/-- A single CNF accepting X and rejecting every exchange needs a long
    path on X. No assumptions on the structure of the tree are required. -/
theorem read_all {X : Word I} (T : Tree I) (K R : List I)
    (yes : run X T = true)
    (no : ∀ v ∈ K, ∀ w ∈ R, run (exchange X v w) T = false) :
    K ⊆ path X T ∨ R ⊆ path X T := by
  apply or_iff_not_imp_left.mpr
  intro miss w hw
  apply Classical.byContradiction
  intro notw
  apply miss
  intro v hv
  apply Classical.byContradiction
  intro notv
  have eq : run X T = run (exchange X v w) T := by
    apply same
    intro i hi
    have nv : i ≠ v := fun e => notv (e ▸ hi)
    have nw : i ≠ w := fun e => notw (e ▸ hi)
    simp [exchange, nv, nw]
  rw [yes, no v hv w hw] at eq
  contradiction

theorem depth {X : Word I} (T : Tree I) (K R : List I)
    (nk : K.Nodup) (nr : R.Nodup)
    (yes : run X T = true)
    (no : ∀ v ∈ K, ∀ w ∈ R, run (exchange X v w) T = false) :
    min K.length R.length ≤ (path X T).length := by
  rcases read_all T K R yes no with left|right
  · exact Nat.le_trans (Nat.min_le_left _ _) (length_bound nk left)
  · exact Nat.le_trans (Nat.min_le_right _ _) (length_bound nr right)

#print axioms minimal
#print axioms same
#print axioms length_bound
#print axioms read_all
#print axioms depth
end
end Cover.Exchange
