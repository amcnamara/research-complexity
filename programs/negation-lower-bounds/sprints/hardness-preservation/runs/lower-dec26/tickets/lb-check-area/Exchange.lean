import Std

/-!
Fix a minimum witness and orient the alternating graph. Each arc has
the change of cost and a bit testing membership in a specified edge set.
The last theorem transfers the parity test to undirected closed walks.
-/
namespace Exchange

abbrev Label (V : Type) := V → V → Int → Bool → Prop

variable {V : Type} {E : Label V} {x y z : V} {a b : Int} {p q : Bool}

inductive Walk (E : Label V) : V → V → Int → Bool → Prop
  | nil (x) : Walk E x x 0 false
  | cons {x y z a b p q} : E x y a p → Walk E y z b q →
      Walk E x z (a + b) (p ^^ q)

theorem one (h : E x y a p) : Walk E x y a p := by
  simpa using Walk.cons h (.nil y)

theorem join (h : Walk E x y a p) (k : Walk E y z b q) :
    Walk E x z (a+b) (p ^^ q) := by
  induction h with
  | nil => simpa using k
  | cons arc _ ih =>
    rw [Int.add_assoc, Bool.xor_assoc]
    exact .cons arc (ih k)

def either (E : Label V) : Label V :=
  fun x y a p => E x y a p ∨ E y x (-a) p

-- A return path has reverse cost. The optimality parity condition forces
-- the return path to have exactly the bit carried by the original arc.
theorem back
    (ret : ∀ x y a p, E x y a p → ∃ q, Walk E y x (-a) q)
    (even : ∀ x p, Walk E x x 0 p → p = false)
    (h : E x y a p) : Walk E y x (-a) p := by
  obtain ⟨q, hq⟩ := ret _ _ _ _ h
  have hh := Walk.cons h hq
  rw [show a + -a = 0 by omega] at hh
  have hh' := even _ _ hh
  have eq : p = q := by cases p <;> cases q <;> first | rfl | contradiction
  exact eq.symm ▸ hq

theorem both
    (rep : ∀ x y a p, E x y a p → Walk E y x (-a) p)
    (h : Walk (either E) x y a p) :
    Walk E x y a p ∧ Walk E y x (-a) p := by
  induction h with
  | nil => exact ⟨.nil _, by simp only [Int.neg_zero]; exact .nil _⟩
  | @cons x y z a b p q step _ ih =>
    have first : Walk E x y a p ∧ Walk E y x (-a) p := by
      rcases step with f | r
      · exact ⟨one f, rep _ _ _ _ f⟩
      · exact ⟨by simpa using rep _ _ _ _ r, one r⟩
    refine ⟨join first.1 ih.1, ?_⟩
    rw [show -(a+b) = -b + -a by omega, Bool.xor_comm]
    exact join ih.2 first.2

theorem undirected
    (ret : ∀ x y a p, E x y a p → ∃ q, Walk E y x (-a) q)
    (nonneg : ∀ x a p, Walk E x x a p → 0 ≤ a)
    (even : ∀ x p, Walk E x x 0 p → p = false)
    (h : Walk (either E) x x a p) :
    a = 0 ∧ p = false := by
  obtain ⟨f, r⟩ := both (fun _ _ _ _ => back ret even) h
  have hf := nonneg _ _ _ f
  have hr := nonneg _ _ _ r
  have ha : a = 0 := by omega
  exact ⟨ha, even _ _ (ha ▸ f)⟩

#print axioms back
#print axioms both
#print axioms undirected
end Exchange
