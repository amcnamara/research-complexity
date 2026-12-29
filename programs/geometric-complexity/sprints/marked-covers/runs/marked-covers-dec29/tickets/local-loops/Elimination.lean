import Std

/-!
Nonabelian eliminations for the two groups of routing.md, Section 1.
The sphere relations, the graph words of the slopes and the generation
of the filled group by the graph loops are geometric inputs.
-/
namespace LocalLoops

structure GroupLaws (A : Type) where
  unit : A
  mul : A → A → A
  inv : A → A
  assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z)
  leftId : ∀ x, mul unit x = x
  rightId : ∀ x, mul x unit = x
  leftInv : ∀ x, mul (inv x) x = unit
  rightInv : ∀ x, mul x (inv x) = unit

variable {A : Type} {b : Nat} (G : GroupLaws A)

structure Letter (A : Type) (b : Nat) where
  index : Fin b
  reversed : Bool
  path : A

def signed (rev : Bool) (x : A) : A := if rev then G.inv x else x

def readLetter (x : Fin b → A) (u : Letter A b) : A :=
  G.mul (G.mul u.path (signed G u.reversed (x u.index))) (G.inv u.path)

def readWord (x : Fin b → A) : List (Letter A b) → A
  | [] => G.unit
  | u :: w => G.mul (readLetter G x u) (readWord x w)

theorem conjugate_unit (p y : A) :
    G.mul (G.mul p y) (G.inv p) = G.unit ↔ y = G.unit := by
  constructor
  · intro h
    have e := congrArg (fun z => G.mul (G.mul (G.inv p) z) p) h
    dsimp at e
    rw [← G.assoc (G.inv p), ← G.assoc (G.inv p), G.leftInv, G.leftId,
        G.assoc, G.leftInv, G.rightId, G.rightId, G.leftInv] at e
    exact e
  · intro h
    rw [h, G.rightId, G.rightInv]

theorem letter_unit (x : Fin b → A) (u : Letter A b) :
    readLetter G x u = G.unit ↔ x u.index = G.unit := by
  unfold readLetter
  rw [conjugate_unit]
  unfold signed
  cases u.reversed <;> simp only [Bool.false_eq_true, if_false, if_true]
  constructor
  · intro h
    have e := G.leftInv (x u.index)
    rw [h, G.leftId] at e
    exact e
  · intro h
    have e := G.leftInv G.unit
    rw [G.rightId] at e
    rw [h, e]

theorem word_unit (x : Fin b → A) (w : List (Letter A b))
    (h : ∀ u ∈ w, x u.index = G.unit) : readWord G x w = G.unit := by
  induction w with
  | nil => rfl
  | cons u w ih =>
    rw [readWord, (letter_unit G x u).mpr (h u (by simp)), G.leftId]
    exact ih (fun v hv => h v (List.mem_cons_of_mem _ hv))

/-- A cyclic relation starting with one occurrence of the pivot.
The tail may have arbitrary signs, repetitions and conjugating paths. -/
def Pivot (x : Fin b → A) (i : Fin b) (allowed : Fin b → Prop) : Prop :=
  ∃ (u : Letter A b) (w : List (Letter A b)), u.index = i ∧
    (∀ v ∈ w, allowed v.index) ∧ readWord G x (u :: w) = G.unit

theorem eliminate (x : Fin b → A) (rank : Fin b → Nat)
    (h : ∀ i, Pivot G x i (fun j => rank j < rank i)) :
    ∀ i, x i = G.unit := by
  suffices aux : ∀ n, ∀ i, rank i < n → x i = G.unit from
    fun i => aux (rank i + 1) i (Nat.lt_succ_self _)
  intro n
  induction n with
  | zero => intro i hi; omega
  | succ n ih =>
    intro i hi
    obtain ⟨u, w, hu, hw, eq⟩ := h i
    have tail := word_unit G x w (fun v hv => ih v.index
      (Nat.lt_of_lt_of_le (hw v hv) (Nat.lt_succ_iff.mp hi)))
    rw [readWord, tail, G.rightId, letter_unit, hu] at eq
    exact eq

/-- Apply in the exterior, before imposing any surgery slope. -/
theorem exteriorMeridians (m : Fin b → A)
    (spheres : ∀ i, Pivot G m i (fun j => i.val < j.val)) :
    ∀ i, m i = G.unit := by
  apply eliminate G m (fun i => b - i.val)
  intro i
  obtain ⟨u, w, hu, hw, eq⟩ := spheres i
  refine ⟨u, w, hu, ?_, eq⟩
  intro v hv
  have h : i.val < v.index.val := hw v hv
  have hb := v.index.isLt
  omega

/-- After identifying the exterior group with the graph group,
apply in its quotient by the parallel slopes. Normal generation suffices. -/
theorem filledTrivial (x : Fin b → A)
    (slopes : ∀ i, Pivot G x i (fun j => j.val < i.val))
    (generate : ∀ y, ∃ w, readWord G x w = y) :
    ∀ y, y = G.unit := by
  have vanish := eliminate G x Fin.val slopes
  intro y
  obtain ⟨w, rfl⟩ := generate y
  exact word_unit G x w (fun u _ => vanish u.index)

#print axioms exteriorMeridians
#print axioms filledTrivial
end LocalLoops
