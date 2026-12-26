import Std

/-! Finite steps of the obstruction. A picked edge is oriented just once.
An incident variable of another block is unavailable in a one-block test.
Distinct physical occurrences are allowed to share their logical label. -/
namespace Isolation

variable {B V L : Type}

inductive Wire (B L : Type) where
  | zero
  | one
  | read (owner : B) (label : L)

def high (b : B) : Wire B L → Prop
  | .zero => False
  | .one => True
  | .read c _ => c = b

structure Selection (B V L : Type) where
  wire : V → V → Wire B L
  inside : B → V → Prop
  pick : B → V → V → Prop
  present : ∀ b x y, inside b x → inside b y → x ≠ y → high b (wire x y)
  marked : ∀ b x y, pick b x y →
    inside b x ∧ inside b y ∧ x ≠ y ∧ ∃ l, wire x y = .read b l
  left : ∀ b x y z, pick b x y → pick b x z → y = z
  right : ∀ b x y z, pick b x z → pick b y z → x = y

variable (s : Selection B V L)

/-- Edges of the tripartite graph on the two copies of V and the blocks. -/
def triangle (b : B) (x y : V) : Prop :=
  (∃ c, s.pick c x y) ∧ (∃ z, s.pick b x z) ∧ (∃ z, s.pick b z y)

theorem induced {b c : B} {x y : V} (hx : s.inside b x) (hy : s.inside b y)
    (hc : s.pick c x y) : c = b := by
  obtain ⟨_,_,ne,l,h⟩ := s.marked c x y hc
  have ok := s.present b x y hx hy ne
  rw [h] at ok
  exact ok

theorem triangles (b : B) (x y : V) : triangle s b x y ↔ s.pick b x y := by
  constructor
  · rintro ⟨⟨c,e⟩,⟨z,f⟩,⟨w,g⟩⟩
    have eq := induced s (s.marked _ _ _ f).1 (s.marked _ _ _ g).2.1 e
    exact eq ▸ e
  · intro e
    exact ⟨⟨b,e⟩,⟨y,e⟩,⟨x,e⟩⟩

/-- Fixing either pair of parts determines the third. -/
theorem disjoint {b : B} {x y : V} (t : triangle s b x y) :
    (∀ c, triangle s c x y → c = b) ∧
    (∀ z, triangle s b x z → z = y) ∧
    (∀ z, triangle s b z y → z = x) := by
  have e := (triangles s b x y).mp t
  have h := s.marked _ _ _ e
  exact ⟨fun _ u => induced s h.1 h.2.1 ((triangles s _ _ _).mp u),
    fun _ u => s.left _ _ _ _ ((triangles s _ _ _).mp u) e,
    fun _ u => s.right _ _ _ _ ((triangles s _ _ _).mp u) e⟩

section
variable {I E : Type} (uses : I → E → Prop) (label : E → L) (touch : E → Prop)
    (small : (E → Prop) → Prop)

/-- The witnesses already avoid all constant-zero and other-block edges.
The bound on exceptional occurrences is supplied separately for each. -/
theorem split (sparse : ∀ i, small (fun e => uses i e ∧ ¬touch e)) (X : L → Prop) :
    (∃ i, ∀ e, uses i e → X (label e)) ↔
    ∃ S : E → Prop, small S ∧ (∀ e, S e → X (label e)) ∧
      ∃ i, ∀ e, uses i e → (touch e ∧ X (label e)) ∨ (¬touch e ∧ S e) := by
  constructor
  · rintro ⟨i,h⟩
    refine ⟨fun e => uses i e ∧ ¬touch e, sparse i, fun e he => h e he.1, i, ?_⟩
    intro e he
    by_cases a : touch e
    · exact Or.inl ⟨a,h e he⟩
    · exact Or.inr ⟨a,he,a⟩
  · rintro ⟨S,_,g,i,h⟩
    exact ⟨i, fun e he => (h e he).elim (fun p => p.2) (fun p => g e p.2)⟩
end

#print axioms induced
#print axioms triangles
#print axioms disjoint
#print axioms split
end Isolation
