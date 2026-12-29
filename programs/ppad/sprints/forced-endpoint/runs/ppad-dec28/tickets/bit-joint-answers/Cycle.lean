import Joint
import Observations

/- The public parameter n below is two less than the cycle length. -/
namespace Joint.Cycle
abbrev Slot (n : Nat) := Fin (n+2)
abbrev Word (n : Nat) := Slot n → Bool
variable {n : Nat}

def rhs (j : Slot n) (x : Word n) : Bool :=
  if h : j.val+1 < n+2 then x ⟨j.val+1,h⟩ else !(x 0)

def Pass (j : Slot n) (x : Word n) := x j = rhs j x

def step (y : Slot n) : Word n := fun i => decide (y.val < i.val)

theorem one_failure (j y : Slot n) : Pass j (step y) ↔ j ≠ y := by
  unfold Pass rhs step
  split <;> simp [Fin.ext_iff] <;> omega

theorem some_failure (x : Word n) : ∃ j, ¬Pass j x := by
  apply Classical.byContradiction
  intro none
  have good (j : Slot n) : Pass j x :=
    Classical.byContradiction fun h => none ⟨j,h⟩
  have same (k : Nat) (h : k < n+2) : x ⟨k,h⟩ = x 0 := by
    induction k with
    | zero => rfl
    | succ k ih =>
      have hk : k < n+2 := by omega
      have p := good ⟨k,hk⟩
      simp only [Pass, rhs, dif_pos h] at p
      exact p.symm.trans (ih hk)
  have p := good ⟨n+1,by omega⟩
  simp [Pass, rhs, same] at p

def change (j : Slot n) (x : Word n) : Word n :=
  fun i => if i = j then rhs j x else x i

theorem fixed (j : Slot n) (x : Word n) : change j x = x ↔ Pass j x := by
  constructor
  · intro e
    simpa [Pass, change] using congrFun e.symm j
  · intro p
    funext i
    by_cases h : i = j
    · subst i
      simp [change, show x j = rhs j x from p]
    · simp [change,h]

theorem repaired (j : Slot n) (x : Word n) : Pass j (change j x) := by
  by_cases h : j.val+1 < n+2
  · have ne : (⟨j.val+1,h⟩ : Slot n) ≠ j := by
      intro e
      have eq : j.val + 1 = j.val := congrArg Fin.val e
      omega
    simp only [Pass, rhs, change, dif_pos h, if_true, if_neg ne]
  · have ne : (0 : Slot n) ≠ j := by
      intro e
      have eq : 0 = j.val := congrArg Fin.val e
      omega
    simp only [Pass, rhs, change, dif_neg h, if_true, if_neg ne]

variable {J I A : Type}
abbrev Label (J : Type) (n : Nat) := Selection.Vertex (J → Word n)
def zero (J : Type) (n : Nat) : J → Word n := fun _ _ => false
def edits (z : J → Slot n) (x : J → Word n) := fun j => change (z j) (x j)

def Ans (z : J → Slot n) : Label J n → Prop :=
  Selection.Answer (Selection.next (edits z (zero J n)))
    (Selection.prev (zero J n) (edits z)) (false,false,zero J n)

theorem answers (z : J → Slot n) (c t : Bool) (x : J → Word n) :
    Ans z (c,t,x) ↔ c = true ∧ (∀ j, Pass (z j) (x j)) ∧
       (t = true ∨ x ≠ edits z (zero J n)) := by
  have stable : edits z (edits z (zero J n)) = edits z (zero J n) :=
    funext fun j => (fixed _ _).mpr (repaired _ _)
  unfold Ans
  rw [Selection.graph_answers _ _ _ stable]
  have equiv : edits z x = x ↔ ∀ j, Pass (z j) (x j) :=
    ⟨fun e j => (fixed _ _).mp (congrFun e j),
     fun p => funext fun j => (fixed _ _).mpr (p j)⟩
  rw [equiv]

theorem intersection (z : I → J → Slot n) :
    (∃ v, ∀ i, Ans (z i) v) ↔ ∀ j, ∃ d, ∀ i, z i j ≠ d := by
  constructor
  · rintro ⟨⟨c,t,x⟩, ok⟩ j
    obtain ⟨d,bad⟩ := some_failure (x j)
    refine ⟨d, fun i e => bad ?_⟩
    rw [← e]
    exact ((answers _ _ _ _).mp (ok i)).2.1 j
  · intro missing
    let d := fun j => Classical.choose (missing j)
    refine ⟨(true,true,fun j => step (d j)), fun i => (answers _ _ _ _).mpr ?_⟩
    exact ⟨rfl, fun j => (one_failure _ _).mpr (Classical.choose_spec (missing j) i), Or.inl rfl⟩

theorem common_criterion :
    Joint.Rule (Ans (J := J) (n := n)) A ↔
    ∀ z : A → J → Slot n, ∀ j, ∃ d, ∀ a, z a j ≠ d := by
  rw [Joint.rule_iff]
  exact ⟨fun meet z => (intersection z).mp (meet z),
         fun missing z => (intersection z).mpr (missing z)⟩

-- For an unobserved slot d in each block the public step words are
-- extendible, even if a different extension is needed on each input.
theorem partial_view (d z : J → Slot n) :
    ∃ x, Ans z (true,true,x) ∧
      ∀ j i, (i ≠ d j ∨ z j ≠ d j) → x j i = step (d j) i := by
  refine ⟨fun j => change (z j) (step (d j)), ?_, ?_⟩
  · exact (answers _ _ _ _).mpr ⟨rfl, fun j => repaired _ _, Or.inl rfl⟩
  · intro j i h
    by_cases e : z j = d j
    · have diff := h.resolve_right (fun ne => ne e)
      simp [change, e, diff]
    · exact congrFun ((fixed _ _).mpr ((one_failure _ _).mpr e)) i

#print axioms answers
#print axioms intersection
#print axioms common_criterion
#print axioms partial_view
end Joint.Cycle
