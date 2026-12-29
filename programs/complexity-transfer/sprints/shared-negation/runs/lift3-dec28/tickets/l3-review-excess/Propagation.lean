import Mathlib.Data.Bool.Basic

/-! Recovering an assignment from binary parity constraints. A singleton is
a line whose two possible words coincide. The auxiliary ground vertex carries
the bit false. Additional constraints can couple arbitrarily many components. -/
namespace ExcessCheck

/-- Unit and two-coordinate tests implied by the enabled pair x,y. -/
def Tests {I : Type*} (x y z : I → Bool) : Prop :=
  (∀ i, x i = y i → z i = x i) ∧
  ∀ i j, (x i ^^ x j) = (y i ^^ y j) → (z i ^^ z j) = (x i ^^ x j)

theorem line {I : Type*} (x y z : I → Bool) :
    Tests x y z ↔ z = x ∨ z = y := by
  constructor
  · rintro ⟨unit, pairs⟩
    by_cases h : z = x
    · exact Or.inl h
    right
    obtain ⟨i, hi⟩ := not_forall.mp (show ¬ ∀ i, z i = x i from fun e => h (funext e))
    have diff : x i ≠ y i := fun e => hi (unit i e)
    funext j
    by_cases eq : x j = y j
    · exact (unit j eq).trans eq
    have same : (x i ^^ x j) = (y i ^^ y j) := by
      revert diff eq
      cases x i <;> cases y i <;> cases x j <;> cases y j <;> decide
    have agree : z i = y i := by
      revert hi diff
      cases x i <;> cases y i <;> cases z i <;> decide
    have rel := (pairs i j same).trans same
    rw [agree] at rel
    revert rel
    cases y i <;> cases z j <;> cases y j <;> decide
  · rintro (rfl | rfl)
    · exact ⟨fun _ _ => rfl, fun _ _ _ => rfl⟩
    · exact ⟨fun _ h => h.symm, fun _ _ h => h.symm⟩

variable {V : Type*} (E : V → V → Bool → Prop)

/-- Symmetric labelled reachability, including zero steps. -/
inductive Walk : V → V → Bool → Prop where
  | stay (i) : Walk i i false
  | edge {i j p} : E i j p → Walk i j p
  | rev {i j p} : Walk i j p → Walk j i p
  | join {i j k p q} : Walk i j p → Walk j k q → Walk i k (p ^^ q)

def Fits (x : V → Bool) := ∀ i j p, E i j p → (x i ^^ x j) = p

theorem along {x : V → Bool} (h : Fits E x) {i j p} (w : Walk E i j p) :
    (x i ^^ x j) = p := by
  induction w with
  | stay i => simp
  | edge e => exact h _ _ _ e
  | rev _ ih => rw [Bool.xor_comm, ih]
  | @join i j k p q _ _ l r =>
    rw [← l, ← r]
    cases x i <;> cases x j <;> cases x k <;> rfl

/-- No odd walk plus one simultaneous residual system is necessary and
sufficient. The terminal bits are arbitrary until the residual test Q.
Grounding is included in Q, so this also works for isolated coordinates. -/
theorem reduce (t : V → V) (s : V → Bool)
    (route : ∀ i, Walk E i (t i) (s i))
    (constant : ∀ i j p, E i j p → t i = t j) (Q : (V → Bool) → Prop) :
    (∃ x, Fits E x ∧ Q x) ↔
      (∀ i, ¬ Walk E i i true) ∧ ∃ b : V → Bool, Q (fun i => b (t i) ^^ s i) := by
  constructor
  · rintro ⟨x,h,q⟩
    constructor
    · intro i odd
      have bad := along E h odd
      simp at bad
    · refine ⟨x, ?_⟩
      have recovers : (fun i => x (t i) ^^ s i) = x := by
        funext i
        change (x (t i) ^^ s i) = x i
        rw [← along E h (route i)]
        cases x i <;> cases x (t i) <;> rfl
      rwa [recovers]
  · rintro ⟨balanced,b,q⟩
    refine ⟨_, ?_, q⟩
    intro i j p e
    have eq := constant i j p e
    have path := route i
    rw [eq] at path
    have closed := (Walk.join (Walk.edge e) (route j)).join path.rev
    have parity : ((p ^^ s j) ^^ s i) = false := by
      cases h : ((p ^^ s j) ^^ s i)
      · rfl
      · rw [h] at closed
        exact False.elim (balanced i closed)
    change ((b (t i) ^^ s i) ^^ (b (t j) ^^ s j)) = p
    rw [eq]
    revert parity
    cases p <;> cases s i <;> cases s j <;> cases b (t j) <;> decide

#print axioms line
#print axioms along
#print axioms reduce
end ExcessCheck
